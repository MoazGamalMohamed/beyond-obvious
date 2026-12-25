"""FILM 54, scene 1: a customer without a stitch

Lines: 0 B don't move! I am looking for the stitches! | 1 Z what are you doing? this is our first customer! | 2 B a customer?! a duck's bill and a beaver's tail! | 3 Z and the fur of the otter, and feet like oars! | 4 B somebody took four animals and made this! | 5 Z we are two tailors, we shall find out if it is made! | 6 B give me the big scissors! | 7 Z no scissors here! a scholar was there before you! | 8 B a scholar cut the poor thing?! and when was that?"""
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
    import club as CB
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
    from taxi import CANV, LAVA, MUST, PETR, clouds, stars
    from iceship import parcel
    import atlas as M0
    import lostprop as L0
    import firehole as B0
    from firehole import RED
    import skymeat as M3
    import tailor as M4
    from skymeat import Puff, cloud, doctor, meadow, postman, prof, tree
    from tailor import FC, FELT, FUR, PAPER, THR, Beaver, Duck, Hen, Mach, Moth, Otter, Plat, Sciss, Viper, baby, bench, burghi, button, cushion, egg, flow, moon, needle, patch, pin, ribbon, shop, spool, stitches, thimble, threadriver, ziad
    import milky as Y0
    from atlas import coast, palm
    from lostprop import carton, crate, dbell, hammer, person
    from milky import room, BRAS, IVOR, OLIV, STEEL
    from circus import DROP, GLASS, tophat
    from rogue import GOLD, IRON, RL, RR, ball, cyl, dolly, ease, folk, l3, lerp, mat, ring, seg
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi


def hnd(q, a, y=-.16):
    """Where a person's hand is when the arm is lifted by a (0 hangs down, PI / 2 straight out, PI up); q = +1 screen right, -1 left."""
    return (q * (.26 + .32 * math.sin(a)), y, .80 - .38 * math.cos(a))
SOURCES = [(3, 3, "BBC Science Focus")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_lens)), dict(t0=w(1) - .3, f=live(s_rolls)), dict(t0=w(2) - .3, f=live(s_honk)), dict(t0=w(3) - .3, f=live(s_row)),
            dict(t0=w(4) - .3, f=live(s_machine)), dict(t0=w(5) - .3, f=live(s_street)), dict(t0=w(6) - .3, f=live(s_big)), dict(t0=w(7) - .3, f=live(s_bow)),
            dict(t0=w(8) - .3, f=live(s_hug))]


def _stand(x=0., y=5.4, h=.45, r=.62):
    """The round step on which a customer is measured."""
    V.lathe("std", [(0, 0), (r + .06, 0), (r + .06, .06), (r, .10), (r, h - .06), (r + .04, h - .04), (r + .04, h), (0, h)], O.WOOD(1), None, n=80).location = (x, y, 0)
    cyl(FELT(0), None, (x, y, h + .008), r - .03, .016, n=70)
    stitches([[(x + (r - .08) * math.cos(a), y + (r - .08) * math.sin(a), h + .018) for a in np.linspace(0, 2 * PI, 50)]], THR(4), .08, .05, .012, .008)
    return h + .016


def s_lens(S, T):
    """First picture: on the measuring step stands the animal upright, arms wide, like a customer; Burghi whirls round him once with a lens as big as his head, the tape measure flies behind him in a ring; he stops with a giant eye in the glass; the animal looks at us."""
    P.air("shop54", 1.8)
    shop(0, 8.4, 1)
    h = _stand(.0, 5.6)
    p = Plat()
    b, _ = burghi()
    LN = CB.lens(None, 2.9)
    TP = ribbon("tpe", [(math.cos(a), math.sin(a), 0) for a in np.linspace(0, 5, 60)], .07)
    ce = cushion(None, (1.9, 5.9, .55), .9, 4)
    spool(None, (1.9, 5.9, 0), .56, 1)
    spool(None, (-2.5, 6.4, 0), 1.0, 2)
    keylight(1.4, (0, 1.4, 1.9))

    def anim(t, lt, u):
        k = ease(seg(u, .0, .52))
        a = lerp(-.08 * PI, .96 * PI, k)
        q = 1.38
        x, y = q * math.cos(a), 5.6 + .72 * q * math.sin(a)
        run = 0 < k < 1
        bu(T, t, lt, b, x, y, math.atan2(-x, 5.6 - y) * -1 + PI if k < 1 else math.radians(28), z=.02 + .03 * abs(math.sin(14 * t)) * run, look=(.6, .1) if k == 1 else (0, 0), wide=1.35, brow=-.3, tilt=.16 * run, nod=.06, arms=(1.2, 1.9), blink=lt - 3.4)
        c = Vector((b.location.x, b.location.y, 0))
        d = (Vector((0, 5.6, 0)) - c).normalized()
        LN.location = c + d * .56 + Vector((0, -.12, 1.52 + .02 * math.sin(5 * t)))
        LN.rotation_euler = (0, 0, math.atan2(d.x, -d.y) if k < 1 else .5)
        n = 60
        fl = 1 - ease(seg(u, .56, .74))
        pts = []
        for i in range(n):
            f = i / (n - 1)
            b_ = a - 5.0 * f
            pts.append(Vector(((.62 + .34 * f) * math.cos(b_), 5.6 + .55 * (.8 + .5 * f) * math.sin(b_), lerp(.50 + .02 * i % .1, .62 + .75 * f + .10 * math.sin(9 * f + 6 * t), fl))))
        A.put(TP, np.array([w for i, q_ in enumerate(pts) for w in (tuple(q_ - Vector((0, 0, .035))), tuple(q_ + Vector((0, 0, .035))))]))
        p.put(t, (0, 5.72, h + .36), .0, 1.25, (.75 * math.cos(a), .1) if k < 1 else (0, -.1), 1.0, lt - 2.9, .5, tail=.25, nod=1.15 + .06 * math.sin(3 * t), pitch=-1.25, swim=.5, yaw=.35 * math.cos(a) * (k < 1), open=.2 * (u > .6))
        dolly(ease(u), (-.75, 1.05, 1.0), (.25, 1.75, 1.35), (.10, 6, 1.12), (-.10, 6, 1.22), lerp(24, 27, u), (.05, -.04))
        return {}
    return anim


def s_rolls(S, T):
    """Through the curtain comes a tower of cloth rolls on two legs: Ziad; he stops, leans out from behind it, sees the two, and roll after roll tumbles off the top and unrolls towards us over the floor in rust, mustard and green."""
    P.air("shop54", 1.8)
    shop(4, 8.4, 2)
    z = ziad()
    RO = []
    for i in range(6):
        e = K.empty("rol", (0, 0, 0))
        cyl(FELT((0, 1, 6, 7, 3, 2)[i]), e, (0, 0, 0), .115, .95, (0, PI / 2, 0), n=40)
        cyl(IVOR(), e, (0, 0, 0), .035, 1.02, (0, PI / 2, 0), n=20)
        for q in (-1, 1):
            ring(FELT((4, 5, 1, 4, 1, 4)[i]), e, (q * .477, 0, 0), .075, .006, (0, PI / 2, 0))
        RO.append(e)
    SH = [K.mesh("rst", [(x, y, 0) for y in np.linspace(0, 1, 14) for x in (-.46, .46)], OK.grid(2, 14), FELT((0, 1, 6)[k]), None) for k in range(3)]
    p = Plat()
    keylight(1.4, (0, 1.4, 1.9))

    def anim(t, lt, u):
        g = seg(u, .0, .30)
        y0 = lerp(7.3, 6.1, g)
        lean = ease(seg(u, .32, .42))
        st = abs(math.sin(8 * t)) * (0 < g < 1)
        z.location = (.35 + .0 * lean, y0, .02 + .03 * st)
        zi(T, t, z, (.30, -.36, 1.02, -.3, .1), (-.30, -.36, 1.02, -.3, .1), 1, yaw=.25 * lean, pitch=.10, lean=.18 * lean, tilt=.20 * lean, brows=1.0 * lean, blink=lt - 2.6)
        for i, e in enumerate(RO):
            s = Vector((.35 + .02 * math.sin(6 * t + i), y0 - .42, 1.0 + .205 * i + .02 * st))
            j = 5 - i
            q = seg(u, .44 + .07 * j, .60 + .07 * j)
            if j < 3 and q > 0:
                f = min(1, q / .45)
                x1 = (-1.25, 1.45, .15)[j]
                if q < .45:
                    v = s.lerp(Vector((x1, 5.1, .12)), f)
                    v.z = s.z * (1 - f * f) + .12 * f * f
                    e.location = v
                    SH[j].location = (0, 0, -30)
                else:
                    r_ = (q - .45) / .55
                    y_ = lerp(5.1, 3.2 + .35 * j, ease(r_))
                    e.location = (x1, y_, .12 - .04 * r_)
                    SH[j].location = (x1, y_, .012 + .002 * j)
                    SH[j].scale = (1, max(.01, 5.1 - y_), 1)
                e.rotation_euler = (9 * q, 0, .15 * (j - 1) * 0)
            else:
                e.location, e.rotation_euler = s + Vector((-.18 * lean * i / 5, 0, 0)), (0, .06 * math.sin(3 * t + i) + .10 * lean, 0)
                if j < 3:
                    SH[j].location = (0, 0, -30)
        p.put(t, (-2.35, 5.5, 0), .9, 1.25, (.6, .5), 1.2, lt - 2.2, .8, yaw=.2, nod=-.15 * lean, tail=.5)
        dolly(ease(u), (.65, .95, 1.55), (-.15, .75, 1.05), (.25, 6, 1.28), (.05, 6, .98), lerp(26, 22, u), (-.04, .03))
        return {}
    return anim


def s_honk(S, T):
    """Close on the bench: Burghi presses the bill with one finger: it gives like a cushion and the cheeks blow up; he lifts the tail like a pan lid, lets go: it slaps him over the thimble, which turns round and round."""
    P.air("shop54", 1.8)
    shop(1, 8.2, 3)
    h = bench(0, 5.4, 1.7, .62, .74, 3)
    p = Plat()
    b, TH = burghi()
    cushion(None, (1.35, 5.62, h), .55, 7)
    for i in range(3):
        spool(None, (-1.35 + .22 * i, 5.75, h), .26, 3 * i)
    PF = Puff(14, (.62, .50, .30), .55, 54)
    keylight(1.4, (0, 1.6, 1.8))

    def anim(t, lt, u):
        pr = ease(seg(u, .10, .18)) * (1 - ease(seg(u, .32, .38)))
        li = ease(seg(u, .56, .66)) * (1 - seg(u, .74, .765))
        hit = max(0, u - .765)
        w = math.exp(-14 * hit) * (hit > 0)
        go = ease(seg(u, .40, .54))
        p.put(t, (.10, 5.30, h), -1.25, 1.35, (-.9, .1) if u < .4 else (.6, .0), .9 + .5 * pr, lt - 3.0, .3 + .5 * pr, tail=.02, nod=-.10 * pr, open=.9 * (.12 < u < .15), cheek=pr, yaw=.15)
        p.T.rotation_euler = (1.15 * li - .35 * w * math.cos(50 * hit), 0, 0)
        bx = lerp(-1.42, 1.55, go)
        by = 5.35 + .9 * math.sin(PI * go)
        bu(T, t, lt, b, bx, by, lerp(.95, -.95, go), z=.02, look=(.7, -.2) if go < .5 else (-.7, -.2), wide=1.0 + .5 * (w > .02), brow=.6 if li < .5 else -.2, tilt=.05 * math.sin(3 * t) + .16 * w * math.sin(30 * hit), nod=.10, arms=(1.2, 1.75) if go < .5 else (1.7 + .5 * li, 1.2), blink=.05 if .765 < u < .81 else lt - 2.1)
        TH.rotation_euler = (0, .10 * w, 22 * ease(seg(u, .765, 1)) * .8)
        PF.put(seg(u, .765, .95), (1.15, 5.1, 1.35), .55)
        dolly(ease(u), (-.35, 1.35, 1.35), (.35, 1.55, 1.55), (-.25, 6, 1.10), (.35, 6, 1.18), lerp(29, 27, u), (.04, -.04))
        return {}
    return anim


def s_row(S, T):
    """The animal sits in a hat box and rows over the shiny floor with his four paddle feet, the fur combed to a parting; Ziad kneels aside, the comb in his hand, and pushes off the boat; it turns round a tower of spools."""
    P.air("shop54", 1.7)
    shop(2, 8.6, 4)
    r = random.Random(3)
    for x, y in ((-3.0, 6.9), (3.1, 7.2)):
        for i in range(4):
            spool(None, (x, y, .62 * i), .62, r.randrange(8), (0, 0, i))
    for x, y, i in ((-.1, 6.5, 1), (1.05, 5.0, 6)):
        spool(None, (x, y, 0), .55, i)
    BX = K.empty("hbx", (0, 0, 0))
    V.lathe("hbx", [(0, .02), (.50, .02), (.52, .0), (.52, .34), (.545, .35), (.545, .39), (.50, .39), (.50, .05), (0, .05)], FELT(1), BX, n=80)
    stitches([[(.535 * math.cos(a), .535 * math.sin(a), .20) for a in np.linspace(0, 2 * PI, 60)]], THR(0), .07, .05, .014, .010, BX)
    p = Plat()
    WK = [ring(K.pbr("h_wk", (.62, .46, .20), .25, coat=1.), None, (0, 0, -30), .5, .010) for _ in range(5)]
    z = ziad()
    keylight(1.3, (0, 1.4, 1.7))

    def pos(k):
        a = lerp(-.15 * PI, 1.45 * PI, k)
        return Vector((-.10 + 1.55 * math.cos(a), 5.75 + .95 * math.sin(a), .0)), a

    def anim(t, lt, u):
        k = .5 * u + .5 * ease(u)
        c, a = pos(k)
        c2, _ = pos(min(1, k + .01))
        d = c2 - c
        h = math.atan2(d.x, -d.y) if d.length > 1e-5 else math.atan2(-1, 0)
        BX.location, BX.rotation_euler = c + Vector((0, 0, .02)), (.03 * math.sin(6 * t), .05 * math.sin(5 * t), h)
        p.put(t, c + Vector((0, 0, .17)), h, 1.25, (0, .1), 1.0, lt - 2.0, .6, swim=1.6, tail=.4, bob=.02 * math.sin(6 * t), nod=-.10, open=.3 * abs(math.sin(4 * t)))
        for x, y, e in p.F:
            e.location.z = .20
            e.location.x = x * .40
        for i, o in enumerate(WK):
            q = (.8 * t + i / 5) % 1
            c3, _ = pos(max(0, k - .16 * q))
            o.location = (c3.x, c3.y, .006 + .001 * i)
            o.scale = (.3 + .75 * q,) * 2 + (.25,)
        z.location = (2.05, 6.0, -.32)
        zi(T, t, z, (.30, -.22, .90, .6, .3), (-.42, -.34, 1.10 + .10 * math.sin(4 * t) * (u > .1), -.6, .2), 1, yaw=-.55 - .2 * math.cos(a), pitch=.12, lean=.12, brows=.7, blink=lt - 2.7)
        dolly(ease(u), (.15, .85, 1.95), (-.35, 1.05, 1.45), (.10, 6, .85), (.05, 6, .92), lerp(23, 25, u), (-.03, .05))
        return {}
    return anim


def s_machine(S, T):
    """What Burghi imagines: a giant sewing machine in the evening light; from the left four pieces hop in one after the other, a bill, a tail, a coat and a foot; it thunders; on the right our animal comes out, flat as paper, and pops round."""
    P.air("eve54", 1.7)
    patch(-.05, 5, amp=.45, flat=9)
    stars(40, 5, (24, 30))
    m = Mach()
    hb(O.WOOD(1), None, (0, 6.1, .30), (2.9, .62, .30), bevel=.04)
    for i in range(9):
        button(None, (-2.6 + .65 * i, 5.46, .30), .10, i)
    PC = [K.empty("pce", (0, 0, 0)) for _ in range(4)]
    ball(K.pbr("h_dkl", (.78, .42, .035), .35, coat=.6), PC[0], (0, 0, 0), (.26, .10, .055))
    ball(K.pbr("h_dkl", (.78, .42, .035), .35, coat=.6), PC[0], (0, .02, -.07), (.20, .09, .035))
    ball(K.pbr("h_bvt", (.080, .058, .036), .6, coat=.4), PC[1], (0, 0, 0), (.17, .04, .27))
    stitches([[(-.12 + .06 * i, -.045, -.22 + .04 * k) for k in range(12)] for i in range(5)], K.pbr("h_bvl", (.16, .115, .070), .6), .035, .025, .02, .010, PC[1])
    hb(FUR(), PC[2], (0, 0, 0), (.20, .05, .24), bevel=.04)
    for q in (-1, 1):
        hb(FUR(), PC[2], (q * .24, 0, .10), (.06, .045, .15), (0, q * -.35, 0), bevel=.03)
        button(PC[2], (0, -.065, q * .10), .035, 1)
    K.mesh("fot", [(0, 0, -.18), (-.20, 0, .12), (-.10, 0, .20), (0, 0, .15), (.10, 0, .20), (.20, 0, .12)], [(0, 1, 2, 3, 4, 5)], K.pbr("h_foot", (.42, .23, .070), .6), PC[3], smooth=False).modifiers.new("s", "SOLIDIFY").thickness = .05
    p = Plat()
    b, _ = burghi()
    ST = [K.tube("ftr", [(0, 0, 0), (0, 0, .1), (0, 0, .2)], .012, THR(i), None) for i in range(8)]
    keylight(1.4, (0, 1.5, 1.9))

    def anim(t, lt, u):
        run = 1 if .16 < u < .84 else 0
        sh = .02 * math.sin(41 * t) * run
        m.put(t, (.10, 6.15, .60 + abs(sh)), .0, 1.9, run)
        m.E.rotation_euler = (0, .5 * sh, .15)
        for i, e in enumerate(PC):
            q = seg(u, .06 + .10 * i, .30 + .10 * i)
            x = lerp(-3.3, -.52, q)
            e.location = (x, 5.95, .95 + .55 * abs(math.sin(PI * 2.5 * q))) if 0 < q < 1 else (0, 0, -30)
            e.rotation_euler = (0, .35 * math.sin(9 * q), 0)
        k = seg(u, .62, .80)
        pop = seg(u, .82, .87)
        s = 1.35 * (1 + .30 * math.sin(PI * pop))
        p.put(t, (lerp(.35, 1.85, ease(k)), 5.80, .62) if k > 0 else (0, 0, -30), .35, s, (-.5, .1), .5 + .8 * pop, lt - 9, .6, tail=.2 + .6 * (pop == 1), nod=-.1, open=.6 * pop)
        p.E.scale = (s, s, s * (.10 + .90 * ease(pop)))
        for i, o in enumerate(ST):
            v = Vector((-.45, 5.7, 1.0))
            a = 6.28 * i / 8 + 7 * t
            q = (2 * t + i / 8) % 1
            c = v + Vector((math.cos(a) * .9 * q, -.2 * q, .3 + .8 * q)) if run else Vector((0, 0, -30))
            A.pts(o, [c, c + Vector((.10, 0, .06 * math.sin(20 * t))), c + Vector((.20, 0, 0))])
        bu(T, t, lt, b, -2.05 + .0 * u, 4.95, .55, z=.02, look=(.8, .2), wide=1.3, brow=.7 - 1.1 * run * 0, tilt=.06 * math.sin(6 * t), arms=(1.4, 2.3 + .4 * math.sin(7 * t)), blink=lt - 3.3)
        dolly(ease(u), (-.95, .85, 1.55), (.65, .95, 1.75), (-.45, 6, 1.32), (.30, 6, 1.30), 22, (.05, -.04))
        return {}
    return anim


def s_street(S, T):
    """The world outside: patchwork hills, needles like masts with flags, a button for a sun; their shop is one giant spool of thread with a door, scissors over the door open and shut; the two stand before it, thimble and cap, and bow; the animal looks out of the window."""
    P.air("day54", 1.9)
    h = patch(-.05, 2, amp=.55, flat=9)
    button(None, (-5.6, 26, 7.4), 1.5, 1)
    E = K.empty("hse", (.65, 7.6, 0))
    V.lathe("hse", [(0, 0), (1.75, 0), (1.80, .06), (1.80, .30), (1.65, .42), (0, .42)], O.WOOD(0), E, n=90)
    V.lathe("hst", [(1.36 + .05 * math.cos(22 * PI * q), .40 + 2.6 * q) for q in np.linspace(0, 1, 140)], THR(0), E, n=90)
    V.lathe("hse", [(0, 3.0), (1.65, 3.0), (1.80, 3.12), (1.80, 3.36), (1.75, 3.42), (0, 3.42)], O.WOOD(0), E, n=90)
    hb(O.WOOD(1), E, (0, -1.36, 1.12), (.46, .10, .74), bevel=.03)
    hb(FELT(6), E, (0, -1.46, 1.08), (.38, .02, .68), bevel=.01)
    ball(BRAS(), E, (.28, -1.50, 1.05), .04)
    for q in (-1, 1):
        ring(O.WOOD(1), E, (q * .88, -1.12, 1.62), .30, .05, (PI / 2, 0, q * .67))
        cyl(glow("h_win", (.98, .82, .42), .85), E, (q * .88, -1.10, 1.62), .29, .05, (PI / 2, 0, q * .67), n=50)
    hb(O.WOOD(2), E, (0, -1.80, .10), (.62, .40, .10), bevel=.02)
    SC = Sciss(E, 1)
    for x, y, L_, i in ((-3.4, 9.5, 3.6, 0), (4.6, 11, 4.4, 1), (-1.9, 13, 4.2, 6)):
        needle(None, (x, y, h(x, y) - .3), L_, (0, .06 * (-1) ** i, 0))
    FG = [K.mesh("flg", [(a, 0, b) for b in np.linspace(0, .5, 5) for a in np.linspace(0, 1, 12)], OK.grid(12, 5), FELT(c), None) for c in (1, 6, 0)]
    for o in FG:
        o.modifiers.new("s", "SOLIDIFY").thickness = .02
    TR = [cloud(None, s, k, K.pbr("h_cld", (.70, .60, .40), .95, bump=1.6, bscale=20)) for s, k in ((1.3, 1), (1.0, 2))]
    z, (b, _) = ziad(), burghi()
    p = Plat()
    cushion(None, (-2.2, 7.2, -.02), 1.7, 8)
    keylight(1.4, (0, 1.5, 1.9))

    def anim(t, lt, u):
        SC.put((0, -1.72, 2.52), (0, PI, 0), 1.15, .35 + .35 * math.sin(4 * t))
        for o, (x, y, z0) in zip(FG, ((-3.60, 9.5, 2.55), (4.35, 11, 3.3), (-1.65, 13, 3.0))):
            g = np.array([(a, .12 * a * math.sin(5 * a - 6 * t), b * (1 - .55 * a) + .1 * a) for b in np.linspace(0, .5, 5) for a in np.linspace(0, 1, 12)])
            A.put(o, g)
            o.location = (x + .08, y - .04, z0)
        bw = ease(seg(u, .42, .56)) * (1 - ease(seg(u, .78, .90)))
        z.location = (-.55, 5.3, .0)
        zi(T, t, z, (.30, -.19, .98, 1.05, .35), (-.12, -.28, 1.12, -.6, .5), 1, yaw=.10, pitch=.05 + .25 * bw, lean=.42 * bw, brows=.6, blink=lt - 2.0)
        bu(T, t, lt, b, 1.75, 5.25, -.12, z=.0, look=(0, -.3 * bw), wide=1.0, brow=.6, nod=.10 + .25 * bw, tilt=.05 * math.sin(3 * t), arms=(1.3 + .9 * bw, 1.3), blink=lt - 2.6)
        b.rotation_euler.x = .28 * bw
        up = ease(seg(u, .20, .32))
        p.put(t, (-.28, 6.12, lerp(.85, 1.42, up)), .25, .95, (-.2, -.2), 1.0, lt - 3.2, .5, nod=.45, pitch=-.9, open=.4 * (u > .6))
        TR[0].location, TR[1].location = (-3.0 + .10 * t, 20, 5.4), (4.2 + .07 * t, 23, 6.6)
        dolly(ease(u), (-1.3, .75, .75), (.65, 1.15, 1.75), (.10, 6, 1.85), (.40, 6, 1.45), lerp(20, 22, u), (.04, -.04))
        return {}
    return anim


def s_big(S, T):
    """Burghi drags scissors twice his size off the wall: they swing him round, he rides on the handles, snip, snip, each snip cuts something: a ribbon, a candle, the leaf of a plant; he stands panting before the animal, who has pulled in his head."""
    P.air("shop54", 1.8)
    shop(3, 8.6, 6)
    SC = Sciss(None, 0)
    b, TH = burghi()
    p = Plat()
    h = bench(1.75, 5.9, .75, .5, .62, 1)
    RB = [ribbon("rbn", [(0, 0, 0), (0, .02, -.2), (0, 0, -.4), (0, -.02, -.6), (0, 0, -.8)], .09, THR(c), None, (0, 1, 0), False) for c in (1, 0)]
    RP = [np.array([v.co[:] for v in o.data.vertices]) for o in RB]
    K.tube("rod", [(-3, 6.2, 2.62), (0, 6.2, 2.60), (3, 6.2, 2.62)], .03, O.WOOD(2), None)
    keylight(1.4, (0, 1.5, 1.9))

    def anim(t, lt, u):
        a = lerp(-2.2, .95, ease(seg(u, .0, .62)))
        w = math.sin(9 * t) * (.05 < u < .62)
        op = .25 + .65 * abs(math.sin(5.5 * t)) * (u < .70)
        c = Vector((-.95, 5.35, 1.28))
        d = Vector((math.sin(a), 0, .35 + .65 * abs(math.cos(a)) * .9)).normalized()
        SC.put(c + d * .55, (0, math.atan2(d.x, d.z), 0), 1.75, op)
        bu(T, t, lt, b, -1.15 + .10 * w, 5.65, .25 + .45 * math.sin(a), z=.02 + .06 * abs(w), look=(.9 * math.sin(a), .3), wide=1.4, brow=-.6, tilt=.18 * math.sin(a) + .05 * w, nod=.02, arms=(1.75, 1.95), blink=lt - 2.4)
        TH.rotation_euler = (0, .12 * w, 0)
        for j, (o, g, x) in enumerate(zip(RB, RP, (-1.75, .25))):
            q = max(0, u - (.16, .42)[j]) * 9
            v = g.copy()
            v[:, 0] += .05 * np.sin(4 * t + 4 * v[:, 2])
            lo = v[:, 2] < -.35
            v[lo, 2] -= min(1.95, q * q)
            v[lo, 1] += .15 * min(1, q)
            A.put(o, v)
            o.location = (x, 6.2, 2.60)
        sc = ease(seg(u, .55, .66))
        p.put(t, (1.75, 5.85, h), -.55, 1.25, (-.9, .3), 1.0 + .5 * sc, lt - 3.0, .9, yaw=-.1, nod=.10, bob=-.07 * sc, tail=.1 + .4 * sc)
        dolly(ease(u), (-.35, .95, 1.35), (.45, 1.05, 1.05), (-.35, 6, 1.38), (.25, 6, 1.28), lerp(22, 24, u), (.05, -.05))
        return {}
    return anim


def s_bow(S, T):
    """Ziad stands with spread arms before the customer, takes the tape measure from his neck and with three quick turns ties the giant scissors shut: a neat mustard bow; the scissors tremble and give up."""
    P.air("shop54", 1.8)
    shop(5, 8.4, 7)
    SC = Sciss(None, 0)
    z, (b, _) = ziad(), burghi()
    p = Plat()
    TP = [K.tube("bnd", [(math.cos(a), math.sin(a), 0) for a in np.linspace(0, 2 * PI, 20)], .16, THR(1), None) for _ in range(3)]
    BW = K.empty("bow", (0, 0, 0))
    for q in (-1, 1):
        K.tube("bow", [(0, 0, 0), (q * .14, -.01, .11), (q * .25, 0, .04), (q * .15, .01, -.06), (0, 0, 0)], .030, THR(1), BW)
        K.tube("bow", [(0, 0, 0), (q * .06, -.02, -.12), (q * .11, 0, -.26)], .026, THR(1), BW, [1, 1, .7])
    ball(THR(1), BW, (0, -.02, 0), .05)
    keylight(1.4, (0, 1.5, 1.9))

    def anim(t, lt, u):
        k = ease(seg(u, .30, .52))
        tr = math.sin(38 * t) * (.52 < u < .74)
        SC.put((-.62 + .012 * tr, 5.25, 1.30), (0, .35 - .30 * k, 0), 1.55, .75 * (1 - k) + .03 + .05 * max(0, tr))
        for i, o in enumerate(TP):
            q = seg(u, .36 + .05 * i, .44 + .05 * i)
            s = lerp(.9, .16, ease(q))
            o.location = (-.62, 5.25, 1.66 + .10 * i + .3 * (1 - q)) if q > 0 else (0, 0, -30)
            o.scale, o.rotation_euler = (s, s * .7, s), (.1 * i, .1, 8 * q)
        pb = seg(u, .53, .58)
        s = 1.0 * ease(pb) * (1 + .3 * math.sin(PI * pb))
        BW.location, BW.scale = (-.62 + .012 * tr, 5.05, 1.80) if pb > 0 else (0, 0, -30), (s + 1e-4,) * 3
        z.location = (.45, 5.55, .0)
        sw = math.sin(16 * t) * (.32 < u < .54)
        if u < .30:
            L_, R_ = (.62, -.22, 1.28, .0, .3), (-.62, -.22, 1.28, 0, .3)
        elif u < .56:
            L_, R_ = (-.20 + .20 * sw, -.42, 1.40, -.6, .2), (-.52 - .20 * sw, -.40, 1.40, -.6, .2)
        else:
            L_, R_ = (.30, -.19, .98, 1.05, .35), (-.18, -.30, 1.52, -1.2, .1)
        zi(T, t, z, L_, R_, 1, yaw=-.30, pitch=.04, brows=-.2 if u < .5 else .8, blink=lt - 2.7)
        bu(T, t, lt, b, -1.85, 5.45, .50, z=.02, look=(.8, .1), wide=1.3, brow=.9 * (u > .3) - .3, tilt=.05 * math.sin(3 * t) + .02 * tr, nod=.02, arms=(1.4, 1.9), blink=lt - 2.2)
        p.put(t, (1.65, 5.75, 0), -.45, 1.35, (-.6, .5), 1.1, lt - 1.8, .7, yaw=-.2, nod=-.25, tail=.3 + .4 * (u > .6))
        dolly(ease(u), (.75, .95, 1.45), (-.45, 1.25, 1.45), (.10, 6, 1.22), (-.15, 6, 1.32), lerp(23, 25, u), (-.04, .04))
        return {}
    return anim


def s_hug(S, T):
    """Burghi presses the animal to his chest, only the bill and the flat eyes look over his arm; behind them a tape measure, on it the marks of two hundred years, runs out of its case, across the floor, through the round window and away into a brown evening with masts."""
    P.air("eve54", 1.6)
    shop(4, 8.2, 8)
    b, _ = burghi()
    p = Plat()
    n = 70
    TP = ribbon("tpe", [(0, 0, .01 * i) for i in range(n)], .20, None, None, (0, 1, 0), False)
    CA = K.empty("cas", (1.55, 5.7, .32))
    cyl(FELT(0), CA, (0, 0, 0), .32, .22, (PI / 2, 0, 0), n=70)
    ring(BRAS(), CA, (0, -.115, 0), .26, .020, (PI / 2, 0, 0))
    button(CA, (0, -.13, 0), .10, 1)
    TK = [hb(INK(), None, (0, 0, -30), (.012, .006, .06), bevel=0) for _ in range(26)]
    keylight(1.3, (0, 1.5, 1.8))

    def path(q):
        return (lerp(1.55, .35, q ** .6) + .35 * math.sin(4.4 * q), lerp(5.75, 8.05, q), .10 + .5 * math.sin(PI * min(1, q * 1.2)) * .5 + 2.25 * q ** 2.2)

    def anim(t, lt, u):
        g = ease(seg(u, .30, .86))
        P_ = [Vector(path(g * i / (n - 1))) for i in range(n)]
        A.put(TP, np.array([w for q_ in P_ for w in (tuple(q_ - Vector((0, .02, .09))), tuple(q_ + Vector((0, .02, .09))))]))
        for i, o in enumerate(TK):
            s = ((i + (3 * t) % 1) / 26) * g
            o.location = Vector(path(s)) + Vector((0, -.035, -.03)) if g > .05 else (0, 0, -30)
        CA.rotation_euler = (0, 14 * g, 0)
        sw = math.sin(2.6 * t)
        lk = seg(u, .28, .34)
        bu(T, t, lt, b, -.75, 5.35, .12 + .10 * sw, z=.02, look=(.1, -.2) if lk < .5 else (.8, .1), wide=1.2, brow=1.0, tilt=.10 * sw, nod=.12 * (1 - lk), arms=(1.75, 1.75), blink=lt - 2.5)
        p.put(t, (-.75 + .03 * sw, 4.92, .70), .10 + .10 * sw, 1.05, (.0, .0) if u < .6 else (.8, .1), .55, lt - 1.9, -.1, pitch=-1.25, nod=1.20, tail=.15, swim=.3)
        dolly(ease(u), (-1.15, 1.35, 1.35), (.15, 1.05, 1.55), (-.55, 6, 1.18), (.15, 6, 1.42), lerp(28, 23, u), (.04, -.03))
        return {}
    return anim
