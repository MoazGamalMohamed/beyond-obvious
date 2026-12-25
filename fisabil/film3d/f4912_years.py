"""FILM 49, scene 12: seventeen years.

Lines: 0 B and how long will they stay angry? two days? | 1 Z seven years went by... and the screaming grew! | 2 B it grew?! they should have gone to sleep! | 3 Z forty-seven crows screamed at the mask... on one single walk! | 4 B and when did all this end? | 5 Z after seventeen years! | 6 B seventeen years?! I shall rust before that! | 7 Z that day he walked with the mask... and nobody screamed! | 8 B did they forgive him... or have the grandchildren forgotten the story?"""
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
    import roost as N0
    import milky as Y0
    from milky import Milk, Boat, insp, room, BRAS, IVOR, LUM, OLIV, STEEL
    from roost import Car, Crow, Flock, Half, Leaves, HTAN, RUBB, STONE9, SHELL, BARK, COPP, FEAT, BEAK, aim, chimney, disguise, fug, litter, mask, masked, noscrew, nut, ridge, roofs, screw, tree, wanted, ziad
    from circus import Dab, Lens, Capsule, Public, master, tent, spot, moss, drops, ground, tophat, earth, DROP, GLASS, GREEN, HONEY, HON2, SAND, GOLDF
    from rogue import GOLD, IRON, RL, RR, ball, cyl, dolly, ease, folk, l3, lerp, mat, ring, seg
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi


def hnd(q, a, y=-.16):
    """Where a person's hand is when the arm is lifted by a (0 hangs down, PI / 2 straight out, PI up); q = +1 screen right, -1 left."""
    return (q * (.26 + .32 * math.sin(a)), y, .80 - .38 * math.cos(a))
SOURCES = [(1, 1, "University of Washington"), (3, 3, "University of Washington"), (5, 5, "University of Washington"), (7, 7, "University of Washington")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_ticket)), dict(t0=w(1) - .3, f=live(s_seven)), dict(t0=w(2) - .3, f=live(s_beds)), dict(t0=w(3) - .3, f=live(s_boxes47)),
            dict(t0=w(4) - .3, f=live(s_glass)), dict(t0=w(5) - .3, f=live(s_rings17)), dict(t0=w(6) - .3, f=live(s_rust)), dict(t0=w(7) - .3, f=live(s_quiet)),
            dict(t0=w(8) - .3, f=live(s_album))]


def s_ticket(S, T):
    """The office for forgiveness: a counter with a crow behind it, a bench; Burghi with a paper number and a small bunch of flowers holds up two claws: two days?; the crow slowly pulls the blind down; the hand of the clock stands still."""
    P.air("room49", 1.1)
    wl = K.pbr("n_wl1", (.10, .13, .075), .85, bump=.3, bscale=6)
    hb(O.WOOD(0), None, (0, 5, -.06), (9, 5, .05), bevel=0)
    hb(wl, None, (-3.4, 6.2, 2.2), (3.2, .10, 2.4), bevel=0)
    hb(wl, None, (4.6, 6.2, 2.2), (3.2, .10, 2.4), bevel=0)
    hb(wl, None, (.6, 6.2, .45), (.82, .10, .47), bevel=0)
    hb(wl, None, (.6, 6.2, 3.4), (.82, .10, 1.2), bevel=0)
    for q in (-1, 1):
        hb(O.WOOD(1), None, (.6 + q * .84, 6.06, 1.55), (.06, .06, .72), bevel=.01)
    hb(O.WOOD(1), None, (.6, 5.98, .92), (1.0, .26, .04), bevel=.02)
    hb(O.WOOD(1), None, (.6, 6.06, 2.25), (.95, .08, .07), bevel=.02)
    hb(LEATHER(), None, (.6, 7.2, 1.6), (1.4, .05, 1.2), bevel=0)
    K.light("POINT", (.6, 6.6, 2.1), 22, (1, .78, .42), .1)
    BLD = hb(MUST(), None, (.6, 6.10, 2.2), (.78, .012, .5), bevel=0)
    RD_ = cyl(BRAS(), None, (.6, 6.09, 1.7), .022, 1.60, (0, PI / 2, 0))
    cyl(IVOR(), None, (2.35, 6.05, 2.2), .34, .05, (PI / 2, 0, 0))
    ring(BRAS(), None, (2.35, 6.02, 2.2), .35, .03, (PI / 2, 0, 0))
    HD = [K.empty("hnd", (2.35, 6.01, 2.2)) for _ in range(2)]
    hb(INK(), HD[0], (0, 0, .09), (.014, .004, .10), bevel=0)
    hb(INK(), HD[1], (0, -.005, .13), (.009, .004, .14), bevel=0)
    for i in range(12):
        a = PI * i / 6
        hb(INK(), None, (2.35 + .28 * math.cos(a), 6.02, 2.2 + .28 * math.sin(a)), (.012, .004, .012), bevel=0)
    hb(O.WOOD(1), None, (-1.75, 5.5, .42), (1.1, .22, .035), bevel=.015)
    for x in (-2.7, -.85):
        hb(INK(), None, (x, 5.5, .2), (.03, .18, .2), bevel=.01)
    OL = [Crow(i, hat=("specs", None)[i]) for i in range(2)]
    WB = [K.tube("web", [(-2.35 + .05 * i, 5.4, .95 - .04 * i), (-2.1, 5.4, .78 - .05 * i), (-1.85 - .05 * i, 5.4, .95 - .04 * i)], .003, IVOR(), None) for i in range(4)]
    C_ = Crow(3, hat="cap")
    TK = hb(IVOR(), None, (0, 0, 0), (.075, .004, .10), bevel=.004)
    TN = hb(S0.TOM(), None, (0, 0, 0), (.045, .003, .012), bevel=0)
    FW = K.empty("flw", (0, 0, 0))
    for i in range(5):
        x = -.10 + .05 * i
        K.tube("flw", [(0, 0, -.12), (x, 0, .10)], .007, OLIV(), FW)
        ball((MUST(), S0.TOM(), COPP(1))[i % 3], FW, (x, -.01, .13), (.042, .025, .042))
    b = fug()
    keylight(1.1, (0, 2.8, 1.5))
    assert WB

    def anim(t, lt, u):
        k = ease(seg(u, .70, .92))
        BLD.scale.z = lerp(.05, .64, k)
        BLD.location.z = 2.22 - lerp(.05, .64, k)
        RD_.location.z = 2.22 - 2 * lerp(.05, .64, k)
        tk = .04 * math.sin(20 * t) * math.exp(-8 * (t % 1))
        HD[0].rotation_euler, HD[1].rotation_euler = (0, 2.2, 0), (0, 5.1 + tk, 0)
        sg = ease(seg(u, .30, .42))
        fw = 1 - ease(seg(u, .86, .94))
        bu(T, t, lt, b, -.42, 5.25, .75 - .35 * sg, z=.0, look=(.5, .25), wide=1.1, brow=1.2 - .4 * (1 - fw), tilt=.08 * math.sin(3 * t), nod=.12 * (1 - fw), arms=(lerp(1.7, 2.65, sg), lerp(2.0, 1.2, 1 - fw)), blink=lt - 1.3)
        FW.location, FW.rotation_euler = (-.81, 4.95, lerp(.62, .92, fw)), (0, lerp(-1.2, -.15, fw), 0)
        TK.location, TK.rotation_euler = (-.09, 4.93, lerp(1.0, 1.38, sg)), (0, .15, .3)
        TN.location, TN.rotation_euler = (-.09, 4.922, lerp(1.0, 1.38, sg)), (0, .15, .3)
        C_.put(t * .4, (.62, 6.25, .95), -.12, 1.35, (-.2, -.15), -.7, .3 * (.52 < u < .60), 0, .05, 0, 0, .5)
        for i, c in enumerate(OL):
            c.put(t * .4, (-2.1 + .55 * i, 5.5, .455), .25, 1.05, (.3, -.2), .8, 0, 0, .30 + .10 * math.sin(1.4 * t), 0, 0, .22)
        dolly(u, (-.75, .25, 1.45), (.45, .55, 1.45), (-.15, 5.5, 1.22), (.45, 5.5, 1.32), lerp(24, 28, u), (.03, -.03))
        return {}
    return anim


def s_seven(S, T):
    """Ziad walks past seven trees in a row; at each a season goes by; on the first sits one crow, on the second three, on the third five... the last one bends with crows; the caw grows with them; his scarf gets longer by a stripe each time."""
    P.air("gold49", 1.1)
    ground((.20, .18, .060), (.25, .155, .050), amp=.03, seed=87)
    litter(110, 88, ((-9, 9), (2.6, 9)))
    CR_, PL = [], []
    NM = (1, 3, 4, 6, 7, 8, 10)
    for i in range(7):
        x = -6.0 + 2.0 * i
        _, Q = tree((x, 6.4, 0), .72 + .10 * i, 231 + i, .85, i)
        for j in range(NM[i]):
            q = Q[(0, 3, 1, 2, 4, 7, 5, 6, 8, 9)[j]]
            c = Crow(3 * i + j, hat=(None, "specs", None, None, "cap", None, None)[(i + j) % 7])
            CR_.append((c, i, j))
            PL.append((q[0], q[1] - .06, q[2]))
    z = ziad((0, 4.6, 0))
    n = 26
    SC = K.mesh("scf", np.zeros((n * 3, 3)), OK.grid(n, 3), K.pbr("n_scs", (.42, .085, .032), .85, bump=.6, col2=(.56, .34, .07), cscale=5), None)
    SC.modifiers.new("s", "SOLIDIFY").thickness = .012
    LV = Leaves(50, 89, ((-8, 8), (3, 8), (0, 4.2)))
    keylight(1.1, (0, 2.8, 1.6))

    def anim(t, lt, u):
        LV.put(t, 1, .8)
        x = lerp(-5.4, 4.7, u)
        st = 6.5 * t
        z.location, z.rotation_euler = (x, 4.6, .02 * abs(math.sin(st))), (0, .02 * math.sin(st), .95)
        zi(T, t, z, (.42, -.20, 1.22 + .04 * math.sin(3 * t), .1, .3), (-.28, -.16 - .10 * math.sin(st), .98, -.1, .1), 1, yaw=-.30 + .15 * math.sin(2 * t), pitch=-.06, brows=.7 + .4 * u, blink=lt - 1.4)
        for (c, i, j), p in zip(CR_, PL):
            d = x - (-6.0 + 2.0 * i)
            on = seg(d, -1.8, -.8)
            c.put(t, p, 0, .80, (max(-.8, min(.8, .5 * (x - p[0]))), -.3), -1., .95 * abs(math.sin(8 * t + 2.1 * j + i)) * (on > .2) * (d < 2.6), .4 * (on > .2), 0, 0, max(-.9, min(.9, .4 * (x - p[0]))), .85)
        a, f = np.meshgrid(np.linspace(0, 1, n), np.linspace(-1, 1, 3))
        L_ = lerp(.35, 2.3, u)
        A.put(SC, np.stack([x - .10 - L_ * a, 4.70 + .06 * np.sin(7 * a * L_ - 6 * t), 1.33 - .10 * a + .05 * np.sin(5 * a * L_ - 5 * t) * a + .055 * f], -1).reshape(-1, 3))
        cam((x + .55 - .2 * u, -.10 + .1 * u, 1.35 + .35 * u), (x + .45, 5.4, 1.35 + .15 * u), lerp(25, 22, u), roll=.03 * math.sin(.8 * t))
        return {}
    return anim


def s_beds(S, T):
    """Burghi has made up a dormitory: eight little beds, eight night caps, a music box; he sings on tiptoe, turns the lamp down...; in the dark sixteen eyes stay open; he turns it up: all asleep; down: open; up...: a pillow hits him."""
    P.air("room49", .85)
    hb(O.WOOD(0), None, (0, 5, -.06), (9, 5, .05), bevel=0)
    hb(K.pbr("n_wl1", (.10, .13, .075), .85, bump=.3, bscale=6), None, (0, 7.4, 2.2), (8, .08, 2.6), bevel=0)
    for i in range(3):
        hb(BRAS(), None, (-2.0 + 2.0 * i, 7.3, 2.1), (.34, .03, .26), bevel=.02)
        hb((OLIV(), PETR(), LEATHER())[i], None, (-2.0 + 2.0 * i, 7.265, 2.1), (.29, .01, .21), bevel=0)
    F_, XY, CP = [], [], []
    for i in range(8):
        x, y = -2.35 + 1.20 * (i % 4) + .35 * (i // 4), 4.9 + 1.45 * (i // 4)
        z_ = .22 * (i // 4)
        hb(O.WOOD(1), None, (x, y + .50, .40 + z_), (.36, .035, .34), bevel=.03)
        hb(O.WOOD(1), None, (x, y - .48, .24 + z_), (.36, .035, .20), bevel=.03)
        hb(O.WOOD(0), None, (x, y, .20 + z_), (.34, .48, .05), bevel=.01)
        hb(IVOR(), None, (x, y + .28, .33 + z_), (.27, .17, .07), bevel=.06)
        n, m = 14, 12
        a, f = np.meshgrid(np.linspace(-1, 1, n), np.linspace(0, 1, m))
        K.mesh("blk", np.stack([x + .36 * a, y - .46 + .62 * f, .25 + z_ + .17 * np.sqrt(np.clip(1 - a ** 4, 0, 1)) + .015 * np.sin(6 * a + 9 * f)], -1).reshape(-1, 3), OK.grid(n, m), (S0.TOM(), MUST(), OLIV(), COPP(1))[i % 4], None)
        c = Crow(i)
        e = K.prim("cone", "ncp", (MUST(), S0.TOM(), IVOR(), OLIV())[i % 4], c.H, loc=(.02, .03, .16), rot=(.0, .45, 0), radius1=.115, radius2=.01, depth=.20, vertices=30)
        ball(IVOR(), c.H, (.075, .03, .255), .030)
        CP.append(e)
        F_.append(c)
        XY.append((x, y, .28 + z_))
    LA = K.empty("lam", (2.55, 5.2, 0))
    cyl(BRAS(), LA, (0, 0, .75), .02, 1.5)
    cyl(BRAS(), LA, (0, 0, .02), .18, .04)
    sm = K.pbr("n_shd2", (.78, .52, .20), .7, emit=(1, .66, .24), es=.8, bump=.2)
    V.lathe("shd", [(.28, -.18), (.17, .16), (.16, .16), (.27, -.18)], sm, LA, n=60).location = (0, 0, 1.55)
    li = K.light("POINT", (2.45, 4.9, 1.5), 60, (1, .76, .40), .15)
    b = fug(False)
    PIL = hb(IVOR(), None, (0, 0, -9), (.20, .09, .14), bevel=.08)
    keylight(.75, (0, 2.8, 1.5))

    def anim(t, lt, u):
        dk = (.24 < u < .42) or (.56 < u < .72)
        lv = .06 if dk else 1.
        li.data.energy = 60 * lv
        sm.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"].default_value = .8 * lv
        for i, (c, (x, y, z_)) in enumerate(zip(F_, XY)):
            c.put(t * .5, (x, y + .16, z_ + .02), .15 * math.sin(3 * i), .92, (.3 * (2.0 - x) / 3 if dk else 0, 0), -.3, 0, 0, .10 if dk else .32, 0 if dk else .14 * (-1) ** i, 0, .9)
            c.e.put((.35 * (1.5 - x) / 3, 0), 1.0 if dk else .02, blink=9 if dk else 0, brow=-.4 if dk else .7)
        e = seg(u, .80, .88)
        h = seg(u, .87, .90)
        PIL.location = (lerp(-1.1, 1.72, e), lerp(5.8, 4.5, e), lerp(.8, 1.28, e) + .8 * math.sin(PI * e)) if e > 0 and u < .90 else (1.72 - .2 * seg(u, .90, .94), 4.35, lerp(1.28, .12, seg(u, .90, .97) ** 2)) if u >= .90 else (0, 0, -9)
        PIL.rotation_euler = (0, 9 * e, .4)
        nt = 1 - seg(u, .20, .24)
        bu(T, t, lt, b, 1.75, 4.65, -.55 - .25 * h, z=.03 * abs(math.sin(3 * t)), look=(-.6, -.1), wide=.8 + .8 * h, brow=lerp(.7, 1.3, h), tilt=.14 * math.sin(2.2 * t) * nt - .30 * math.sin(PI * h) + .03, nod=-.12 * nt, arms=(lerp(1.7, 2.2, u > .2), 1.8 + .3 * math.sin(2.2 * t) * nt), blink=lt - 9)
        dolly(u, (.55, .25, 1.75), (-.35, .15, 1.65), (.05, 5.3, .92), (-.05, 5.3, .95), 24, (-.04, .03))
        return {}
    return anim


def s_boxes47(S, T):
    """An opera house of nothing but crows: three rounds of golden boxes; the cave man strolls over the stage, the first box rises, screams, then the wave runs round: 47 beaks; a counting wheel of brass runs up; his hair stands on end from the wind."""
    P.air("dusk49", .95)
    hb(O.WOOD(1), None, (0, 4.2, .02), (4, 1.3, .06), bevel=.02)
    F_, PL = [], []
    k = 0
    for j, n in enumerate((13, 16, 18)):
        R_ = 3.9 + .32 * j
        z_ = .55 + .95 * j
        aa = np.linspace(PI * .08, PI * .92, 60)
        o = K.mesh("bal", np.concatenate([np.stack([R_ * np.cos(aa), 4.0 + .82 * R_ * np.sin(aa), 0 * aa + z_ + .02], -1), np.stack([(R_ - .06) * np.cos(aa), 4.0 + .82 * (R_ - .06) * np.sin(aa), 0 * aa + z_ - .34], -1)]), OK.grid(60, 2), S0.TOM(), None)
        o.modifiers.new("s", "SOLIDIFY").thickness = .06
        K.tube("rai", [(R_ * math.cos(a), 4.0 + .82 * R_ * math.sin(a), z_ + .04) for a in aa], .035, BRAS(), None)
        K.mesh("wll", np.concatenate([np.stack([(R_ + .9) * np.cos(aa), 4.0 + .82 * (R_ + .9) * np.sin(aa), 0 * aa + z_ - .5], -1), np.stack([(R_ + .9) * np.cos(aa), 4.0 + .82 * (R_ + .9) * np.sin(aa), 0 * aa + z_ + 1.6], -1)]), OK.grid(60, 2), K.pbr("n_opw", (.20, .075, .030), .85, bump=.3), None)
        for i in range(n):
            a = PI * (.10 + .80 * (n - 1 - i) / (n - 1))
            PL.append(((R_ + .20) * math.cos(a), 4.0 + .82 * (R_ + .20) * math.sin(a), z_ - .14, 0))
            F_.append(Crow(k, hat=(None, "bow", None, None, "specs", None, "tie", None, "cap")[k % 9]))
            k += 1
    for i in range(10):
        a = PI * (.08 + .84 * i / 9)
        ball(glow("n_opl", (1, .76, .36), 1.6), None, (3.86 * math.cos(a), 4.0 + .82 * 3.86 * math.sin(a), 1.22), (.05, .05, .07))
    f, m = masked("curator", "cave", (0, 4.4, .08), 0, 1.05)
    HR = [K.tube("hai", [(0, 0, 0)] * 4, .020, K.pbr("n_hai", (.13, .060, .022), .9, bump=1.6, bscale=22), None, [1.3, 1, .7, .3]) for _ in range(16)]
    spot(None, (0, 4.4, .085), .75)
    keylight(1.0, (0, 2.8, 1.8))
    assert m

    def anim(t, lt, u):
        x = lerp(-1.5, .55, ease(seg(u, .0, .60)))
        w = math.sin(7 * t) * (u < .6)
        f.R.location, f.R.rotation_euler = (x, 4.4, .08 + .03 * abs(w)), (0, .05 * w, .5 * (u < .6))
        wd = ease(seg(u, .55, .75))
        f.pose(t, (.4 * math.sin(5 * t), .5), 1. + .5 * wd, .6 + .6 * wd, .3 * math.sin(3 * t) * wd, -.10 * wd, .06 * math.sin(20 * t) * wd, blink=lt - 9, a=hnd(1, .3 + 1.9 * wd), b=hnd(-1, .3 + 1.9 * wd))
        bpy.context.view_layer.update()
        for i, o in enumerate(HR):
            a = PI * (i + .5) / 16
            p = f.H.matrix_world @ Vector((.21 * math.cos(a), 0, .20 + .22 * math.sin(a)))
            d = Vector((math.cos(a), .3, math.sin(a)))
            wv = Vector((.05 * math.sin(16 * t + i), 0, .03 * math.cos(13 * t + i)))
            A.pts(o, [p + d * (.02 + .10 * wd * j) + wv * j * wd for j in range(4)])
        for i, (c, (px, py, pz, r_)) in enumerate(zip(F_, PL)):
            s_ = .12 + .60 * (i / 47)
            on = ease(seg(u, s_, s_ + .05))
            cr = -math.atan2(px, 4.6) * .9
            c.put(t, (px, py, pz + .14 * on), cr, .92, (0, -.4), -1., 1.0 * on * abs(math.sin(8 * t + 1.7 * i)), .6 * on, -.05, 0, 0, .8 + .2 * on, .0)
        k_ = ease(u)
        dolly(k_, (-.35, .35, 1.05), (.25, -1.15, 1.85), (-.15, 5.4, 1.15), (.0, 5.6, 1.45), lerp(25, 21, k_), (-.05, .04))
        return {}
    return anim


def s_glass(S, T):
    """Burghi inside an hour glass as large as a house: walnuts run instead of sand, up to his neck; he looks up: the upper bulb is still full; he digs, climbs, slides back; a crow turns the glass over: all begins again."""
    P.air("gold49", 1.0)
    ground((.24, .15, .055), (.17, .13, .045), amp=.05, seed=91)
    litter(60, 92)
    for i in range(5):
        tree((-6 + 3 * i, 11 + (i % 2), 0), 1.7, 241 + i, 1.1, i)
    G_ = K.empty("hgl", (.25, 5.4, 1.85))
    pr = [(.95, -1.62), (1.0, -1.2), (.88, -.70), (.50, -.28), (.13, -.03), (.13, .03), (.50, .28), (.88, .70), (1.0, 1.2), (.95, 1.62)]
    V.lathe("hgl", pr, K.pbr("n_gls", (.75, .80, .62), .03, alpha=.09, coat=1.), G_, n=90)
    for q in (-1, 1):
        cyl(O.WOOD(1), G_, (0, 0, q * 1.70), 1.18, .14, n=80)
        ring(BRAS(), G_, (0, 0, q * 1.62), .97, .04)
    for i in range(4):
        a = PI / 4 + PI * i / 2
        cyl(O.WOOD(1), G_, (1.05 * math.cos(a), 1.05 * math.sin(a), 0), .05, 3.35)
    r = random.Random(4)
    m = SHELL()
    LO, UP = [], []
    for i in range(130):
        a, R_ = r.uniform(0, 2 * PI), .86 * math.sqrt(r.random())
        LO.append((ball(m, None, (0, 0, -9), (.105, .095, .105)), R_ * math.cos(a), R_ * math.sin(a), r.random()))
    for i in range(110):
        h = r.random() ** .6
        a, R_ = r.uniform(0, 2 * PI), (.10 + .78 * min(1, h * 1.35)) * math.sqrt(r.random())
        UP.append(ball(m, None, (.25 + R_ * math.cos(a), 5.4 + R_ * math.sin(a), 1.85 + .14 + 1.0 * h), (.105, .095, .105)))
    DN = [(ball(m, None, (0, 0, -9), (.105, .095, .105)), i) for i in range(7)]
    b = fug()
    C_ = Crow(0, hat="tie")
    keylight(1.1, (0, 2.8, 1.8))
    assert UP

    def anim(t, lt, u):
        h = lerp(.30, .82, ease(seg(u, 0, .9)))
        for o, x, y, q in LO:
            R_ = math.hypot(x, y)
            o.location = (.25 + x, 5.4 + y, .32 + q * h * (1.05 - .55 * R_ / .86))
        for o, i in DN:
            e = (1.6 * t + i / 7) % 1
            o.location = (.25 + .10 * math.sin(3 * i) * e, 5.4 - .10 * e, lerp(1.85, 1.0 + .3 * h, e ** 2))
            o.rotation_euler = (6 * e, 3 * e, i)
        cl = math.sin(PI * seg(u, .40, .72))
        hit = math.exp(-10 * ((1.6 * t) % 1))
        bu(T, t, lt, b, .25 + .10 * math.sin(3 * t) * cl, 5.15, .2 * math.sin(1.7 * t), z=lerp(.02, .42, seg(u, 0, .9)) + .28 * cl, look=(.2 * math.sin(2 * t), .8 - .5 * (u > .8)), wide=1.3, brow=1.3, tilt=.05 * hit + .10 * math.sin(6 * t) * cl, nod=-.08, arms=(lerp(1.9, 2.8 + .3 * math.sin(9 * t), cl > .1), lerp(1.9, 2.8 - .3 * math.sin(9 * t), cl > .1)), blink=lt - 9)
        C_.put(t, (-1.62, 4.9, .02), .85, 1.35, (.4, .4), -.4, 0, 0, .05, .12 * math.sin(1.3 * t), .2, .7)
        dolly(u, (-.75, -.25, 1.25), (.55, -.45, 1.65), (.05, 5.3, 1.45), (.10, 5.3, 1.62), 24, (.05, -.05))
        return {}
    return anim


def s_rings17(S, T):
    """The end of a felled giant of a tree, as high as a man; a warm light travels from the heart to the bark, ring by ring; with every ring a small tin man with a beard goes one step; Ziad's finger follows to the seventeenth; there sits a sleeping crow and opens one eye."""
    P.air("park49", 1.1)
    ground((.20, .18, .060), (.25, .155, .050), amp=.04, seed=95)
    litter(80, 96)
    for i in range(5):
        tree((-6 + 3 * i, 10 + (i % 2), 0), 1.6, 251 + i, 1.1, i)
    cx, cz = .35, 1.12
    cyl(BARK(), None, (cx, 6.7, cz), 1.27, 3.2, (PI / 2, 0, 0), n=90)
    cyl(K.pbr("n_cut", (.66, .42, .18), .8, bump=.5, bscale=22), None, (cx, 5.08, cz), 1.20, .02, (PI / 2, 0, 0), n=90)
    r = random.Random(7)
    RG = []
    for i in range(17):
        R_ = .075 + .0655 * i
        m = K.pbr(f"n_rn{i}", (.36, .175, .060), .8, emit=(1, .62, .16), es=.0)
        n = 70
        w = [r.uniform(-.008, .008) for _ in range(6)]
        pts = [(cx + (R_ + sum(w[k] * math.sin((k + 2) * a + k) for k in range(6))) * math.cos(a), 5.065, cz + (R_ + sum(w[k] * math.sin((k + 2) * a + k) for k in range(6))) * math.sin(a)) for a in np.linspace(0, 2 * PI, n)]
        K.tube("rng", pts, .011, m, None)
        RG.append((m, R_))
    for i in range(5):
        a = .4 + 1.26 * i
        K.tube("crk", [(cx + .1 * math.cos(a), 5.06, cz + .1 * math.sin(a)), (cx + 1.1 * math.cos(a + .06), 5.06, cz + 1.1 * math.sin(a + .06))], .006, LEATHER(), None, [.3, 1.2])
    MN = K.empty("tin", (0, 0, 0))
    ball(LEATHER(), MN, (0, 0, .10), (.05, .03, .07))
    ball(K.pbr("n_hnd", (.62, .36, .20), .7), MN, (0, 0, .20), (.045, .035, .05))
    BR_ = ball(IVOR(), MN, (0, -.02, .16), (.035, .025, .03))
    for q in (-1, 1):
        hb(LEATHER(), MN, (q * .022, 0, .02), (.014, .014, .03), bevel=.004)
    C_ = Crow(0)
    z = ziad((-1.60, 4.75, 0))
    LV = Leaves(22, 97)
    keylight(1.1, (0, 2.8, 1.5))

    def anim(t, lt, u):
        LV.put(t)
        g = 17 * ease(seg(u, .06, .74))
        for i, (m, R_) in enumerate(RG):
            m.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"].default_value = .55 * seg(g, i, i + .6) + 1.4 * math.exp(-((g - i - .5) / .7) ** 2) * (g < 17)
        a = PI * .80
        R_ = .075 + .0655 * max(0, g - 1)
        p = Vector((cx + R_ * math.cos(a), 5.0, cz + R_ * math.sin(a)))
        st = abs(math.sin(PI * g))
        MN.location = p + Vector((0, 0, .03 * st))
        MN.rotation_euler = (0, .15 * math.sin(PI * g), 0)
        MN.scale = (1.25,) * 3
        BR_.scale = (.035, .025, .02 + .075 * g / 17)
        BR_.location.z = .175 - .07 * g / 17
        o = ease(seg(u, .80, .86))
        C_.put(t * .5, (cx - .15, 5.6, cz + 1.24), .1, 1.05, (-.5 * o, -.6 * o), .8 - .9 * o, 0, 0, .30 - .15 * o, .12, 0, .7)
        c1 = lerp(.02, .9, o)
        C_.e.put((-.5 * o, -.6 * o), c1, blink=0 if o < .3 else 9, brow=.6)
        h = Vector((min(.62, p.x - .12 - (-1.60)), -.10, min(1.55, p.z - .02)))
        zi(T, t, z, (min(.60, h.x), h.y, h.z, .1, .1), (-.30, -.19, .98, 1.05, .35), 1, yaw=.8, pitch=-.05, brows=.7 + .4 * o, blink=lt - 1.9)
        dolly(ease(u), (.15, 1.35, 1.35), (-.15, .15, 1.45), (.15, 5.1, 1.15), (.0, 5.1, 1.35), lerp(28, 25, u), (-.03, .04))
        return {}
    return anim


def s_rust(S, T):
    """Burghi sees himself in seventeen years: spots of rust run over his belly, a spring squeaks out, ivy climbs up to his ears, a mushroom on his shoulder; a very old crow with a beard comes with an oil can, looks him up and down, and oils itself."""
    P.air("dusk49", 1.05)
    ground((.18, .16, .060), (.22, .14, .050), amp=.05, seed=99)
    litter(120, 100)
    for i in range(7):
        cyl(BARK(), None, (-6 + 2.0 * i, 9.0 + (i % 3) * .7, 2.4), .22, 5.6)
    b = fug()
    B_, H_ = bpy.data.objects["b_body"], bpy.data.objects["b_head"]
    r = random.Random(5)
    rs = [K.pbr(f"n_rs{i}", c, .95, bump=1.6, bscale=30) for i, c in enumerate(((.30, .095, .025), (.22, .070, .022), (.40, .16, .040)))]
    SP_ = []
    for i in range(70):
        a, h = r.uniform(PI, 2 * PI), r.uniform(-.8, .8)
        if i % 5 < 3:
            q = math.sqrt(1 - h * h)
            o = ball(rs[i % 3], B_, (.285 * q * math.cos(a), .285 * q * math.sin(a), .19 + .235 * h), (.05, .05, .05))
        else:
            q = math.sqrt(1 - h * h)
            if math.sin(a) < -.6 and h < .4:
                continue
            o = ball(rs[i % 3], H_, (.335 * q * math.cos(a), .275 * q * math.sin(a), .20 + .235 * h), (.05, .05, .05))
        SP_.append((o, r.uniform(.03, .075), r.random()))
    n = 40
    IV = [K.tube("ivy", [(0, 0, 0)] * n, .016, OLIV(), None) for _ in range(2)]
    LF_ = [(ball((OLIV(), COPP(2))[i % 4 == 0], None, (0, 0, -9), (.065, .012, .048), (r.uniform(-.5, .5), r.uniform(-1, 1), 0)), i % 2, (i // 2 + 1) / 13) for i in range(26)]
    MS = K.empty("msh", (.26, 0, .40), B_)
    cyl(IVOR(), MS, (0, 0, .05), .022, .10)
    V.lathe("msh", [(0, .08), (.05, .07), (.10, .0), (.08, .0), (0, .02)], S0.TOM(), MS, n=30).location = (0, 0, .08)
    C_ = Crow(0, hat="specs")
    for i in range(7):
        K.tube("obd", [(-.045 + .015 * i, -.12, -.08), (-.05 + .016 * i, -.135, -.18), (-.03 + .010 * i, -.13, -.27)], .012, IVOR(), C_.H, [1, 1, .4])
    CN = K.empty("oil", (0, 0, 0))
    V.lathe("oil", [(0, 0), (.09, 0), (.09, .06), (.02, .13), (0, .13)], BRAS(), CN, n=36)
    K.tube("oil", [(0, 0, .12), (-.06, 0, .22), (-.17, 0, .27)], .008, BRAS(), CN)
    DP = ball(K.pbr("n_oil", (.10, .06, .025), .1, coat=1.), None, (0, 0, -9), .014)
    CT = K.tube("cst", [(0, 0, .14), (.03, .02, .40), (-.03, .02, .62)], .015, O.WOOD(0), None)
    keylight(1.1, (0, 2.8, 1.5))

    def anim(t, lt, u):
        g = ease(seg(u, .06, .60))
        for o, s_, q in SP_:
            k = seg(g, q * .8, q * .8 + .2)
            o.scale = (s_ * k + .0002,) * 3
        x, y = -.05, 4.65
        sq = .5 * abs(math.sin(9 * t)) * (.18 < u < .60)
        bu(T, t * (1 - .7 * g), lt, b, x, y, .10, z=0, look=(.75 * seg(u, .62, .7) + .4 * math.sin(3 * t) * (u < .5), -.3 * seg(u, .62, .7)), wide=lerp(1.4, .9, g), brow=1.3, tilt=.10 * sq + .16 * g, arms=(1.5, lerp(2.3, 1.3, g)), blink=lt - 9)
        for k, o in enumerate(IV):
            pts = []
            for j in range(n):
                f = j / (n - 1) * max(.02, g)
                a = 2 * PI * 2.1 * f + PI * k
                R_ = (.07 + .26 * math.sin(PI * min(1, max(0, (f - .20) / .42))) ** .6) if f < .62 else .16 + .22 * math.sin(PI * min(1, (f - .62) / .40)) ** .6
                pts.append((x + R_ * math.cos(a), y + R_ * math.sin(a) * .95, .02 + 1.45 * f))
            A.pts(o, pts)
            for l_, kk, ff in LF_:
                if kk == k:
                    l_.location = Vector(pts[min(n - 1, int(ff * (n - 1)))]) + Vector((0, -.02, .02)) if g > .05 else (0, 0, -9)
        MS.scale = (max(.001, ease(seg(u, .40, .54))) * 1.1,) * 3
        cx = lerp(3.0, 1.0, ease(seg(u, .50, .72)))
        C_.put(t, (cx, 4.45, .02), lerp(-1.3, -.75, seg(u, .7, .74)), 1.15, (-.4, .25 * math.sin(4 * t) if .72 < u < .82 else -.1), .7, 0, .3 * (u < .72), .10 + .3 * seg(u, .86, .92), 0, 0, .45)
        ol = ease(seg(u, .84, .90))
        CN.location, CN.rotation_euler = (cx - .02 + .30 * ol, 4.12, .40 + .42 * ol), (0, -.7 * ol, 0)
        e = (2.2 * t) % 1
        DP.location = (cx + .12, 4.14, 1.02 - .3 * e) if u > .90 else (0, 0, -9)
        CT.location, CT.rotation_euler = (cx + .40, 4.4, 0), (0, .08 * math.sin(4 * t) * (u < .72), 0)
        dolly(u, (-.55, .55, 1.15), (.45, .65, 1.25), (-.05, 4.6, .92), (.40, 4.6, .90), lerp(28, 26, u), (.04, -.04))
        return {}
    return anim


def s_quiet(S, T):
    """Spring: the same avenue, small cream blossoms, soft light; the man with the mask walks, his hair grey, a stick; the crows on the grass eat, preen, one hops out of his way without looking up; he stops, takes breath... nothing; only a bee; he lifts the mask a finger's breadth and listens."""
    P.air("park49", 1.3)
    ground((.18, .24, .065), (.26, .26, .070), amp=.03, seed=103)
    hb(K.pbr("n_pth", (.42, .31, .16), .95, bump=.8, bscale=12), None, (0, 5.0, .0), (12, .62, .012), bevel=0)
    r = random.Random(6)
    bl = [K.pbr(f"n_bl{i}", c, .7, sss=.3, bump=.6, bscale=20) for i, c in enumerate(((.80, .72, .46), (.72, .66, .36), (.42, .50, .16)))]
    for i in range(7):
        x, y = -6.3 + 2.1 * i, 7.6 + .5 * (i % 2)
        tree((x, y, 0), 1.35, 261 + i, 0)
        for j in range(46):
            a, R_ = r.uniform(0, 2 * PI), 1.35 * math.sqrt(r.random())
            ball(bl[j % 3], None, (x + R_ * math.cos(a), y + .4 + .7 * R_ * math.sin(a), 3.0 + r.uniform(-.45, .95) * (1 - .3 * R_)), (r.uniform(.14, .26),) * 2 + (.14,))
    for i in range(50):
        x, y = r.uniform(-4.5, 4.5), r.choice((r.uniform(3.2, 4.2), r.uniform(5.9, 7.2)))
        ball((MUST(), IVOR())[i % 2], None, (x, y, .05), (.035, .035, .018))
    f, m = masked("curator", "cave", (0, 0, 0), 0, 1.15)
    ST = cyl(O.WOOD(0), None, (0, 0, 0), .016, .85)
    F_ = [Crow(i, hat=(None, "specs", None, "bow", None, None, "tie")[i % 7]) for i in range(9)]
    PT = [(ball(bl[i % 2], None, (0, 0, -9), (.030, .022, .005)), r.random(), r.random(), r.random()) for i in range(40)]
    BE = K.empty("bee", (0, 0, 0))
    ball(MUST(), BE, (0, 0, 0), (.040, .026, .028))
    hb(INK(), BE, (.005, 0, 0), (.008, .027, .029), bevel=.004)
    for q in (-1, 1):
        ball(K.pbr("n_wng", (.9, .85, .6), .1, alpha=.45), BE, (0, q * .02, .035), (.020, .035, .006), (q * .5, 0, 0))
    keylight(1.15, (0, 2.8, 1.5))

    def anim(t, lt, u):
        for i, (o, p, q, h) in enumerate(PT):
            e = (h + .10 * t) % 1
            o.location = (-4 + 8 * p + .3 * math.sin(2 * t + i), 3.8 + 3.5 * q, 3.2 - 3.2 * e)
            o.rotation_euler = (2 * t + i, t, 0)
        x = lerp(-1.65, .55, ease(seg(u, 0, .58)))
        w = math.sin(4.2 * t) * (u < .56)
        f.R.location, f.R.rotation_euler = (x, 5.0, .02 * abs(w)), (.05, .04 * w, .75 - .6 * seg(u, .56, .66))
        ls = ease(seg(u, .60, .70))
        f.pose(t, (.4 * math.sin(2 * t), 0), .9, .8, .5 * math.sin(1.8 * t) * ls, .05, .12 * ls, blink=lt - 9, a=(.34, -.38, .62 + .03 * w), b=(lerp(-.34, -.26, ls), lerp(-.10, -.18, ls), lerp(.50, 1.18, ls)))
        lf = ease(seg(u, .72, .80))
        m.location, m.rotation_euler = (0, -.02 - .04 * lf, .20 + .16 * lf), (-.35 * lf, 0, 0)
        bpy.context.view_layer.update()
        h = f.B.matrix_world @ Vector((.34, -.40, .62))
        ST.location, ST.rotation_euler = (h.x + .02, h.y, .42), (0, .05 * w, 0)
        for i, c in enumerate(F_):
            cx, cy = ((-2.3, 4.15), (-1.35, 5.95), (-.55, 4.1), (.25, 5.9), (1.05, 4.15), (1.75, 5.75), (2.4, 4.4), (-.2, 6.6), (1.35, 6.7))[i]
            hp = seg(x - cx, -.65, -.15) * (i == 2)
            pk = max(0, math.sin(2.6 * t + 1.9 * i)) ** 2
            c.put(t, (cx + .35 * hp, cy - .30 * hp, .02 + .15 * math.sin(PI * hp)), .8 * math.sin(2.4 * i), 1.0, (0, -.5), .7, 0, 0, .75 * pk, .10 * math.sin(1.1 * t + i), .3 * math.sin(.7 * t + i), .65)
        BE.location = (.95 + .55 * math.sin(1.7 * t), 4.3 + .2 * math.cos(2 * t), 1.25 + .22 * math.sin(3.1 * t))
        BE.rotation_euler = (0, 0, 1.2 * math.cos(1.7 * t))
        dolly(u, (-.95, .35, 1.25), (.65, .55, 1.35), (-.65, 5.1, 1.02), (.45, 5.1, 1.08), lerp(25, 28, u), (-.02, .03))
        return {}
    return anim


def s_album(S, T):
    """A family wall in a hollow tree: great-grandfather with medals and a very grim face, grandfather grim, mother half grim, the youngest one, real, sits below with a rolled-up poster; it unrolls it, turns it round, turns it again: who is that?; behind it Burghi shows his own face, hopefully."""
    P.air("room49", 1.1)
    for i in range(17):
        a = PI * i / 16
        cyl(BARK(), None, (4.4 * math.cos(a), 5.0 + 2.6 * math.sin(a), 2.2), .50, 5.)
    hb(O.WOOD(0), None, (0, 5, -.06), (9, 5, .05), bevel=0)
    fr = ((-1.75, 2.02, 1.18), (-.55, 2.15, 1.0), (.60, 2.05, .86), (1.60, 1.95, .72))
    PR = []
    for i, (x, z_, s_) in enumerate(fr):
        E = K.empty("frm", (x, 6.7, z_))
        E.scale, E.rotation_euler = (s_,) * 3, (0, .05 * (-1) ** i, 0)
        ring((BRAS(), O.WOOD(1))[i % 2], E, (0, 0, 0), .50, .055, (PI / 2, 0, 0))
        cyl(K.pbr("n_cnv", (.52, .38, .18), .9, bump=.4), E, (0, .03, 0), .50, .02, (PI / 2, 0, 0))
        c = Crow(i, hat=("specs", "cap", "bow", None)[i])
        PR.append((c, x, z_, s_))
    for i in range(3):
        ball((BRAS(), S0.TOM(), MUST())[i], PR[0][0].B, (-.07 + .07 * i, -.185, .05), (.026, .010, .026))
    K.tube("shl", [(-2.6, 6.4, .95), (2.4, 6.4, .95)], .04, BARK(), None)
    for i in range(5):
        cyl(IVOR(), None, (-2.2 + 1.05 * i, 6.35, 1.06), .035, .14)
        ball(glow("n_cdl", (1, .74, .34), 2.2), None, (-2.2 + 1.05 * i, 6.35, 1.17), (.018, .018, .036))
    SM = Crow(5)
    W_ = wanted(None, (0, 0, 0), .78, 0)
    b = fug()
    keylight(1.15, (0, 2.8, 1.5))

    def anim(t, lt, u):
        for i, (c, x, z_, s_) in enumerate(PR):
            c.put(t * .2, (x, 6.62, z_ - .42 * s_), 0, 1.02 * s_, (.1, -.2), (-1., -.9, -.2, .7)[i], 0, 0, .05, 0, .05, .75)
        un = ease(seg(u, .10, .22))
        t1, t2 = ease(seg(u, .32, .42)), ease(seg(u, .54, .64))
        W_.location = (-.35, 4.18, .72)
        W_.scale = (.78, .78, .78 * max(.04, un))
        W_.rotation_euler = (-.10, PI * (1 - t1) + 2 * PI * t2 + .03 * math.sin(3 * t), .12)
        q = .30 * math.sin(PI * seg(u, .26, .48)) - .30 * math.sin(PI * seg(u, .50, .72))
        SM.put(t, (-1.12, 4.35, .02), .75 + .6 * ease(seg(u, .82, .90)), 1.0, (.5, .1), .7, .2 * (.7 < u < .76), 0, .08, q, 0, 1.0)
        sm = ease(seg(u, .70, .82))
        bu(T, t, lt, b, .98, 4.85, -.25 * sm, z=0, look=(-.7, -.4), wide=1.1, brow=1.2, tilt=.16 * math.sin(4 * t) * sm, nod=.10, arms=(lerp(1.6, 2.4, sm), lerp(1.6, 2.4, sm)), blink=lt - 1.8)
        dolly(ease(u), (-.75, 1.05, 2.05), (.25, .55, 1.25), (-.55, 6.0, 1.85), (.05, 5, .98), lerp(25, 27, u), (.04, -.03))
        return {}
    return anim
