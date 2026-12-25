"""FILM 52, scene 7: the second story.

Lines: 0 B we have found him! do we close the file? | 1 Z no! scientists from there tell another story! | 2 B another story? and what do they say? | 3 Z the hole appeared before that... in the sixties! | 4 B and when did the fire come? | 5 Z many years later... in the eighties! | 6 B and who is right? where are the papers? | 7 Z there are no papers! they searched... and found nothing! | 8 B a hole of this size... and nobody wrote one single line?!"""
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
    from firehole import Blaze, Camel, Engine, Flames, Germ, Micro, Mountain, Pit, Sparks, Splash, bucket, burghi, phone, rig, station, suit, well, yurt, FM, RED, SANDN, SCORCH, SILV, TILE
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
SOURCES = [(1, 1, "National Geographic"), (3, 3, "National Geographic"), (5, 5, "National Geographic"), (7, 7, "National Geographic")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_file)), dict(t0=w(1) - .3, f=live(s_heads)), dict(t0=w(2) - .3, f=live(s_back)), dict(t0=w(3) - .3, f=live(s_quiet)),
            dict(t0=w(4) - .3, f=live(s_cold)), dict(t0=w(5) - .3, f=live(s_disco)), dict(t0=w(6) - .3, f=live(s_tug)), dict(t0=w(7) - .3, f=live(s_drawers)),
            dict(t0=w(8) - .3, f=live(s_book))]


def s_file(S, T):
    """A file as big as a door on the table: Burghi presses it shut, it springs open; he sits on it, jumps on it; at last it is shut; out of the crack looks a hand with a small flag."""
    P.air("offi51", 1.6)
    shelves(8.4, -6, 6, seed=171)
    hb(O.WOOD(0), None, (0, 5, -.06), (9, 5, .05), bevel=0)
    table(.45, 5.6, 1.45, .72, .66, O.WOOD(1))
    E = K.empty("fil", (-.65, 5.6, .72))
    hb(S0.TOM(), E, (1.10, 0, .02), (1.12, .60, .020), bevel=.008)
    LD = K.empty("fld", (0, 0, .30), E)
    hb(S0.TOM(), LD, (1.10, 0, 0), (1.12, .60, .020), bevel=.008)
    hb(IVOR(), LD, (1.10, 0, .024), (.52, .22, .004), bevel=0)
    r = random.Random(3)
    PG = [hb((IVOR(), K.pbr("f_lf1", (.70, .56, .32), .9))[i % 2], E, (1.08 + r.uniform(-.04, .04), r.uniform(-.03, .03), .05 + .026 * i), (1.05, .55, .008), (0, 0, r.uniform(-.03, .03)), bevel=0) for i in range(9)]
    b = burghi()
    HD = K.empty("hnd", (0, 0, 0))
    K.tube("hnd", [(0, 0, 0), (.10, -.02, .03), (.18, -.02, .12)], .045, OLIV(), HD)
    ball(K.pbr("f_skn", (.42, .23, .12), .6), HD, (.19, -.02, .16), (.05, .04, .055))
    FG = K.empty("fgg", (.19, -.05, .18), HD)
    cyl(O.WOOD(2), FG, (0, 0, .14), .010, .30, n=12)
    K.mesh("fgg", [(.01, 0, .29), (.24, 0, .22), (.01, 0, .14)], [(0, 1, 2)], MUST(), FG, smooth=False)
    keylight(1.45, (0, 2.0, 1.7))

    def anim(t, lt, u):
        a1, a2, a3 = seg(u, .10, .16), seg(u, .30, .34), seg(u, .54, .57)
        op = 1.0
        if u < .30:
            op = 1 - .85 * ease(a1) + 1.1 * ease(seg(u, .18, .22)) - .25 * seg(u, .22, .26)
        elif u < .54:
            op = 1.0 - .80 * a2 + .75 * ease(seg(u, .40, .44))
        else:
            op = 1.0 - .97 * a3 + .10 * math.sin(30 * t) * math.exp(-20 * max(0, u - .57)) * .5
        LD.rotation_euler = (0, -.75 * op, 0)
        for i, o in enumerate(PG):
            o.rotation_euler.y = -.55 * op * (i / 9) ** 1.5
        jp = u > .30
        if not jp:
            p, rt = (-1.15 + .1 * a1, 5.2, .02), .7
            arm = (2.2 - .6 * ease(a1) * (1 - seg(u, .18, .22)), 1.9)
        else:
            h1, h2 = seg(u, .27, .34), seg(u, .44, .57)
            top = .92 + .75 * math.sin(.75 * max(0, op)) * .9
            z_ = lerp(.02, top, h1) + .5 * math.sin(PI * h1) if u < .44 else top + 1.05 * math.sin(PI * h2)
            p, rt = (lerp(-1.05, .55, h1), 5.55, z_), .15
            arm = (2.4 + .3 * math.sin(9 * t) * (h2 < 1), 2.4)
        bu(T, t, lt, b, p[0], p[1], rt, z=p[2], look=(.4, -.3 if u < .6 else .1), wide=1.35, brow=1.0, tilt=.08 * math.sin(7 * t), arms=arm, blink=lt - 3.0)
        g = ease(seg(u, .72, .80))
        HD.location = (1.60 + .02 - .30 * (1 - g), 5.10, .80)
        HD.scale = (max(.001, g),) * 3
        FG.rotation_euler = (0, .5 * math.sin(9 * t), 0)
        dolly(ease(u), (-.55, .75, 1.65), (.45, 1.05, 1.60), (-.05, 6, 1.20), (.25, 6, 1.15), lerp(25, 26, u), (.05, -.05))
        return {}
    return anim


def s_heads(S, T):
    """From behind one single dune come up, one after the other like organ pipes: an old professor with a pointer, a lady with field glasses, a man with a map, a camel with spectacles; all shake their heads in time."""
    P.air("gold52", 1.75)
    n, m = 140, 70
    X, Y = np.meshgrid(np.linspace(-14, 14, n), np.linspace(1.2, 32, m))

    def h(x, y):
        return 1.05 * np.exp(-((x - .3) / 3.6) ** 2 - ((y - 6.4) / .75) ** 2) + .10 * np.sin(.6 * x + .4 * y) * np.clip((y - 3) / 5, 0, 1) + .006 * np.sin(9 * y + 2 * np.sin(1.3 * x))
    K.mesh("dun", np.stack([X, Y, h(X, Y)], -1).reshape(-1, 3), OK.grid(n, m), DUNE(), None)
    F_ = [person("expert1", False, True, .95), person("lady", False, False, .92), nizar(.98)]
    C1 = Camel()
    for q in (-1, 1):
        ring(INK(), C1.ey.E, (q * .070, -.075, 0), .088, .010, (PI / 2, 0, 0))
    PN = K.tube("pnt", [(0, 0, 0), (0, 0, .5), (0, 0, 1.0)], .016, O.WOOD(2), None, [1.2, .9, .4])
    MP = K.mesh("mpp", np.zeros((60, 3)), OK.grid(10, 6), K.pbr("f_map", (.70, .58, .34), .9, bump=.3, bscale=40, col2=(.60, .46, .22), cscale=1.4), None)
    X1, V1 = np.meshgrid(np.linspace(-.34, .34, 10), np.linspace(-.22, .22, 6))
    GS = K.empty("gls", (0, 0, 0))
    for q in (-1, 1):
        cyl(INK(), GS, (q * .055, 0, 0), .048, .17, (PI / 2, 0, 0), n=30)
        cyl(BRAS(), GS, (q * .055, -.09, 0), .054, .02, (PI / 2, 0, 0), n=30)
    z = B0.ziad()
    XS = (-1.45, -.25, .95)
    keylight(1.45, (0, 1.9, 1.8))

    def anim(t, lt, u):
        sk = ease(seg(u, .52, .60))
        sh = .55 * math.sin(6.5 * t) * sk
        for i, f in enumerate(F_):
            up = seg(u, .04 + .12 * i, .12 + .12 * i)
            k = 1 + .15 * math.sin(PI * up)
            f.R.location = (XS[i], 7.25, lerp(-.75, .62, ease(up)) * k)
            f.R.rotation_euler = (0, 0, 0)
            f.pose(t, look=(.1, -.1), wide=.9, brow=(-.3, .6, .2)[i], yaw=sh, tilt=.03 * math.sin(2 * t + i), blink=lt - 1.6 - .5 * i, a=((.46, -.26, 1.15), (.10, -.40, 1.22) if sk < .5 else (.30, -.34, .90), (.40, -.36, .98))[i], b=(None, (-.10, -.40, 1.22) if sk < .5 else (-.30, -.30, .85), (-.30, -.36, .98))[i])
        p = F_[0].R.location
        A.pts(PN, [(p.x + .40, 6.98, p.z + 1.05), (p.x + .50, 6.95, p.z + 1.45 + .02), (p.x + .58 + .10 * math.sin(6.5 * t) * sk, 6.92, p.z + 1.85)])
        p = F_[1].R.location
        GS.location = (p.x, 6.80, p.z + 1.14) if sk < .5 else (p.x + .28, 6.90, p.z + .84)
        p = F_[2].R.location
        A.put(MP, np.stack([p.x + .06 + X1, 6.83 + .05 * np.cos(9 * X1), p.z + .98 + V1 + .015 * np.sin(12 * X1 + 5 * t)], -1).reshape(-1, 3))
        c = ease(seg(u, .40, .50))
        C1.put(t, (2.85, 8.0, lerp(-1.3, .45, c)), PI, 1.1, None, .5, (.1, -.1), lt - 2.9, 1, .8, -.3)
        C1.H.rotation_euler = (0, .05 * math.sin(2 * t), .45 * math.sin(6.5 * t) * sk)
        z.location = (-2.75, 5.1, .02)
        zi(T, t, z, (.46, -.34, 1.18, -.5, .4), (-.30, -.19, .98, 1.05, .35), 1, yaw=.50 - .3 * math.sin(6.5 * t) * sk, brows=1.0, blink=lt - 2.2)
        dolly(ease(u), (-.75, .25, 1.45), (.35, .45, 1.75), (-.35, 6, 1.50), (.15, 6, 1.60), lerp(23, 24, u), (-.05, .05))
        return {}
    return anim


def s_back(S, T):
    """The world runs backwards: the tower climbs out of the hole, workers walk backwards with their beards getting shorter, tea jumps from the sand into the glass, a big hand of brass turns the sun back over the sky; Burghi rolls backwards out of the picture and in again."""
    P.air("gold52", 1.6)
    PT = Pit((.6, 9.6), 2.9, 2.2, SCORCH(), 26, lit=300)
    FL = Flames(PT.spots(110, 27, .45, (.5, 1.1)), 27)
    CV = cyl(DUNE(), None, (.6, 9.6, -30), 2.95, .22, n=90, bevel=0)
    CV.scale.y = .95
    RG, DR = rig((.6, 9.4, 0), .92)
    SU = ball(glow("f_sun", (1, .64, .16), 1.5), None, (0, 0, 0), 1.3)
    CK = K.empty("clk", (-.2, 31, 4.6))
    for i in range(12):
        a = PI * i / 6
        hb(K.pbr("f_ckm", (.46, .34, .12), .9), CK, (6.6 * math.sin(a), 0, 6.0 * math.cos(a)), (.10, .05, .38), (0, a, 0), bevel=0)
    HD = K.empty("hnd", (0, 0, 0), CK)
    hb(BRAS(), HD, (0, 0, 2.6), (.14, .05, 2.7), bevel=.02)
    f = person("mason", True, False, .86)
    V.lathe("wkh", [(.30, .24), (.262, .26), (.255, .34), (.20, .44), (.08, .485), (0, .49)], MUST(), f.H, n=60)
    GL_ = cyl(K.pbr("f_jar", (.60, .66, .44), .05, coat=1., alpha=.22), None, (0, 0, 0), .06, .15, n=30)
    TE = cyl(K.pbr("f_tea", (.50, .20, .030), .1, coat=1.), None, (0, 0, 0), .052, .10, n=30)
    DR_ = [(ball(K.pbr("f_tea", (.50, .20, .030), .1, coat=1.), None, (0, 0, -30), .02), i / 16, (i * .618) % 1) for i in range(16)]
    b = burghi()
    keylight(1.4, (0, 1.9, 1.8))

    def anim(t, lt, u):
        q = ease(seg(u, .06, .62))
        FL.put(-t, max(0, 1 - 1.7 * q))
        PT.light(t, max(0, 1 - 1.7 * q))
        CV.location.z = lerp(-2.6, -.105, ease(seg(u, .34, .64)))
        RG.location.z = lerp(-3.2, .0, ease(seg(u, .20, .62)))
        RG.rotation_euler = (0, .12 * (1 - q) * math.sin(3 * t), 0)
        DR.rotation_euler = (0, 0, -9 * t)
        HD.rotation_euler = (0, -2 * PI * 1.6 * seg(u, .0, .95), 0)
        a = PI * (1 - 1.9 * seg(u, 0, .95)) + .3
        SU.location = (12 * math.cos(a), 30, 1 + 9.5 * math.sin(a))
        w = -8 * t
        x = lerp(-3.4, -.75, seg(u, .0, .80))                       # he walks backwards: his face to the left, his way to the right
        f.R.location = (x, 5.6, .02 + .05 * abs(math.sin(w)))
        f.R.rotation_euler = (0, 0, -1.05)
        f.pose(t, look=(0, 0), wide=.9, brow=.8, yaw=.25, tilt=.05 * math.sin(w), blink=lt - 1.5, a=(.36, -.38, .98), b=(-.32, -.14 + .12 * math.sin(w), .60))
        c, s = math.cos(-1.05), math.sin(-1.05)
        gx, gy = x + .86 * (.36 * c + .42 * s), 5.6 + .86 * (.36 * s - .42 * c)
        GL_.location, TE.location = (gx, gy, .92), (gx, gy, .90)
        TE.scale.z = .15 + .85 * seg(u, .2, .8)
        for o, p, k in DR_:
            e = 1 - (1.1 * t + p) % 1                                 # time turned round: from the sand up into the glass
            o.location = (gx + .10 * (k - .5) * e * 3, gy - .05, .98 + .5 * e - 1.45 * e * e) if .2 < u < .8 else (0, 0, -30)
            o.scale = (.020, .020, .028)
        bk = seg(u, .10, .40)
        bx = lerp(2.0, 5.2, bk) if u < .5 else lerp(5.2, 1.95, ease(seg(u, .62, .80)))
        bu(T, t, lt, b, bx, 5.3, -.85 if u < .5 else -.45, z=.02 + .04 * abs(math.sin(9 * t)), look=(-.6, .1), wide=1.5, brow=1.1, tilt=.10 * math.sin(9 * t) * (bk < 1), arms=(2.0, 2.2), blink=lt - 2.7)
        dolly(ease(u), (.45, .35, 1.55), (-.35, .15, 1.65), (.10, 7, 1.35), (.05, 7, 1.55), lerp(23, 21, u), (.06, -.05))
        return {}
    return anim


def s_quiet(S, T):
    """Blue-green moonlight: the hole alone, dark and round, without a flame; at its bottom a pool of mud where the moon swims; bubbles go blop; a frog in the pool, a yurt with one light; Ziad lies on his stomach at the edge with a lantern on a string."""
    P.air("moon52", 1.75)
    stars(260, 72, (24, 44))
    PT = Pit((.4, 9.2), 3.5, 1.9, K.pbr("f_pt6", (.27, .20, .095), .95, bump=1.2, bscale=5, col2=(.19, .15, .075), cscale=1.4), 26, lit=0)
    MD = K.mesh("mud", *(lambda n, k: ((lambda a, q: np.stack([.4 + 2.72 * q * np.cos(a), 9.2 + 2.6 * q * np.sin(a), 0 * a - 1.72], -1).reshape(-1, 3))(*np.meshgrid(np.linspace(0, 2 * PI, n), np.linspace(0, 1, k))), OK.grid(n, k)))(80, 14), K.pbr("f_mud", (.115, .085, .040), .10, coat=1.), None)
    MD.location.z = 0
    ball(glow("f_mon", (.86, .80, .55), .95), None, (-4.4, 30, 9.6), 1.15)
    MR = ball(glow("f_mon", (.86, .80, .55), .95), None, (-.35, 9.9, -1.715), (.42, .30, .004))
    BB = [(ball(K.pbr("f_mud", (.115, .085, .040), .10, coat=1.), None, (0, 0, -30), .1), a, r_, p) for a, r_, p in ((.4, 1.6, 0), (2.2, 1.2, .3), (3.9, 1.9, .55), (5.2, .9, .8), (1.3, 2.1, .15))]
    RN = [(ring(K.pbr("f_mrg", (.32, .26, .13), .3), None, (0, 0, -30), .1, .012), i) for i in range(5)]
    yurt((-4.6, 14.5, 0), 1.15, 0)
    LN = K.empty("lan", (0, 0, 0))
    V.lathe("lan", [(.09, 0), (.10, .03), (.08, .05), (.08, .22), (.10, .24), (.04, .30), (0, .31)], K.pbr("b_gls3", (.9, .72, .34), .1, alpha=.35, coat=1.), LN, n=30)
    ball(glow("b_lmp", (1, .70, .30), 1.6), LN, (0, 0, .13), .055)
    ST = K.tube("stg", [(0, 0, 0)] * 3, .008, IVOR(), None)
    LI = K.light("POINT", (0, 0, 0), 150, (1, .76, .42), .1)
    z = B0.ziad()
    FR = K.empty("frg", (1.55, 8.6, -1.70))
    gm = K.pbr("f_frg", (.16, .36, .085), .25, coat=.9)
    ball(gm, FR, (0, 0, .13), (.20, .17, .13))
    fe = Eyes(FR, (0, -.10, .28), .60, .115, lid=gm)
    TH = ball(K.pbr("f_frt", (.55, .55, .20), .3, coat=.6), FR, (0, -.12, .09), (.13, .08, .08))
    keylight(.85, (0, 1.9, 2.4))

    def anim(t, lt, u):
        for (o, a, r_, p), (g, i) in zip(BB, RN):
            e = (.45 * t + p) % 1
            x, y = .4 + r_ * math.cos(a), 9.2 + .9 * r_ * math.sin(a)
            o.location = (x, y, -1.74)
            s = .26 * ease(min(1, e / .7)) if e < .7 else .001
            o.scale = (s, s, .75 * s)
            q = seg(e, .70, 1.0)
            g.location = (x, y, -1.708) if q > 0 else (0, 0, -30)
            g.scale = (2.2 + 4 * q, 2.0 + 3.6 * q, .6 * (1 - q) + .02)
        MR.scale = (.42 * (1 + .06 * math.sin(3 * t)), .30 * (1 + .06 * math.sin(2.3 * t)), .004)
        th = abs(math.sin(5 * t))
        TH.scale = (.13 + .05 * th, .08 + .05 * th, .08 + .03 * th)
        FR.location.z = -1.70 + .25 * abs(math.sin(PI * seg(u, .60, .70)))
        fe.put((-.4, .7), 1.0, lt - 1.9, 0)
        d = ease(seg(u, .10, .60))
        z.location, z.rotation_euler = (-1.15, 4.55, .20), (-1.28, 0, .12)
        zi(T, t, z, (.30, -.18, 1.85, -1.3, .2), (-.24, -.20, 1.80, -1.3, .2), 1, pitch=.55, yaw=.1 * math.sin(t), brows=1.0, blink=lt - 2.0)
        M_ = Matrix.Translation(z.location) @ z.rotation_euler.to_matrix().to_4x4()
        h_ = M_ @ Vector((.30, -.18, 1.88))
        lp = Vector((h_.x + .10 * math.sin(1.7 * t), h_.y + .15, lerp(h_.z - .5, -1.05, d)))
        LN.location, LI.location = lp, lp + Vector((0, -.15, .15))
        A.pts(ST, [h_, h_.lerp(lp, .5) + Vector((0, 0, .2)), lp + Vector((0, 0, .31))])
        k = ease(u)
        cam((lerp(1.2, .1, k), lerp(-.2, 1.1, k), lerp(3.4, 2.7, k)), (lerp(.2, .1, k), 8.0, lerp(-.1, -.45, k)), lerp(23, 25, k), roll=lerp(-.06, .05, u))
        return {}
    return anim


def s_cold(S, T):
    """The bottom of the cold hole: Burghi in a scarf, breath in clouds, rubs his hands over a cold stone with a sign of matches; calls into a crack; his own voice comes back and pushes his helmet round; an ice drop on his nose."""
    P.air("moon52", 1.6)
    stars(100, 73, (24, 44))
    rk = K.pbr("f_pt6", (.27, .20, .095), .95, bump=1.2, bscale=5, col2=(.19, .15, .075), cscale=1.4)
    dunes(-.05, 74, (1.2, 9.6), (-12, 12), .08, rk)
    n, m = 90, 30
    X, V_ = np.meshgrid(np.linspace(-9, 9, n), np.linspace(0, 1, m))
    K.mesh("wal", np.stack([X, 9.2 + .5 * V_ + .22 * np.sin(2.1 * X + 5 * V_) - .035 * X ** 2, 3.6 * V_ - .1 + .12 * np.sin(2.2 * X) * V_], -1).reshape(-1, 3), OK.grid(n, m), rk, None)
    dk = K.pbr("f_crk", (.020, .014, .008), 1.)
    CR = K.tube("crk", [(1.55, 8.7, .25), (1.45, 8.75, .9), (1.65, 8.8, 1.5), (1.5, 8.85, 2.1)], .30, dk, None, [.6, 1.1, .9, .2])
    CR.scale.y, CR.location.y = .22, 8.75 * .78
    r = random.Random(3)
    for i in range(9):
        ball(STONE9(), None, (.55 + .33 * math.cos(2 * PI * i / 9), 5.55 + .26 * math.sin(2 * PI * i / 9), .07), (.10, .085, .08))
    for i in range(4):
        cyl(BARK(), None, (.55, 5.55, .14 + .03 * i), .045, .50, (PI / 2 - .1, .15, .8 * i), n=16)
    b = burghi()
    B, H_ = bpy.data.objects["b_body"], bpy.data.objects["b_head"]
    ring(MUST(), B, (0, 0, .47), .20, .065)
    K.tube("scf", [(.10, -.18, .46), (.16, -.27, .30), (.14, -.28, .10)], .055, MUST(), B, [1, 1.1, .9])
    K.prim("cone", "ice", ICE(), H_, loc=(.02, -.29, -.10), rot=(PI, 0, 0), radius1=.030, radius2=.003, depth=.17, vertices=20)
    sm = K.pbr("f_brt", (.62, .60, .42), .95, alpha=.40)
    BR = [(ball(sm, None, (0, 0, -30), .05), i / 9, (i * .618) % 1) for i in range(9)]
    WV = [ring(K.pbr("f_ech", (.72, .55, .20), .6, emit=(1, .7, .25), es=.35, alpha=.65), None, (0, 0, -30), .1, .010, (0, PI / 2, 0)) for _ in range(6)]
    K.light("POINT", (-1.5, 4.6, 2.6), 100, (.9, 1, .72), .5)
    keylight(1.1, (0, 1.9, 1.7))

    def anim(t, lt, u):
        rb = 1 - seg(u, .26, .32)
        go = ease(seg(u, .28, .40))
        x = lerp(-.45, .30, go)
        kb = seg(u, .70, .76)
        sp = 2 * PI * 1.5 * ease(seg(u, .70, .94))
        s = math.sin(17 * t)
        bu(T, t, lt, b, x - .35 * kb, 5.0 + .45 * go, lerp(.35, .95, go) - .5 * kb, z=.02 + .012 * abs(math.sin(31 * t)), look=(.6, -.4 * rb), wide=1.3 + .3 * kb, brow=1.2, tilt=.03 * math.sin(33 * t) - .22 * kb * (1 - seg(u, .8, .9)), arms=(lerp(2.55, 1.75, rb) + .10 * s * rb, lerp(2.3, 1.75, rb) - .10 * s * rb), blink=lt - 2.2)
        for o in H_.children:
            if o.name.startswith("hlm"):
                o.rotation_euler.z = sp
        for o, p, c in BR:
            e = (.8 * t + p) % 1
            o.location = (x + .25 + .55 * e, 4.75 + .45 * go - .2 * e, 1.18 + .25 * e + .05 * c)
            o.scale = (.03 + .11 * math.sin(PI * e),) * 3
        for i, o in enumerate(WV):
            out = seg(u, .42 + .025 * (i % 3), .54 + .025 * (i % 3)) if i < 3 else seg(u, .56 + .03 * (i % 3), .70 + .03 * (i % 3))
            if 0 < out < 1:
                e = out if i < 3 else 1 - out
                o.location = (lerp(.95, 1.55, e), lerp(5.6, 8.2, e), lerp(1.25, 1.1, e))
                o.rotation_euler = (0, PI / 2, 1.25)
                o.scale = (1.5 + 2.5 * (e if i < 3 else 1 - e * .4),) * 3
            else:
                o.location = (0, 0, -30)
        dolly(ease(u), (-.75, .65, 1.35), (.15, .85, 1.45), (-.15, 6, 1.10), (.45, 6, 1.18), lerp(26, 26, u), (.05, -.05))
        return {}
    return anim


def s_disco(S, T):
    """The eighties: Ziad on roller skates with a tape player as big as a suitcase on his shoulder rolls along the edge; behind him a spark no bigger than a fly jumps into the hole: whoomp: light as in a dance hall; lamps of copper and green sweep over the sand."""
    P.air("nite52", 1.7)
    stars(200, 75, (24, 44))
    PT = Pit((.8, 11.4), 4.6, 2.4, None, 24, lit=520)
    FL = Flames(PT.spots(210, 28, .45, (.45, 1.1)), 28)
    z = B0.ziad()
    SK = []
    for q in (-1, 1):
        E = K.empty("skt", (0, 0, 0))
        hb(MUST(), E, (0, 0, .075), (.055, .16, .014), bevel=.005)
        for y in (-.10, .10):
            for x in (-.045, .045):
                cyl(S0.TOM(), E, (x, y, .035), .035, .03, (0, PI / 2, 0), n=24)
        ball(INK(), E, (0, -.17, .06), .025)
        SK.append((q, E))
    BX = K.empty("box", (0, 0, 0))
    hb(STEEL(), BX, (0, 0, 0), (.42, .12, .22), bevel=.03)
    SPK = [cyl(INK(), BX, (q * .26, -.125, -.02), .13, .02, (PI / 2, 0, 0), n=50) for q in (-1, 1)]
    for q in (-1, 1):
        ring(BRAS(), BX, (q * .26, -.135, -.02), .13, .012, (PI / 2, 0, 0))
    hb(OLIV(), BX, (0, -.125, .02), (.10, .010, .065), bevel=.01)
    TP = [ring(IVOR(), BX, (q * .045, -.137, .02), .026, .008, (PI / 2, 0, 0)) for q in (-1, 1)]
    K.tube("hdl", [(-.36, 0, .20), (-.32, 0, .32), (.32, 0, .32), (.36, 0, .20)], .018, STEEL(), BX)
    BA = [hb((MUST(), S0.TOM(), OLIV())[i % 3], BX, (-.10 + .04 * i, -.128, .155), (.013, .008, .03), bevel=0) for i in range(6)]
    nm = K.pbr("f_not", (.72, .46, .08), .3, coat=.8, emit=(1, .6, .1), es=.25)
    NT = []
    for i in range(7):
        E = K.empty("not", (0, 0, 0))
        ball(nm, E, (0, 0, 0), (.055, .03, .042), (0, -.4, 0))
        cyl(nm, E, (.048, 0, .11), .010, .24, n=10)
        K.tube("not", [(.048, 0, .23), (.10, 0, .20), (.13, 0, .13)], .014, nm, E, [1.2, 1, .5])
        NT.append((E, i / 7, i))
    SPR = ball(glow("f_spk", (1, .56, .14), 2.2), None, (0, 0, -30), .035)
    LA = [K.light("SPOT", (x, 5.4, 4.6), 0, c, .1, None, None, 26, .3) for x, c in ((-2.4, (1, .55, .16)), (0, (.40, 1, .55)), (2.4, (1, .80, .30)))]
    b = burghi()
    keylight(1.2, (0, 1.9, 1.8))

    def anim(t, lt, u):
        x = lerp(-2.6, .75, ease(seg(u, .0, .55))) + .25 * math.sin(2.2 * t) * (u > .55)
        beat = abs(math.sin(2 * PI * 1.9 * t / 2))
        lnn = .10 * math.sin(4.4 * t)
        z.location = (x, 5.4, .13)
        z.rotation_euler = (0, lnn, .25 * math.sin(2.2 * t))
        zi(T, t, z, (.34, -.02, 1.62, -1.1, .2), (-.48, -.20, 1.20 + .18 * math.sin(4.4 * t), -.4, .3), 1, yaw=-.12, tilt=-.10 + .04 * math.sin(8.8 * t), lean=.03, brows=1.1, blink=lt - 2.2)
        for q, E in SK:
            E.location = (x + q * .09, 5.38 + .10 * math.sin(4.4 * t) * q, .02)
            E.rotation_euler = (0, 0, z.rotation_euler.z)
        BX.location, BX.rotation_euler, BX.scale = (x + .36, 5.36, 1.80 + .015 * beat), (0, lnn - .10, z.rotation_euler.z), (1 + .02 * beat,) * 3
        for o in SPK:
            o.scale = (1 + .10 * beat, 1 + .10 * beat, 1)
        for o in TP:
            o.rotation_euler = (PI / 2, 5 * t, 0)
        for i, o in enumerate(BA):
            o.scale.z = .030 * (.4 + abs(math.sin(9 * t + 1.7 * i)))
        for E, p, i in NT:
            e = (.45 * t + p) % 1
            E.location = (x + .5 + .9 * e + .2 * math.sin(5 * e + i), 5.3, 1.9 + 1.2 * e)
            E.scale = (1.1 * math.sin(PI * min(1, .1 + e)),) * 3
        e = seg(u, .34, .54)
        SPR.location = (lerp(-.3, .9, e), lerp(5.5, 11, e), .5 + 2.6 * e * (1 - e) * 1.6 - 2.0 * e * e) if 0 < e < 1 else (0, 0, -30)
        g = seg(u, .54, .64)
        bst = 1 + 1.2 * math.exp(-9 * max(0, u - .56)) * (u > .56)
        FL.put(t, ease(g) * bst * (1 + .18 * beat) if g > 0 else 0.)
        PT.light(t, ease(g) * bst * (.8 + .4 * beat))
        for i, l in enumerate(LA):
            l.data.energy = 650 * ease(g) * (.5 + .7 * beat)
            tg = Vector((2.2 * math.sin(1.7 * t + 2.1 * i), 6.2 + .8 * math.cos(1.3 * t + i), 0))
            l.rotation_euler = (tg - l.location).to_track_quat("-Z", "Y").to_euler()
        d = ease(seg(u, .62, .70))
        bu(T, t, lt, b, lerp(4.6, 2.35, d), 5.7, -.35 + .5 * math.sin(4.4 * t) * d, z=.02 + .12 * beat * d, look=(-.4, .1), wide=1.4, brow=1.0, tilt=.15 * math.sin(4.4 * t), arms=(1.8 + .6 * math.sin(4.4 * t), 1.8 - .6 * math.sin(4.4 * t)), blink=lt - 3.0)
        dolly(ease(u), (-1.15, .55, 1.25), (.45, .15, 1.50), (-.75, 6, 1.25), (.35, 6, 1.42), lerp(25, 22, u), (.06, -.06))
        return {}
    return anim


def s_tug(S, T):
    """The rope of the quarrel: a strip of old film; on one side the worker of the first story pulls, on the other the professor of the second, both red in the face; in the middle Burghi as a judge with a whistle, and the strip gets longer and longer like cheese."""
    P.air("dawn52", 1.75)
    dunes(0, 76, (1.2, 34), (-18, 18), .12)
    f1 = person("mason", True, False, .92)
    V.lathe("wkh", [(.30, .24), (.262, .26), (.255, .34), (.20, .44), (.08, .485), (0, .49)], MUST(), f1.H, n=60)
    f2 = person("expert1", False, True, .92)
    n = 90
    ST = K.mesh("flm", np.zeros((n * 2, 3)), OK.grid(n, 2), K.pbr("f_flm", (.060, .040, .020), .25, coat=.8), None)
    PE = [hb(IVOR(), None, (0, 0, -30), (.022, .004, .012), bevel=0) for _ in range(56)]
    PC = [hb(K.pbr("f_fr%d" % (i % 3), ((.70, .42, .12), (.52, .30, .09), (.62, .50, .22))[i % 3], .6), None, (0, 0, -30), (.095, .004, .070), bevel=.006) for i in range(16)]
    b = burghi()
    H_ = bpy.data.objects["b_head"]
    cyl(BRAS(), H_, (.10, -.36, -.07), .042, .07, (0, PI / 2, 0), n=24)
    hb(BRAS(), H_, (.04, -.33, -.045), (.045, .022, .016), bevel=.004)
    hb(S0.TOM(), None, (0, 5.4, .012), (.025, .55, .004), bevel=0)
    r = random.Random(3)
    DU = [(ball(K.pbr("f_dst", (.60, .46, .24), .95, alpha=.5), None, (0, 0, -30), .05), i % 2, r.random(), r.random()) for i in range(16)]
    keylight(1.4, (0, 1.9, 1.7))

    def anim(t, lt, u):
        c = .45 * math.sin(2.3 * t) * (1 - .4 * u)
        gap = lerp(1.25, 2.15, seg(u, .15, .95))
        w1, w2 = math.sin(8 * t), math.sin(8 * t + 1.5)
        x1, x2 = -gap + c, gap + c
        f1.R.location, f1.R.rotation_euler = (x1 - .25, 5.6, .02), (0, -.38 - .05 * w1, .55)
        f1.pose(t, look=(.4, 0), wide=1.2, brow=-1.0, yaw=.35, tilt=.06 * w1, blink=9 if u < .6 else .05, a=(.44, -.30, .82), b=(.12, -.42, .80))
        f2.R.location, f2.R.rotation_euler = (x2 + .25, 5.6, .02), (0, .38 + .05 * w2, -.55)
        f2.pose(t, look=(-.4, 0), wide=1.2, brow=-1.0, yaw=-.35, tilt=.06 * w2, blink=lt - 1.8, a=(-.12, -.42, .80), b=(-.44, -.30, .82))
        xs = np.linspace(x1 + .10, x2 - .10, n)
        s = np.linspace(0, 1, n)
        sag = .02 + .16 * seg(u, .5, 1) * np.sin(PI * s)
        zt = .80 - sag + .012 * np.sin(40 * t + 9 * s)
        wd = .115 * (1 - .45 * seg(u, .2, 1) * np.sin(PI * s))
        A.put(ST, np.concatenate([np.stack([xs, 0 * xs + 5.25, zt - wd], -1), np.stack([xs, 0 * xs + 5.25, zt + wd], -1)]))
        for i, o in enumerate(PE):
            q = (i // 2 + .5) / 28
            k = int(q * (n - 1))
            o.location = (xs[k], 5.243, zt[k] + (wd[k] - .020) * (1 if i % 2 else -1))
        for i, o in enumerate(PC):
            q = (i + .5) / 16
            k = int(q * (n - 1))
            o.location = (xs[k], 5.243, zt[k])
            o.scale = ((x2 - x1) / 16 * .40, .004, wd[k] * .58)
        for o, j, p, k in DU:
            e = (1.6 * t + p) % 1
            q = 1 if j else -1
            o.location = ((x2 if j else x1) + q * (.1 - .5 * e), 5.35 - .2 * k, .06 + .25 * e)
            o.scale = (.03 + .09 * math.sin(PI * e),) * 3
        bu(T, t, lt, b, .05, 6.25, .0, z=.02 + .06 * abs(math.sin(5 * t)), look=(.9 * math.sin(3.2 * t), -.1), wide=1.4, brow=1.0, tilt=.08 * math.sin(3.2 * t), arms=(2.1 + .5 * math.sin(3.2 * t), 2.1 - .5 * math.sin(3.2 * t)), blink=lt - 2.1)
        dolly(ease(u), (.65, 1.15, 1.35), (-.35, .15, 1.45), (.15, 6, 1.05), (.0, 6, 1.12), lerp(26, 22, u), (-.05, .05))
        return {}
    return anim


def s_drawers(S, T):
    """A wall of a hundred little drawers up to the sky; Ziad on the ladder pulls one after the other: a moth, a sandwich, a small wind, another smaller cupboard; all the drawers come out by themselves like tongues: empty."""
    P.air("offi51", 1.6)
    hb(O.WOOD(0), None, (0, 5, -.06), (9, 5, .05), bevel=0)
    wd = K.pbr("f_cab", (.30, .155, .055), .55, coat=.4, bump=.4, bscale=10, col2=(.24, .115, .040), cscale=2)
    wd2 = K.pbr("f_cb2", (.42, .235, .085), .5, coat=.5, bump=.4, bscale=12)
    dk = K.pbr("f_crk", (.020, .014, .008), 1.)
    hb(wd, None, (0, 8.0, 2.6), (6.5, .30, 2.9), bevel=.02)
    r = random.Random(12)
    DW = []
    for i in range(15):
        for j in range(10):
            x, z_ = -4.55 + .65 * i, .36 + .47 * j
            E = K.empty("drw", (x, 7.66, z_))
            hb(wd2, E, (0, 0, 0), (.290, .025, .200), bevel=.018)
            ball(BRAS(), E, (0, -.045, .0), .032)
            hb(IVOR(), E, (0, -.030, .105), (.12, .004, .040), bevel=0)
            hb(dk, None, (x, 7.692, z_), (.275, .006, .185), bevel=0)
            hb(wd2, E, (0, .30, -.17), (.26, .28, .012), bevel=0)
            for q in (-1, 1):
                hb(wd2, E, (q * .26, .30, -.05), (.012, .28, .13), bevel=0)
            DW.append((E, i, j, r.random()))
    LD = S0.Ladder(0, 6.9, 3.6)
    z = B0.ziad()
    TG = (7, 5)
    MT = K.empty("mth", (0, 0, 0))
    cyl(LEATHER(), MT, (0, 0, 0), .022, .16, (PI / 2, 0, 0), n=14)
    WG = [K.mesh("mtw", [(0, -.07, 0), (.20, -.10, 0), (.17, .08, 0), (0, .06, 0)], [(0, 1, 2, 3)], K.pbr("f_mtw", (.58, .42, .18), .9), K.empty("mwe", (0, 0, 0), MT), smooth=False) for _ in range(2)]
    SW = K.empty("snd", (0, 0, 0))
    for i in range(3):
        hb((K.pbr("f_tos", (.46, .24, .070), .9, bump=.8, bscale=20), OLIV())[i % 2], SW, (0, 0, .035 * i), (.12, .09, .014), bevel=.008)
    b = burghi()
    keylight(1.4, (0, 2.0, 1.9))

    def anim(t, lt, u):
        al = seg(u, .52, .78)
        for E, i, j, p in DW:
            o = 0.
            if (i, j) == TG:
                o = ease(seg(u, .08, .14)) * (1 - ease(seg(u, .24, .28)))
            if (i, j) == (8, 5):
                o = ease(seg(u, .30, .36)) * (1 - ease(seg(u, .46, .50)))
            d = math.hypot(i - 7, j - 5) / 9
            o = max(o, ease(seg(al, .75 * d, .75 * d + .22)) * (.7 + .3 * math.sin(6 * t + 5 * p)))
            E.location.y = 7.66 - .42 * o
        LD.E.location = (.18, 6.9, 0)
        z.location = (.18, 6.50, 1.05 + .01 * math.sin(3 * t))
        z.rotation_euler = (0, 0, PI - .55 + .55 * ease(seg(u, .55, .66)) * 1.9)
        rt = ease(seg(u, .55, .66))
        zi(T, t, z, (lerp(.34, .50, rt), lerp(-.44, -.24, rt), lerp(1.40, 1.22, rt), -.6 + .6 * rt, .3), (lerp(-.30, -.50, rt), lerp(-.40, -.24, rt), lerp(1.25, 1.22, rt), 0, .3), 1, yaw=-.55 * (1 - rt), pitch=.05, brows=1.2, blink=lt - 2.6)
        f = seg(u, .12, .70)
        MT.location = (.0 + 1.6 * math.sin(3.2 * f * 3) * f, 7.0 - 2.4 * f, 2.75 + .5 * math.sin(7 * f) + .4 * f) if f > 0 else (0, 0, -30)
        MT.rotation_euler = (0, 0, 2 * math.sin(4 * f))
        for k, o in enumerate(WG):
            o.parent.rotation_euler = (0, (1 if k else -1) * .9 * math.sin(28 * t), PI if k else 0)
        e = seg(u, .34, .52)
        SW.location = (.65 + .55 * e, 6.9 - 1.3 * e, 2.75 + .8 * e - 3.4 * e * e) if 0 < e < 1 else (0, 0, -30)
        SW.rotation_euler = (5 * e, 7 * e, 0)
        c = seg(u, .44, .52)
        bu(T, t, lt, b, 1.35, 5.3, -.25, z=.02 + .2 * math.sin(PI * c), look=(-.3, .9), wide=1.4, brow=1.0, tilt=.06 * math.sin(3 * t), arms=(2.2, 2.2), blink=lt - 1.7)
        dolly(ease(u), (-.65, 1.55, 1.75), (.35, -.25, 2.15), (.05, 7, 2.05), (.05, 7, 2.25), lerp(25, 21, u), (.05, -.05))
        return {}
    return anim


def s_book(S, T):
    """A book as big as a barn lies open in the sand: both pages white as sand, nothing on them, only one round hole burnt through; Burghi with a feather pen as long as a lance tries to write: the point dries up; the fire's eye looks through the hole at him."""
    P.air("nite52", 1.95)
    stars(200, 77, (24, 44))
    dunes(-.02, 78, (1.2, 34), (-18, 18), .10, SANDN())
    n, m = 70, 40
    X, V_ = np.meshgrid(np.linspace(0, 1, n), np.linspace(0, 1, m))
    pp = K.pbr("f_pag", (.66, .52, .29), .9, bump=.25, bscale=40, col2=(.58, .43, .22), cscale=1.2)
    cx, cy, rr = .56, .56, .235
    for q in (-1, 1):
        x = q * 2.55 * X
        Zc = 2.75 * V_ + .05
        Y = 7.1 - .55 * np.sin(PI * np.clip(X, 0, 1)) * .55 - .25 * X
        F = OK.grid(n, m)
        if q > 0:
            xc, vc = X.reshape(-1), V_.reshape(-1)
            ed = lambda a: rr * (1 + .06 * np.sin(5 * a) + .05 * np.sin(11 * a + 1))                       # noqa: E731
            keep = [f for f in F if math.hypot(np.mean(xc[list(f)]) - cx, (np.mean(vc[list(f)]) - cy) * 1.08) > ed(math.atan2(np.mean(vc[list(f)]) - cy, np.mean(xc[list(f)]) - cx))]
            F = keep
        o = K.mesh("pag", np.stack([x, Y, Zc], -1).reshape(-1, 3), F, pp, None)
        o.modifiers.new("s", "SOLIDIFY").thickness = .03
        if q < 0:
            hb(LEATHER(), None, (q * 1.35, 7.42, 1.42), (1.38, .06, 1.48), (0, 0, -q * .10), bevel=.02)
    for i in range(46):                                               # the burnt edge
        a = 2 * PI * i / 46
        e = rr * (1 + .06 * math.sin(5 * a) + .05 * math.sin(11 * a + 1))
        xx, vv = cx + e * math.cos(a), cy + e * math.sin(a) / 1.08
        ball(INK(), None, (2.55 * xx, 7.1 - .55 * math.sin(PI * xx) * .55 - .25 * xx - .02, 2.75 * vv + .05), (.075, .03, .075))
    BZ = Blaze(2.3, bags=False)
    LI = K.light("POINT", (1.45, 6.3, 1.5), 60, (1, .5, .15), .3)
    b = burghi()
    PN = K.empty("pen", (0, 0, 0))
    cyl(IVOR(), PN, (0, 0, .75), .022, 1.5, n=16)
    K.prim("cone", "nib", BRAS(), PN, loc=(0, 0, -.07), rot=(PI, 0, 0), radius1=.035, radius2=.003, depth=.16, vertices=16)
    fm = K.pbr("f_fth", (.16, .32, .18), .8, bump=1., bscale=40)
    for i in range(15):
        for q in (-1, 1):
            K.tube("fth", [(0, 0, .62 + .06 * i), (q * .10, 0, .72 + .06 * i), (q * (.19 - .008 * i), 0, .84 + .055 * i)], .017, fm, PN, [1, 1, .3])
    keylight(1.3, (0, 1.9, 1.8))

    def anim(t, lt, u):
        q = ease(seg(u, .44, .60))
        BZ.put((1.42, 8.9, lerp(-2.4, .28, q)), t, 1, (-.8, -.15), 1.25, lt - 2.9, .5, 0, .10, 0, None, 1., mood=-.2)
        LI.data.energy = (60 + 220 * q) * (1 + .12 * math.sin(12 * t))
        w = seg(u, .10, .40)
        bx = -1.25
        sx, sz = -.85 + .30 * math.sin(6 * t) * (0 < w < 1), 1.35 + .10 * math.sin(11 * t) * (0 < w < 1)
        rt = ease(seg(u, .58, .66))
        PN.location, PN.rotation_euler = (sx - .10, 6.55 - .25 * rt, sz - .25 * rt), (.55, -.75 + .10 * math.sin(6 * t) * (0 < w < 1), 0)
        bu(T, t, lt, b, bx - .15 * rt, 5.6, lerp(.95, .55, rt), z=.02 + .10 * abs(math.sin(5 * t)) * (0 < w < 1), look=(.7, .3), wide=1.3 + .4 * rt, brow=1.1, tilt=.06 * math.sin(4 * t) - .1 * rt, arms=(2.1 + .1 * math.sin(6 * t), 1.7 + .7 * rt), blink=lt - 2.0)
        dolly(ease(u), (-.65, .35, 1.45), (.45, .75, 1.55), (-.25, 6.5, 1.35), (.35, 6.5, 1.40), lerp(23, 25, u), (-.05, .05))
        return {}
    return anim
