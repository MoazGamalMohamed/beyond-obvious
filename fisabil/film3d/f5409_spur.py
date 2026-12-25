"""FILM 54, scene 9: a needle in the foot

Lines: 0 Z do not touch his hind foot, there is a spur! | 1 B a small spur, like my needle! | 2 Z a needle with poison! and its pain stays for long days! | 3 B and who is this at the door? a viper who weeps! | 4 Z and what does she want? she will say: this poison is mine! | 5 B my lady viper, where is your foot, first? | 6 Z she has no foot! and this is a weapon of the males alone! | 7 B and against whom do they use it? | 8 Z they fight for the females, in the season of marriage!"""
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
    from tailor import FC, FELT, FUR, PAPER, THR, Beaver, Duck, Hen, Mach, Moth, Otter, Plat, Sciss, Viper, baby, bench, burghi, button, cushion, egg, flow, moon, needle, patch, pin, ribbon, shop, shrimp, spool, stitches, thimble, threadriver, ziad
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
SOURCES = [(0, 0, "The Nature Conservancy"), (2, 2, "The Nature Conservancy"), (6, 6, "The Nature Conservancy"), (8, 8, "EarthSky")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_stop)), dict(t0=w(1) - .3, f=live(s_compare)), dict(t0=w(2) - .3, f=live(s_swell)), dict(t0=w(3) - .3, f=live(s_weeper)),
            dict(t0=w(4) - .3, f=live(s_lawyer)), dict(t0=w(5) - .3, f=live(s_shoes)), dict(t0=w(6) - .3, f=live(s_spurs)), dict(t0=w(7) - .3, f=live(s_target)),
            dict(t0=w(8) - .3, f=live(s_duel))]


def _spur(par=None, s=1.):
    """The spur of the hind foot: a curved horn, .30 long at s = 1, root at the origin, points to -y."""
    E = K.empty("spu", (0, 0, 0), par)
    E.scale = (s,) * 3
    K.tube("spu", [(0, .02, 0), (0, -.08, .015), (0, -.18, .035), (0, -.27, .085), (0, -.31, .13)], .042, K.pbr("h_spr", (.80, .62, .32), .25, coat=.9), E, [1.25, 1.1, .85, .45, .06])
    ring(FUR(), E, (0, .0, 0), .055, .024, (PI / 2, 0, 0))
    return E


def _foot(par=None, s=1.):
    """The hind foot as large as a table: webbed, claws, the heel with the spur; toes to -y."""
    E = K.empty("fot", (0, 0, 0), par)
    E.scale = (s,) * 3
    ft = K.pbr("h_foot", (.42, .23, .070), .6, bump=.4, bscale=20)
    bl = K.pbr("h_bill", (.075, .085, .055), .45, coat=.5, bump=.3, bscale=30)
    v = [(0, .30, .13)]
    n = 41
    for i in range(n):
        a = -1.15 + 2.3 * i / (n - 1)
        r = .92 + .13 * math.cos(4 * PI * i / (n - 1))
        v.append((r * math.sin(a) * .85, .30 - r * math.cos(a), .03 + .02 * math.cos(4 * PI * i / (n - 1))))
    o = K.mesh("web", v, [(0, i, i + 1) for i in range(1, n)], ft, E, smooth=False)
    o.modifiers.new("s", "SOLIDIFY").thickness = .05
    for i in range(5):
        a = -1.15 + 2.3 * i / 4
        d = Vector((math.sin(a) * .85, -math.cos(a), 0))
        K.tube("toe", [Vector((0, .28, .12)), Vector((0, .30, .10)) + d * .5, Vector((0, .30, .06)) + d * 1.02], .070, ft, E, [1.3, 1, .9])
        ball(bl, E, Vector((0, .30, .06)) + d * 1.10, (.055, .11, .045), (0, 0, math.atan2(d.x, -d.y)))
    ball(FUR(), E, (0, .52, .30), (.26, .34, .26))
    ball(FUR(), E, (0, .80, .55), (.30, .36, .34))
    return E


def s_stop(S, T):
    """Burghi, on his belly under the table, stretches out one finger to the hind foot; the music of a thriller in the light; Ziad flies through the picture like a goalkeeper and catches the finger a hair before the spur; both slide on, plates of buttons fall."""
    P.air("nite54", 2.0)
    shop(0, 8.6, 91)
    hb(O.WOOD(1), None, (.75, 5.8, .22), (1.05, .62, .22), bevel=.04)
    F_ = _foot(None, .80)
    F_.location, F_.rotation_euler = (.75, 5.75, .45), (0, 0, -.55)
    sp = _spur(F_, 1.45)
    sp.location, sp.rotation_euler = (-.24, .50, .26), (0, -.2, -.95)
    b, TH = burghi()
    z = ziad()
    LI = K.light("SPOT", (.1, 4.6, 4.4), 620, (1, .80, .50), .35)
    LI.rotation_euler = (.28, .05, 0)
    BN = [(button(None, (0, 0, -30), .09, i), i) for i in range(9)]
    PF = Puff(16, (.44, .36, .22), .5, 91)
    keylight(1.1, (0, 1.4, 1.6))

    def anim(t, lt, u):
        rc = ease(seg(u, .04, .46))
        fl = ease(seg(u, .40, .54))
        sl = ease(seg(u, .54, .74))
        tr = .010 * math.sin(33 * t)
        x = lerp(-1.95, -1.05, rc) - 1.0 * sl
        bu(T, t, lt, b, x, 5.05, .85, z=.02, look=(.8, -.1) if u < .5 else (-.5, .4), wide=1.0 + .6 * (u > .48), brow=-.4 + 1.4 * (u > .48), tilt=.05 * math.sin(2 * t), nod=.06, arms=(1.4, 1.75 + .1 * rc) if u < .5 else (2.4, 1.9), blink=lt - 9)
        hx = Vector((lerp(2.9, -.20, fl) - 1.0 * sl, lerp(4.4, 4.85, fl), .10 + .85 * math.sin(PI * min(1, .5 * fl + .06)) * (1 - .75 * sl)))
        z.location = hx + Vector((1.15, .05, -.05)) if fl > 0 else (0, 0, -30)
        z.rotation_euler = (0, -PI / 2 * .92, 0)
        zi(T, t, z, (.12, -.24, 2.05, -1.9, .1), (-.10, -.24, 2.05, -1.9, .1), 1, yaw=-.4, pitch=-.35, brows=-.4 if u < .7 else .9, blink=lt - 3.0)
        for o, i in BN:
            q = max(0, (u - .56 - .02 * i) * 5)
            o.location = (-2.3 + .35 * i, 4.6 + .1 * (i % 3), max(.10, 2.6 - 4 * q * q)) if q > 0 else (0, 0, -30)
            o.rotation_euler = (PI / 2 - .8 * min(q, 1), 3 * min(q, 1.2), 0)
        PF.put(seg(u, .55, .85), (-.4, 4.7, .15), .6)
        dolly(ease(u), (.35, 1.65, .75), (-.35, .95, .95), (-.05, 6, .85), (-.25, 6, .82), lerp(27, 24, u), (-.06, .06))
        return {}
    return anim


def s_compare(S, T):
    """Burghi holds his longest needle next to the spur: the same length; the same point; he lays them on scales: equal; he bows to the spur like a fencer, thrusts at a pin cushion: it squeaks and rolls away with the needle in its back."""
    P.air("shop54", 1.8)
    shop(1, 8.4, 92)
    h = bench(.35, 5.5, 1.35, .55, .70, 3)
    p = Plat()
    b, TH = burghi()
    ND = needle(None, (0, 0, 0), .95)
    SP = _spur(None, 1.0)
    CS = cushion(None, (0, 0, 0), 1.15, 6, 9)
    ce = Eyes(CS, (0, -.27, .22), .42, .08)
    for q in (-1, 1):
        ball(INK(), CS, (q * .12, -.10, .01), (.05, .08, .03))
    N2 = needle(CS, (0, .05, .30), .62, (-.7, 0, .2))
    keylight(1.4, (0, 1.6, 1.8))

    def anim(t, lt, u):
        w = .02 * math.sin(3 * t)
        cm = ease(seg(u, .04, .16))
        bw = ease(seg(u, .34, .42)) * (1 - ease(seg(u, .46, .52)))
        th = ease(seg(u, .54, .60)) * (1 - ease(seg(u, .66, .74)))
        bx = -1.15 + .55 * th
        bu(T, t, lt, b, bx, 5.35, .55, z=.02, look=(.8, -.1), wide=1.0, brow=-.3 + .6 * (u > .7), nod=.05 + .20 * bw, tilt=.05 * math.sin(3 * t) - .12 * th, arms=(2.3 if u > .5 and u < .72 else 1.4, 1.85), blink=lt - 2.2)
        b.rotation_euler.x = .22 * bw
        p.put(t, (.92, 5.45, h), 2.45, 1.35, (0, .2), .8, lt - 2.4, .3, tail=.2)
        SP.location, SP.rotation_euler = (.50, 5.02, h + .20), (0, 0, -.95)
        s0 = Vector((-.05 + .55 * th, 5.02, h + .34 + w))
        ND.location = s0 + Vector((.42, -.02, 0)) if u > .5 else Vector((.18, 4.96, h + .22 + w)).lerp(Vector((.26, 4.97, h + .30 + w)), 1 - cm)
        ND.rotation_euler = (0, -PI / 2, 0)
        hit = seg(u, .585, .60)
        rn = max(0, u - .60) * 5
        cx = 1.05 + .0 + min(1.6, 1.3 * rn)
        CS.location = (.95 if hit < .5 else cx, 4.45, .0 + .10 * abs(math.sin(9 * t)) * (hit > .5))
        CS.rotation_euler = (0, .16 * math.sin(18 * t) * (hit > .5), .25 if hit < .5 else 1.1)
        ce.put((-.6, .3) if hit < .5 else (.4, 0), .8 + .5 * (u > .5), lt - 1.9, .8)
        N2.location.z = .30 if hit > .5 else -30
        if hit > .5:
            ND.location = (0, 0, -30)
        dolly(ease(u), (-.55, 1.35, 1.25), (.35, .95, 1.15), (-.15, 6, 1.12), (.35, 6, .95), lerp(27, 23, u), (.05, -.05))
        return {}
    return anim


def s_swell(S, T):
    """How it hurts, told by a glove: a felt glove touches the spur; it swells to a balloon, turns from cream to rust, lifts off, hangs under the ceiling; the leaves of a calendar fly off under it, one after the other, day after day; Ziad sits beside it and knits."""
    P.air("shop54", 1.7)
    shop(2, 8.6, 93)
    GV = K.empty("glv", (0, 0, 0))
    m1, m2 = FELT(4), FELT(0)
    PA = [ball(m1, GV, (0, 0, 0), (.20, .11, .22))]
    for i in range(4):
        PA.append(K.tube("glv", [(-.13 + .087 * i, 0, .16), (-.145 + .097 * i, -.01, .30 + .03 * (i in (1, 2))), (-.15 + .10 * i, -.01, .42 + .05 * (i in (1, 2)))], .050, m1, GV))
    PA.append(K.tube("glv", [(.16, 0, -.02), (.27, 0, .06), (.34, 0, .16)], .052, m1, GV))
    PA.append(ring(FELT(1), GV, (0, 0, -.22), .14, .045))
    ge = Eyes(GV, (0, -.10, .02), .62, .10)
    SG = K.tube("stg", [(0, 0, .1 * i) for i in range(8)], .010, THR(4), None)
    SPL = spool(None, (-.55, 5.35, 0), .75, 6)
    h = bench(-.95, 5.75, .95, .5, .66, 1)
    sp = _spur(None, 1.25)
    sp.location, sp.rotation_euler = (-1.25, 5.30, h + .06), (.35, 0, .75)
    CA = K.empty("cal", (1.95, 7.5, 2.55))
    hb(PAPER(), CA, (0, 0, 0), (.42, .04, .50), bevel=.01)
    hb(FELT(0), CA, (0, -.01, .42), (.43, .05, .12), bevel=.02)
    LV = []
    for i in range(16):
        e = K.empty("lev", (0, 0, -30))
        hb(PAPER(), e, (0, 0, 0), (.38, .006, .36), bevel=0)
        for a in range(4):
            for c in range(3):
                hb(INK(), e, (-.24 + .16 * a, -.009, .18 - .17 * c), (.035, .002, .012), bevel=0)
        LV.append((e, i))
    z = ziad()
    CB.chair((1.45, 5.85, 0), -.35, 1.)
    NE = [needle(None, (0, 0, 0), .42) for _ in range(2)]
    n, k = 12, 30
    KN = K.mesh("knt", np.zeros((n * k, 3)), OK.grid(n, k), THR(1), None)
    KN.modifiers.new("s", "SOLIDIFY").thickness = .02
    X_, S_ = np.meshgrid(np.linspace(-.15, .15, n), np.linspace(0, 1, k))
    keylight(1.4, (0, 1.6, 1.9))

    def anim(t, lt, u):
        tc = seg(u, .10, .16)
        sw = ease(seg(u, .17, .36))
        up = ease(seg(u, .34, .56))
        s = 1 + 1.35 * sw
        c = Vector((-1.62, 4.95, 1.22)).lerp(Vector((-1.42, 5.00, h + .52)), tc)
        c = c.lerp(Vector((-.55 + .15 * math.sin(1.1 * t), 5.25, 2.62 + .08 * math.sin(2 * t))), up)
        GV.location, GV.rotation_euler = c, (0, .12 * math.sin(1.6 * t) + .04 * math.sin(40 * t) * (0 < sw < 1), 0)
        GV.scale = (s, s * (1 + .5 * sw), s)
        for o in PA[:-1]:
            m_ = m2 if sw > .4 else m1
            if o.data.materials[0] is not m_:
                o.data.materials[0] = m_
        ge.put((.3, -.6) if sw < .1 else (0, -.3), .8 + .6 * sw, lt - 3.6, .9)
        b0 = Vector((-.55, 5.35, .75))
        A.pts(SG, [b0.lerp(c + Vector((0, 0, -.22 * s)), i / 7) + Vector((.10 * math.sin(PI * i / 7) * math.sin(2 * t), 0, 0)) for i in range(8)] if up > .1 else [Vector((0, 0, -30 - .01 * i)) for i in range(8)])
        for e, i in LV:
            q = seg(u, .36 + .036 * i, .56 + .036 * i)
            if 0 < q < 1:
                e.location = Vector((1.95, 7.40, 2.45)) + Vector((-3.4 * q * (.6 + .08 * (i % 5)), -2.6 * q, .5 * math.sin(PI * q) - 2.2 * q * q))
                e.rotation_euler = (2.2 * q, .8 * math.sin(6 * q + i), 1.2 * q)
            else:
                e.location = (0, 0, -30)
        k_ = math.sin(9 * t)
        z.location = (1.45, 5.72, -.38)
        z.rotation_euler = (0, 0, -.25)
        zi(T, t, z, (.14 + .02 * k_, -.42, 1.12 + .02 * k_, -.8, .3), (-.14 + .02 * k_, -.42, 1.12 - .02 * k_, -.8, .3), 1, yaw=-.3 + .2 * (u > .5), pitch=.16 - .34 * (.62 < u < .78), brows=.5, blink=lt - 2.9)
        hc = z.matrix_basis @ Vector((0, -.50, 1.10))
        for q, e in zip((-1, 1), NE):
            e.location, e.rotation_euler = hc + Vector((q * .14, 0, .12 + .02 * q * k_)), (0, PI + q * 1.0, 0)
        L_ = .15 + 1.15 * u
        A.put(KN, np.stack([hc.x + X_, hc.y - .02 - .10 * np.minimum(S_ * L_, .3) - .06 * np.sin(9 * S_), np.maximum(.03 + .05 * (S_ * L_ > hc.z - .1) * np.abs(np.sin(20 * S_)), hc.z - .02 - S_ * L_)], -1).reshape(-1, 3))
        dolly(ease(u), (-.95, 1.25, 1.35), (.35, .95, 1.85), (-.75, 6, 1.22), (.25, 6, 1.62), lerp(26, 22, ease(seg(u, .15, .6))), (.05, -.04))
        return {}
    return anim


def s_weeper(S, T):
    """The eaten door frame; over the threshold slowly rises a small felt hat with a feather; under it two big wet eyes; the viper weeps in bows like a fountain; Burghi puts one bucket after the other under it, puts on a raincoat hat, looks at us."""
    P.air("shop54", 1.7)
    shop(1, 8.8, 94)
    r = random.Random(2)
    for q in (-1, 1):
        for i in range(10):
            hb(O.WOOD(1), None, (.55 + q * (1.05 + r.uniform(-.05, .05)), 7.9, .16 + .32 * i), (.12 + r.uniform(-.04, .02), .30, .165), bevel=.03)
    hb(O.WOOD(1), None, (.55, 7.9, 3.32), (1.25, .32, .13), bevel=.02)
    hb(glow("h_dor", (1, .66, .28), .8), None, (.55, 8.22, 1.6), (1.0, .02, 1.6), bevel=0)
    hb(O.WOOD(2), None, (.55, 6.55, .10), (1.15, .75, .10), bevel=.03)
    vi = Viper()
    b, TH = burghi()
    BK = []
    for i in range(3):
        e = K.empty("bkt", (0, 0, 0))
        V.lathe("bkt", [(0, .02), (.17, .02), (.23, .30), (.25, .30), (.25, .33), (.21, .33), (.16, .05), (0, .05)], (STEEL(), BRAS(), K.pbr("h_mnt", (.16, .40, .24), .25, coat=1.))[i], e, n=50)
        cyl(DROP(), e, (0, 0, .24), .20, .01, n=40)
        BK.append(e)
    dr = K.pbr("h_ter", (.62, .78, .60), .05, coat=1., alpha=.6)
    TR = [(ball(dr, None, (0, 0, -30), .02), i) for i in range(48)]
    PD = V.lathe("pud", [(0, .012), (.8, .010), (1, 0)], DROP(), None, n=60)
    keylight(1.4, (0, 1.6, 1.8))

    def anim(t, lt, u):
        up = ease(seg(u, .04, .28))
        cr = seg(u, .30, .38)
        sb = .05 * abs(math.sin(7 * t)) * cr
        vi.put(t, (.55, 6.45, .20 - 1.15 * (1 - up)), 0, 1.65, .85 + sb, (0, -.2) if u < .3 else (-.3, .1), 1.0 - .25 * cr, lt - 2.4, .9, tongue=0, tears=0, yaw=.12 * math.sin(2 * t), nod=.10 * cr)
        hd = vi.E.matrix_basis @ Vector(vi.H.location)
        for o, i in TR:
            q = (1.25 * t + (i // 2) / 24) % 1
            sd = 1 if i % 2 else -1
            s = hd + Vector((sd * .10, -.22, .12))
            g = Vector((.55 + sd * (.95 if (i // 2) % 3 else .55), 5.15 - .1 * ((i // 2) % 3), .30))
            o.location = s.lerp(g, q) + Vector((0, 0, .85 * math.sin(PI * q))) if cr > .3 else (0, 0, -30)
            o.scale = (.030, .030, .040)
        k = [ease(seg(u, .40 + .16 * i, .48 + .16 * i)) for i in range(3)]
        G_ = ((-.40, 5.15), (1.50, 5.15), (.0, 5.0))
        for i, e in enumerate(BK):
            e.location = Vector((-1.75, 5.0, .70)).lerp(Vector((G_[i][0], G_[i][1], .02)), k[i]) if k[i] > 0 or i == 0 else (0, 0, -30)
            e.rotation_euler = (0, .06 * math.sin(9 * t) * (k[i] == 1), 0)
        mv = sum(math.sin(PI * q) for q in k)
        bu(T, t, lt, b, -1.65 + .45 * mv, 5.25, .45 - .5 * (u > .88), z=.02 + .03 * mv, look=(.7, .1) if u < .88 else (0, 0), wide=1.1 + .3 * cr, brow=.8, tilt=.05 * math.sin(3 * t), arms=(1.4, 1.75 + .1 * mv), blink=lt - 2.8)
        s = .9 * seg(u, .5, 1.)
        PD.location, PD.scale = (.55, 5.0, .004), (1.4 * s + 1e-4, .45 * s + 1e-4, 1)
        dolly(ease(u), (.25, .95, .85), (-.25, 1.05, 1.35), (.35, 6, .98), (.05, 6, 1.10), lerp(25, 23, u), (-.05, .05))
        return {}
    return anim


def s_lawyer(S, T):
    """The viper on a pile of quilts like a judge's chair; with the tip of her tail she holds a little bottle with a label up to the light; on a screen of cloth behind her two shadows act: a snake and a drop, a drop and a snake; Ziad notes everything on a long tape."""
    P.air("eve54", 1.6)
    shop(3, 8.8, 95)
    sc = glow("h_scr", (.98, .74, .36), .75)
    hb(sc, None, (1.35, 7.6, 1.85), (1.25, .02, 1.0), bevel=0)
    for q in (-1, 1):
        cyl(O.WOOD(1), None, (1.35 + q * 1.30, 7.55, 1.5), .045, 3.0)
    hb(O.WOOD(1), None, (1.35, 7.55, 2.92), (1.38, .05, .05), bevel=.01)
    sh = K.pbr("h_shd", (.008, .016, .012), 1.)
    SN = K.tube("shs", [(0, 0, .1 * i) for i in range(14)], .060, sh, None, [.3, .6, .8, 1, 1, 1, 1, 1, 1, 1, 1, .95, 1.5, .8])
    DR = K.mesh("shd", [(.17 * math.sin(a) * (1 - .5 * (a > PI) * 0), 0, -.17 * math.cos(a) + (.16 * max(0, -math.cos(a)) ** 3)) for a in np.linspace(0, 2 * PI, 40)][:-1], [tuple(range(39))], sh, None, smooth=False)
    r = random.Random(4)
    for i in range(5):
        hb(FELT((0, 6, 1, 2, 7)[i]), None, (-.85 + r.uniform(-.04, .04), 5.75, .09 + .175 * i), (.62 - .03 * i, .46, .085), bevel=.07)
    vi = Viper()
    BT = K.empty("btl", (0, 0, 0))
    V.lathe("btl", [(0, 0), (.10, 0), (.115, .03), (.115, .15), (.05, .20), (.05, .27), (.06, .28)], K.pbr("h_bgl", (.30, .62, .22), .05, coat=1., alpha=.55), BT, n=40)
    cyl(K.pbr("h_ven", (.42, .56, .06), .1, coat=1.), BT, (0, 0, .07), .10, .12, n=30)
    cyl(O.WOOD(0), BT, (0, 0, .30), .045, .06, n=20)
    hb(IVOR(), BT, (0, -.117, .09), (.06, .003, .045), bevel=0)
    tl = K.tube("tal", [(0, 0, .1 * i) for i in range(8)], .052, K.pbr("h_vip", (.17, .20, .045), .5, coat=.5), None, [1, 1, .95, .9, .8, .7, .55, .3])
    z = ziad()
    n = 50
    TP = ribbon("tpe", [(0, 0, .02 * i) for i in range(n)], .13, None, None, (0, 1, 0), False)
    PN = needle(None, (0, 0, 0), .26)
    keylight(1.4, (0, 1.6, 1.8))

    def anim(t, lt, u):
        vi.put(t, (-.85, 5.70, .88), .15, 1.15, .75, (.5, .2) if u < .5 else (.3, -.1), .85, lt - 2.6, .5 - .9 * (u > .45), tongue=.6, tears=1 if u < .4 else 0, yaw=.25, nod=-.05)
        w = .06 * math.sin(2.4 * t)
        up = ease(seg(u, .10, .26))
        g = Vector((-.10 + w, 5.05, lerp(.95, 1.75, up)))
        s = Vector((-.62, 5.50, 1.02))
        A.pts(tl, [s, s + Vector((.22, -.12, -.03)), s + Vector((.38, -.24, .05)), s.lerp(g, .62) + Vector((.12, -.05, -.10)), s.lerp(g, .85) + Vector((.06, 0, -.03)), g + Vector((-.08, -.12, .02)), g + Vector((.06, -.13, .06)), g + Vector((.13, .02, .09))])
        BT.location, BT.rotation_euler = g + Vector((0, 0, -.06)), (0, .25 * math.sin(2.4 * t), 0)
        ph = .5 + .5 * math.sin(1.7 * t)
        x0 = lerp(.45, 1.35, ph)
        A.pts(SN, [Vector((x0 + .075 * i - .2, 7.52, 1.35 + .11 * math.sin(.9 * i - 5 * t) + (.055 * max(0, i - 8)) ** 1.0 * 2.0)) for i in range(14)])
        DR.location = (lerp(2.25, .55, ph), 7.50, 2.20 + .12 * math.sin(4 * t))
        z.location = (1.72, 5.35, 0)
        k = math.sin(12 * t) * (u < .85)
        zi(T, t, z, (.18, -.42, 1.02, -.5, .3), (-.10 + .05 * k, -.46, 1.12 + .02 * k, -.8, .3), 1, yaw=-.35 + .3 * math.sin(1.1 * t), pitch=.14, brows=.4, blink=lt - 3.0)
        hc = Vector(z.location) + Vector((.05, -.50, 1.03))
        PN.location, PN.rotation_euler = hc + Vector((-.10 + .05 * k, -.03, .02)), (.3, .5, 0)
        L_ = lerp(.4, 2.9, u)
        V_ = []
        for i in range(n):
            q = i / (n - 1) * L_
            if q < .98:
                c = hc + Vector((0, -.02, -q))
                sd = Vector((.065, 0, 0))
            else:
                e = q - .98
                c = Vector((hc.x + .20 * math.sin(6 * e), hc.y - .02 - .55 * e, .045 + .03 * abs(math.sin(8 * e))))
                sd = Vector((.065, 0, 0))
            V_ += [tuple(c - sd), tuple(c + sd)]
        A.put(TP, np.array(V_))
        dolly(ease(u), (-.75, 1.05, 1.35), (.55, 1.15, 1.65), (-.25, 6, 1.32), (.35, 6, 1.38), lerp(25, 24, u), (.05, -.05))
        return {}
    return anim


def s_shoes(S, T):
    """The shoe department: shelves up to the ceiling with boots, slippers, one single ballet shoe; Burghi kneels with a shoe horn before the viper: he tries at her tail a boot, a slipper, a flipper; all fall off; he looks under her, behind her, in her hat."""
    P.air("shop54", 1.8)
    shop(4, 8.9, 96)
    r = random.Random(5)

    def shoe(par, loc, c, s=1., rot=0., kind=0):
        E = K.empty("sho", loc, par)
        E.scale, E.rotation_euler = (s,) * 3, (0, 0, rot)
        m = K.pbr("h_sh%d" % c, FC[c], .35, coat=.6)
        ball(m, E, (0, -.045, .075), (.072, .19, .070))
        hb(INK(), E, (0, -.03, .012), (.072, .185, .012), bevel=.01)
        if kind == 0:
            V.lathe("sht", [(0, .05), (.070, .06), (.072, .12), (.100, .20), (.112, .21), (.118, .27), (.100, .275), (.085, .22), (0, .20)], m, E, n=40).location = (0, .06, 0)
            ring(FELT(c + 1), E, (0, .06, .24), .112, .026)
            for k in range(3):
                hb(IVOR(), E, (0, -.055 - .035 * k, .150 - .012 * k), (.040, .006, .005), (.3, 0, .35 * (-1) ** k), bevel=0)
        elif kind == 1:
            ball(FELT(c + 1), E, (0, -.16, .13), (.035, .035, .035))
        return E
    for z_ in (.10, .95, 1.80, 2.65):
        for x0, w in ((-3.2, 1.25), (3.2, 1.25)):
            hb(O.WOOD(1), None, (x0, 7.4, z_), (w, .30, .03), bevel=.01)
            for i in range(5):
                shoe(None, (x0 - w + .28 + .48 * i, 7.35, z_ + .03), r.randrange(8), 1.15, r.uniform(-.3, .3), (i + int(z_ * 3)) % 2)
    for x in (-4.45, -1.95, 1.95, 4.45):
        hb(O.WOOD(2), None, (x, 7.4, 1.7), (.04, .32, 1.7), bevel=.01)
    cs = hb(FELT(0), None, (.70, 5.75, .22), (.62, .46, .22), bevel=.12)
    vi = Viper()
    b, TH = burghi()
    tl = K.tube("tal", [(0, 0, .1 * i) for i in range(6)], .055, K.pbr("h_vip", (.17, .20, .045), .5, coat=.5), None, [1, 1, .95, .85, .65, .3])
    SH = [shoe(None, (0, 0, 0), 0, 1.5, 0, 0), shoe(None, (0, 0, 0), 1, 1.5, 0, 1), K.empty("flp", (0, 0, 0))]
    K.mesh("flp", [(-.07, .10, .03), (.07, .10, .03), (.16, -.40, .01), (-.16, -.40, .01)], [(0, 1, 2, 3)], FELT(6), SH[2], smooth=False).modifiers.new("s", "SOLIDIFY").thickness = .03
    ball(FELT(6), SH[2], (0, .10, .07), (.09, .10, .06))
    keylight(1.4, (0, 1.6, 1.8))

    def anim(t, lt, u):
        vi.put(t, (.70, 5.75, .43), -.15, 1.25, .8, (-.5, -.6) if u < .7 else (-.3, .7), .9, lt - 2.7, .2, tongue=.4, yaw=-.15)
        g = Vector((-.18, 4.95, .55 + .05 * math.sin(3 * t)))
        s = Vector((.42, 5.45, .56))
        A.pts(tl, [s, s + Vector((-.14, -.14, -.02)), s.lerp(g, .5) + Vector((0, 0, -.06)), s.lerp(g, .75) + Vector((0, 0, -.05)), g + Vector((.06, .02, -.02)), g + Vector((-.06, -.04, .03))])
        for i, e in enumerate(SH):
            a = .06 + .21 * i
            q = seg(u, a, a + .06)
            f = max(0, u - a - .12) * 5
            h_ = Vector((-.72, 4.88, .85))
            p1 = g + Vector((-.06, -.02, -.10))
            c = h_.lerp(p1, ease(q))
            c.z = max(.02, c.z - 2.6 * f * f)
            c.x -= .10 * min(f, .6) * 2 + .22 * i * min(f, .5) * 2
            c.y -= .28 * i * min(f, .5) * 2
            e.location = c if u > a - .02 else (0, 0, -30)
            e.rotation_euler = (0, 0, .8 + .5 * min(f, .5))
        lk = seg(u, .68, .74)
        bu(T, t, lt, b, -1.15 + .25 * lk, 5.35, .55, z=.02 - .0 * lk, look=(.6, -.6) if lk < .5 else (.8, .7 * math.sin(4 * t)), wide=1.1 + .3 * lk, brow=.3 + .6 * lk, nod=.12 - .15 * lk, tilt=.05 * math.sin(3 * t) + .16 * lk * math.sin(2.5 * t), arms=(1.5, 1.7 + .2 * abs(math.sin(5 * t))), blink=lt - 2.2)
        dolly(ease(u), (-.75, 1.25, 1.15), (.45, 1.05, 1.45), (-.15, 6, .98), (.05, 6, 1.22), lerp(26, 24, u), (.05, -.05))
        return {}
    return anim


def s_spurs(S, T):
    """A row of animals behind a screen, only their hind feet look out under it: Ziad goes along with a lamp: two males: a spur shines; two females: nothing; over each pair the tail wags; he puts a small flag with a needle on each spur, the viper slinks off ashamed."""
    P.air("shop54", 1.8)
    shop(0, 8.8, 97)
    n, m = 90, 6
    for k in range(4):
        x0 = -2.45 + 1.35 * k
        hb(FELT((6, 1, 2, 0)[k]), None, (x0, 6.2, 1.32), (.63, .03, .70), (0, 0, .10 * (-1) ** k), bevel=.02)
        stitches([[(x0 - .52 + .08 * i, 6.12, 1.85) for i in range(14)], [(x0 - .52 + .08 * i, 6.12, .78) for i in range(14)]], THR(4), .07, .05, .012, .008)
        for q in (-1, 1):
            cyl(O.WOOD(1), None, (x0 + q * .66, 6.2, 1.05), .032, 2.1)
    PS = []
    for k in range(4):
        x = -2.45 + 1.35 * k
        p = Plat()
        ps = _spur(p.E, .62) if k % 2 == 0 else None
        if ps:
            ps.location, ps.rotation_euler = (.235, .30, .075), (0, 0, 2.2)
        PS.append((p, x, ps))
    FG = []
    for k in (0, 2):
        e = K.empty("flg", (0, 0, 0))
        cyl(STEEL(), e, (0, 0, .17), .007, .34, n=12)
        K.mesh("flg", [(0, 0, .34), (.20, 0, .27), (0, 0, .20)], [(0, 1, 2)], FELT(0), e, smooth=False).modifiers.new("s", "SOLIDIFY").thickness = .01
        FG.append((e, k))
    LT = K.empty("ltn", (0, 0, 0))
    cyl(glow("h_win", (.98, .82, .42), .85), LT, (0, 0, 0), .055, .13, n=30)
    for z_ in (-.075, .075):
        cyl(BRAS(), LT, (0, 0, z_), .072, .02, n=30)
    LI = K.light("POINT", (0, 0, 1), 26, (1, .74, .40), .06)
    GL = [ball(glow("h_gln", (1, .88, .50), 1.3), None, (0, 0, -30), .03) for _ in range(2)]
    z = ziad()
    vi = Viper()
    keylight(1.3, (0, 1.6, 1.6))

    def anim(t, lt, u):
        g = seg(u, .02, .80)
        x = lerp(-2.95, 1.75, g)
        st = abs(math.sin(5 * t)) * (0 < g < 1)
        z.location = (x, 5.0, .02 + .02 * st)
        zi(T, t, z, (.42, -.30, .95, -.2, .4), (-.30, -.19, .98, 1.05, .35), 1, yaw=.25, pitch=.24, lean=.12, brows=.6, blink=lt - 2.6)
        LT.location = Vector(z.location) + Vector((.46, -.32, .66))
        LI.location = Vector(LT.location) + Vector((.05, .15, .0))
        for k, (p, px, ps) in enumerate(PS):
            near = math.exp(-((x + .45 - px) / .45) ** 2)
            p.put(t, (px, 6.05, .02), PI + .06 * math.sin(2 * t + k), 1.35, blink=9, tail=.35 + .5 * near, swim=.3 * near)
        for i, (e, k) in enumerate(FG):
            px = PS[k][1]
            w = Vector((px - .235 * 1.35 - .10, 6.05 - .30 * 1.35 - .20, .12))
            on = x + .1 > px
            e.location = w + Vector((-.05, -.02, .0)) if on else (0, 0, -30)
            e.rotation_euler = (0, .10 * math.sin(6 * t), 0)
            tw = max(0, math.sin(5 * t + 2 * i)) ** 8
            GL[i].location = w + Vector((0, -.06, .03)) if abs(x + .45 - px) < .5 else (0, 0, -30)
            GL[i].scale = (.012 + .05 * tw, .01, .012 + .05 * tw)
        sl = ease(seg(u, .55, 1.0))
        vi.put(t, (2.35 + 1.4 * sl, 4.5, 0), -.75 + 2.2 * ease(seg(u, .5, .6)), 1.2, .65 - .3 * sl, (-.6, 0) if u < .5 else (.3, -.5), .8, lt - 1.8, .8, tears=1, nod=.2 * sl)
        dolly(ease(u), (-1.35, .95, 1.05), (.95, .95, 1.25), (-1.05, 6, .92), (.85, 6, .95), lerp(24, 23, u), (.05, -.05))
        return {}
    return anim


def s_target(S, T):
    """Burghi as a detective with a pin board: photographs of enemies on threads of wool: a crocodile, a rat, an ape, himself; he throws small needles like darts; each hits, none is right; Ziad takes a mirror and hangs it on the last free nail: in it looks the animal himself."""
    P.air("shop54", 1.8)
    shop(5, 9.0, 98)
    BD = K.empty("brd", (.45, 7.3, 1.75))
    hb(O.WOOD(1), BD, (0, .04, 0), (1.75, .05, 1.20), bevel=.03)
    hb(FELT(5), BD, (0, -.02, 0), (1.65, .02, 1.10), bevel=0)
    CP_ = [(-1.05, .45), (-.05, .60), (-1.05, -.50), (-.05, -.42)]
    sk = K.pbr("h_ink3", (.055, .040, .022), .9)
    for i, (x, y) in enumerate(CP_):
        hb(IVOR(), BD, (x, -.06, y), (.40, .008, .36), (0, .05 * (-1) ** i, 0), bevel=0)
        if i == 0:
            hb(FELT(3), BD, (x - .05, -.085, y - .02), (.24, .012, .055), bevel=.01)
            hb(FELT(3), BD, (x + .14, -.085, y + .06), (.10, .012, .06), bevel=.02)
            for k in range(6):
                hb(IVOR(), BD, (x - .27 + .06 * k, -.10, y - .08), (.013, .005, .020), bevel=0)
        elif i == 1:
            ball(FELT(5), BD, (x, -.085, y - .03), (.17, .012, .13))
            for q in (-1, 1):
                ball(FELT(5), BD, (x + q * .13, -.085, y + .12), (.07, .012, .07))
            K.tube("rtt", [(x + .15, -.09, y - .10), (x + .25, -.09, y - .18), (x + .33, -.09, y - .10)], .010, FELT(0), BD)
        elif i == 2:
            ball(FELT(5), BD, (x, -.085, y + .02), (.16, .012, .17))
            ball(FELT(4), BD, (x, -.098, y - .02), (.115, .012, .10))
        else:
            ball(K.pbr("h_tq", (.045, .30, .30), .5), BD, (x, -.085, y), (.19, .012, .15))
            for q in (-1, 1):
                ball(IVOR(), BD, (x + q * .07, -.098, y + .03), (.06, .010, .07))
        for q in ((-1, 1) if i < 3 else ()):
            ball(IVOR(), BD, (x + q * .05 + (.14 if i == 0 else 0), -.105, y + (.09 if i == 0 else .05)), (.028, .010, .030))
            ball(INK(), BD, (x + q * .05 + (.14 if i == 0 else 0), -.112, y + (.09 if i == 0 else .05)), (.012, .008, .014))
        if i == 3:
            for q in (-1, 1):
                ball(INK(), BD, (x + q * .06, -.105, y + .03), (.022, .008, .026))
    for a, c in ((0, 1), (1, 2), (2, 3), (0, 3)):
        K.tube("yrn", [(CP_[a][0], -.12, CP_[a][1] + .30), ((CP_[a][0] + CP_[c][0]) / 2, -.13, (CP_[a][1] + CP_[c][1]) / 2 + .20), (CP_[c][0], -.12, CP_[c][1] + .30)], .010, THR(0), BD)
    K.tube("yrn", [(CP_[1][0], -.12, CP_[1][1] + .30), (.6, -.13, .55), (1.05, -.12, .45)], .010, THR(0), BD)
    DT = [needle(None, (0, 0, 0), .42) for _ in range(4)]
    for i, e in enumerate(DT):
        ball(FELT(i), e, (0, 0, .40), (.045, .045, .06))
    MR = K.empty("mir", (0, 0, 0))
    ring(BRAS(), MR, (0, 0, 0), .40, .045, (PI / 2, 0, 0))
    cyl(K.pbr("h_mr2", (.30, .42, .32), .2, coat=.6), MR, (0, .01, 0), .39, .02, (PI / 2, 0, 0), n=60)
    p = Plat(MR)
    z, (b, TH) = ziad(), burghi()
    keylight(1.4, (0, 1.6, 1.9))

    def anim(t, lt, u):
        for i, e in enumerate(DT):
            a = .06 + .125 * i
            q = seg(u, a, a + .045)
            s = Vector((-1.10, 4.95, 1.62))
            g = Vector((.45 + CP_[i][0] + .03, 7.20, 1.75 + CP_[i][1] + .05))
            wb = .15 * math.sin(60 * (u - a)) * math.exp(-22 * max(0, u - a - .045))
            e.location = s.lerp(g, q) + Vector((0, 0, .25 * math.sin(PI * q))) if q > 0 else (0, 0, -30)
            d = (g - s).normalized()
            e.rotation_euler = (-d).to_track_quat("Z", "Y").to_euler()
            e.rotation_euler.x += wb * (q == 1)
        th = max(math.exp(-((u - .06 - .125 * i) / .02) ** 2) for i in range(4))
        dn = u > .60
        bu(T, t, lt, b, -1.65, 5.45, .75 - .2 * dn, z=.02, look=(.8, .2), wide=.9 + .6 * (u > .80), brow=-.5 + 1.4 * dn, tilt=.05 * math.sin(3 * t), arms=(1.4, 2.5 - .8 * th if not dn else 1.6), blink=lt - 3.3)
        g = ease(seg(u, .56, .74))
        c = Vector((2.45, 5.6, 1.35)).lerp(Vector((1.50, 7.16, 1.80)), g)
        MR.location, MR.rotation_euler = c, (0, .10 * math.sin(6 * t) * math.exp(-3 * max(0, u - .74) * 5) * (g == 1), 0)
        p.put(t, (0, -.10, -.12) if g > .5 else (0, 0, -30), .1 * math.sin(2 * t), .62, (-.1, 0), 1.0, lt - 4.0, .6 + .3 * (u > .85), nod=.25, open=.3 * (u > .85))
        z.location = (lerp(2.55, 2.45, g), lerp(5.55, 6.35, g), 0)
        zi(T, t, z, (.30, -.19, .98, 1.05, .35), (-.42, -.36, 1.34, -.8, .2) if u < .76 else (-.52, -.22, 1.32, -.5, .3), 1, yaw=-.35 - .15 * g, pitch=-.03, brows=.7, blink=lt - 2.7)
        dolly(ease(u), (-.55, .95, 1.65), (.55, 1.55, 1.65), (.05, 6, 1.52), (.55, 6, 1.58), lerp(22, 26, u), (-.05, .05))
        return {}
    return anim


def s_duel(S, T):
    """A duel at sunset on the bank: two animals with small capes, back to back, three steps, they turn; they draw the hind foot like a rapier; clang, clang, sparks; on a balcony of a spool a lady animal with a fan yawns, takes the arm of a third who brings a flower."""
    P.air("eve54", 1.9)
    h = patch(-.05, 99, amp=.45, flat=10)
    R_ = threadriver([(-8 + 1.0 * i, 9.6 + .35 * math.sin(.7 * i)) for i in range(17)], 2.0, 16, 9, .06)
    button(None, (-1.2, 25, 3.2), 1.9, 1)
    tree((-5.4, 12, 0), 1.6, 1)
    P1, P2, LA, P3 = Plat(), Plat(), Plat(), Plat()
    S1, S2 = _spur(P1.E, 1.1), _spur(P2.E, 1.1)
    CPs = []
    for p, c in ((P1, 0), (P2, 2)):
        a, q = np.meshgrid(np.linspace(-.35, PI + .35, 24), np.linspace(0, 1, 9))
        o = K.mesh("cpe", np.stack([.235 * np.cos(a) * (1 + .18 * q), -.14 + .50 * q, .17 + .19 * np.sin(a) * (1 + .15 * q)], -1).reshape(-1, 3), OK.grid(24, 9), FELT(c), p.E)
        o.modifiers.new("s", "SOLIDIFY").thickness = .012
        CPs.append(o)
    spool(None, (2.15, 6.5, 0), 1.25, 0)
    for i in range(12):
        a = 2 * PI * i / 12
        cyl(BRAS(), None, (2.15 + .42 * math.cos(a), 6.5 + .42 * math.sin(a), 1.40), .010, .30, n=10)
    ring(BRAS(), None, (2.15, 6.5, 1.55), .42, .016)
    FN = K.empty("fan", (0, 0, 0))
    for i in range(7):
        a = -.9 + .3 * i
        K.mesh("fan", [(0, 0, 0), (.24 * math.sin(a - .14), 0, .24 * math.cos(a - .14)), (.26 * math.sin(a), -.015, .26 * math.cos(a)), (.24 * math.sin(a + .14), 0, .24 * math.cos(a + .14))], [(0, 1, 2, 3)], FELT((1, 4)[i % 2]), FN, smooth=False).modifiers.new("s", "SOLIDIFY").thickness = .008
    FW = K.empty("flw", (0, 0, 0))
    K.tube("flw", [(0, 0, 0), (.02, 0, .16), (0, 0, .32)], .010, FELT(6), FW)
    button(FW, (0, 0, .36), .085, 1, (1.2, 0, 0))
    LD = [cyl(O.WOOD(1), None, (1.55, 6.2, .16 + .24 * i), .018, .30, (0, PI / 2, 0), n=12) for i in range(5)]
    for q in (-1, 1):
        cyl(O.WOOD(1), None, (1.55 + q * .16, 6.2, .62), .022, 1.3, n=12)
    SKs = [ball(glow("h_gln", (1, .88, .50), 1.3), None, (0, 0, -30), .03) for _ in range(12)]
    keylight(1.4, (0, 1.6, 1.8))

    def anim(t, lt, u):
        flow(R_, t)
        g = ease(seg(u, .04, .26))
        tn = ease(seg(u, .28, .36))
        fi = seg(u, .40, .44)
        ck = math.sin(8.5 * t) * fi
        for p, sp, q, c in ((P1, S1, -1, 0), (P2, S2, 1, 1)):
            x = -.75 + q * lerp(.30, 1.15, g) - q * .55 * ease(seg(u, .36, .44)) + .06 * ck * q
            rot = q * lerp(PI / 2, -PI / 2 - .25, tn)
            k = abs(math.sin(9 * t)) * (0 < g < 1)
            p.put(t, (x, 5.2, .02 + .03 * k), rot if tn < 1 else q * (-PI / 2 - .3), 1.35, (0, .1), .7, lt - 2.0 - .4 * c, -.9, tail=.4, swim=.6 * (0 < g < 1), pitch=-.45 * fi, nod=.35 * fi)
            sp.location, sp.rotation_euler = ((q * -.10, -.36, .10 + .05 * ck * (1 if c else -1)), (.15 + .5 * ck * (1 if c else -1), 0, 0)) if fi > 0 else ((q * -.20, .28, .07), (0, 0, 1.2))
        c0 = Vector((-.75, 4.95, .52))
        for i, o in enumerate(SKs):
            ph = (2.7 * t + .02 * i) % 1
            a = 2 * PI * i / 12
            o.location = c0 + Vector((math.cos(a) * .5 * ph, -.1, math.sin(a) * .5 * ph + .1 - .3 * ph * ph)) if fi > .5 else (0, 0, -30)
            o.scale = (.022 * (1 - ph) + 1e-4,) * 3
        ya = math.sin(PI * seg(u, .44, .60))
        ar = ease(seg(u, .62, .78))
        LA.put(t, (2.15 - .08 * ar, 6.35, 1.26), -.35, 1.0, (-.8, -.5) if u < .44 else (-.7, 0), .8 - .5 * ya, .05 if ya > .5 else lt - 1.7, .1 + .6 * ar, open=1.3 * ya, nod=.10 - .3 * ya, tail=.3)
        FN.location, FN.rotation_euler = (1.86, 5.92, 1.42), (0, -.4 + .35 * math.sin(7 * t), 0)
        P3.put(t, (lerp(3.6, 1.62, ar) if ar < 1 else 1.62, 6.02, lerp(.0, 1.12, ease(seg(u, .66, .80)))), -.4 + 1.2 * ar, .95, (.6, .3), .9, lt - 4.2, .7, tail=.5, swim=.4, nod=-.1, pitch=-.5 * ar)
        FW.location, FW.rotation_euler = Vector(P3.E.location) + Vector((.22 * ar, -.42, .22)), (0, .25 * math.sin(5 * t), 0)
        dolly(ease(u), (-1.05, .85, .95), (.75, .95, 1.35), (-.75, 6, .95), (.55, 6, 1.15), lerp(25, 22, u), (.05, -.05))
        return {}
    return anim
