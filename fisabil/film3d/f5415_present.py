"""FILM 54, scene 15: a present from the tailors

Lines: 0 Z we are two tailors, let us make him a present! | 1 B a small hat, and on it is written: original! | 2 Z and you, what would you choose from the bodies of the animals? | 3 B I want a fridge in my tail! | 4 Z we wait for your answers, follow us! | 5 B Ziad! at the door is a man who sells pills! | 6 Z pills? against what? | 7 B against the tail of a star! he says it passes tonight! | 8 Z a star with a tail?! then close all windows!"""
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
SOURCES = []


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_sew)), dict(t0=w(1) - .3, f=live(s_hat)), dict(t0=w(2) - .3, f=live(s_choose)), dict(t0=w(3) - .3, f=live(s_fridge)),
            dict(t0=w(4) - .3, f=live(s_follow)), dict(t0=w(5) - .3, f=live(s_seller)), dict(t0=w(6) - .3, f=live(s_pill)), dict(t0=w(7) - .3, f=live(s_star)),
            dict(t0=w(8) - .3, f=live(s_shut))]


def _comet(par=None, s=1.):
    """The star with a tail: a warm round head, a long tail of threads to the upper left; returns (E, threads)."""
    E = K.empty("cmt", (0, 0, 0), par)
    E.scale = (s,) * 3
    ball(glow("h_cm1", (1, .84, .46), 1.15), E, (0, 0, 0), (.30, .12, .30))
    TT = []
    for i in range(15):
        a = -.30 + .043 * i
        TT.append((K.tube("ctl", [(0, .02, 0)] * 12, .055, glow("h_cm%d" % (2 + i % 2), ((1, .62, .22), (.98, .78, .40))[i % 2], .8), E, [1, 1.1, 1.1, 1, 1, .9, .8, .7, .6, .5, .35, .1]), a, i))
    return E, TT


def _blow(TT, t, L_=6.):
    for o, a, i in TT:
        l_ = L_ * (.65 + .35 * math.cos(3.2 * a)) * (.85 + .15 * math.sin(1.9 * i))
        A.pts(o, [Vector((-math.cos(a + .42) * l_ * j / 11, .03 + .002 * i, math.sin(a + .42) * l_ * j / 11 + .05 * j / 11 * math.sin(4 * t - .8 * j + i) + (i - 7) * .030)) for j in range(12)])


def s_sew(S, T):
    """Full speed: the machine races, Ziad pushes the cloth, Burghi turns the wheel until it smokes; scraps fly like confetti; spools on the shelf spin; the platypus sits before it with both feet over his eyes, but peeps."""
    P.air("shop54", 1.8)
    shop(1, 8.7, 151)
    h = bench(.05, 5.7, 1.25, .5, .72, 6)
    M_ = Mach()
    z, (b, TH) = ziad(), burghi()
    p = Plat()
    CL = K.mesh("cls", np.zeros((60, 3)), OK.grid(12, 5), FELT(0), None)
    CL.modifiers.new("s", "SOLIDIFY").thickness = .02
    X_, Y_ = np.meshgrid(np.linspace(0, 1, 12), np.linspace(-.16, .16, 5))
    r = random.Random(4)
    SC_ = [(K.mesh("scr", [(-.05, 0, -.04), (.05, 0, -.03), (.03, 0, .05), (-.04, 0, .04)], [(0, 1, 2, 3)], FELT(i % 8), None, smooth=False), i, r.uniform(0, 6.28), r.uniform(.6, 1.6)) for i in range(26)]
    for o, *_ in SC_:
        o.modifiers.new("s", "SOLIDIFY").thickness = .012
    PF = Puff(8, (.44, .38, .26), .3, 151)
    keylight(1.5, (0, 1.6, 1.8))

    def anim(t, lt, u):
        sp = 1 + 1.6 * u
        M_.put(t, (.10, 5.60, h), 0, 1.55, sp)
        M_.E.location.x += .012 * math.sin(55 * t) * sp
        z.location = (-.95, 6.15, 0)
        k = .06 * math.sin(9 * t)
        zi(T, t, z, (.52 + k, -.52, 1.08, -.2, .2), (-.02 + k, -.58, 1.08, -.2, .2), 1, yaw=.35 + .1 * math.sin(3 * t), pitch=.20, lean=.12, brows=-.1, blink=lt - 2.6)
        a = 11 * t
        bu(T, t, lt, b, 1.62, 5.55, -.55, z=.02 + .03 * abs(math.sin(a)), look=(-.7, .1), wide=1.3, brow=-.5, tilt=.10 * math.sin(a), arms=(1.95 + .35 * math.sin(a), 1.5), blink=lt - 3.3)
        q = X_ * (.6 + .9 * u)
        A.put(CL, np.stack([-.42 - q, 5.36 + Y_, np.where(q < .72, h + .20 - .16 * np.minimum(q / .3, 1) + .02 * np.sin(20 * q + 9 * t), h + .04 - (q - .72))], -1).reshape(-1, 3))
        for o, i, a_, v in SC_:
            f = (.9 * t + i / 26) % 1
            o.location = (-.38 + math.cos(a_) * v * f, 5.3 + .4 * math.sin(a_) * f, h + .35 + 1.9 * v * f - 2.6 * f * f)
            o.rotation_euler = (9 * f + i, 7 * f, i)
        PF.put((1.1 * t) % 1 if u > .45 else 1.3, (.85, 5.4, h + .85), .4)
        pk = u > .45 and math.sin(2.5 * t) > 0
        p.put(t, (-1.75, 4.75, .02), .75, 1.6, (.6, .3), .8 if pk else .03, 9, .8, tail=.8, pitch=-.85, nod=.55)
        dolly(ease(u), (.65, .95, 1.25), (-.55, 1.15, 1.55), (.15, 6, 1.12), (-.05, 6, 1.12), lerp(24, 23, u), (.05, -.05))
        return {}
    return anim


def s_hat(S, T):
    """The hat: small, mustard, with a feather and embroidered letters; Burghi carries it on a cushion like a crown, drums of thread; he sets it on the platypus; it slips over one eye; he turns before the mirror, turns, and grows two fingers; everybody claps with paws and wings."""
    P.air("eve54", 1.7)
    shop(4, 8.7, 152)
    V.lathe("std", [(0, 0), (.62, 0), (.64, .06), (.52, .12), (.44, .30), (.52, .42), (.66, .46), (.66, .54), (0, .54)], O.WOOD(1), None, n=70).location = (.45, 5.65, 0)
    p = Plat()
    HT = K.empty("hht", (0, 0, 0))
    V.lathe("hht", [(0, .21), (.13, .20), (.165, .15), (.17, .03), (.26, .01), (.26, -.012), (.16, .0)], FELT(1), HT, n=60)
    ring(FELT(2), HT, (0, 0, .035), .172, .020)
    K.tube("hft", [(.16, .02, .04), (.24, .05, .20), (.22, .08, .34)], .022, FELT(6), HT, [.5, 1, .2])
    V.digits("أصلي", FELT(0), .155, .012, .003, HT, (0, -.172, .075))
    cs = cushion(None, (0, 0, 0), .9, 2, 0)
    b, TH = burghi()
    d, hn, bv = Duck(), Hen(), Beaver()
    SL = [(ball(glow("h_gln", (1, .88, .50), 1.3), None, (0, 0, -30), .03), i) for i in range(8)]
    keylight(1.6, (0, 1.6, 1.8))

    def anim(t, lt, u):
        g = ease(seg(u, .0, .24))
        s = ease(seg(u, .28, .42))
        bx = lerp(-2.6, -.85, g)
        bu(T, t, lt, b, bx, 5.05, .75, z=.02 + .015 * abs(math.sin(5 * t)) * (0 < g < 1), look=(.8, .1), wide=1.1, brow=.6, tilt=.04 * math.sin(4 * t), arms=(1.6, 1.85 + .35 * math.sin(PI * s)), blink=lt - 2.4)
        c = Vector((bx + .52, 4.62, 1.02))
        cs.location = c + Vector((0, 0, -.06))
        r = 2 * PI * ease(seg(u, .60, .90))
        up = .06 * ease(seg(u, .55, .65))
        p.put(t, (.45, 5.65, .56), -.25 + r, 1.75, (-.4, .3) if u < .42 else (0, .1), .9, lt - 3.6, .7, tail=.4, pitch=-.45, nod=.35 - .3 * up)
        w = p.E.matrix_basis @ (Matrix.Translation(p.H.location) @ p.H.rotation_euler.to_matrix().to_4x4()) @ Vector((0, -.03, .165))
        HT.location = (c + Vector((0, 0, .12))).lerp(w, s) + Vector((0, 0, .45 * math.sin(PI * s)))
        HT.rotation_euler = (-.10 * s, .12 * s + .04 * math.sin(3 * t), -.05 * (1 - s) + (-.25 + r) * s)
        k = 1.75 * lerp(.75, .82, s)
        HT.scale = (k, k, k)
        for o, i in SL:
            q = seg(u, .42, .58)
            a = 2 * PI * i / 8
            o.location = w + Vector((math.cos(a) * (.4 + .4 * q), -.4, .15 + math.sin(a) * (.35 + .35 * q))) if 0 < q < 1 else (0, 0, -30)
            o.scale = (.03 * (1 - q) + 1e-4,) * 3
        cl = u > .5
        d.put(t, (1.75, 6.2, .02), -.55, 1.3, (-.5, .2), 1.0, lt - 2.9, .4, jaw=.7 * cl * abs(math.sin(7 * t)), flap=1.0 * cl)
        hn.put(t, (2.35, 5.45, .02), -.75, 1.35, (-.6, .3), 1.0, lt - 4.1, .4, flap=1.0 * cl)
        q = abs(math.sin(9 * t)) * cl
        bv.put(t, (-.95, 6.75, .02), .25, 1.3, (.5, .1), 1.0, lt - 3.8, .5, a=(.17 - .12 * q, -.32, .50), b=(-.17 + .12 * q, -.32, .50))
        dolly(ease(u), (-.75, 1.15, 1.35), (.65, 1.65, 1.35), (-.15, 6, 1.12), (.42, 6, 1.12), lerp(24, 27, u), (-.05, .05))
        return {}
    return anim


def s_choose(S, T):
    """Ziad on a revolving stage, looks right at us; with each half turn another gift is sewn on him: wings of patches, the flat tail of the beaver, long ears; behind him the curtains change colour; he shrugs, points at us."""
    P.air("day54", 1.8)
    hb(K.pbr("h_flr", (.24, .125, .048), .45, bump=.3, bscale=9, coat=.35, col2=(.31, .17, .065), cscale=1.4), None, (0, 5, -.06), (9, 5, .05), bevel=0)
    CU = []
    for k in range(3):
        n, m = 90, 5
        X_, Z_ = np.meshgrid(np.linspace(-6, 6, n), np.linspace(0, 5, m))
        o = K.mesh("cur", np.stack([X_, 8.3 + .16 * np.sin(5.5 * X_ + k) + .10 * k, Z_], -1).reshape(-1, 3), OK.grid(n, m), FELT((2, 7, 6)[k]), None)
        CU.append(o)
    cyl(O.WOOD(1), None, (.0, 5.8, .10), 1.05, .20, n=80)
    for i in range(20):
        a = 2 * PI * i / 20
        ball(glow("h_blb", (1, .82, .46), 1.0), None, (1.06 * math.cos(a), 5.8 + 1.06 * math.sin(a), .10), (.045,) * 3)
    z = ziad()
    WG, TL, GV = K.empty("wgs", (0, .14, 1.30), z), K.empty("tls", (0, .16, .86), z), K.empty("ear", (0, 0, 1.78), z)
    for q in (-1, 1):
        for i in range(6):
            K.mesh("wfe", [(q * .04, 0, 0), (q * (.80 - .07 * i), .06, .42 - .22 * i), (q * (.90 - .07 * i), .06, .28 - .22 * i), (q * .04, 0, -.10)], [(0, 1, 2, 3)], FELT((1, 4, 0)[i % 3]), WG, smooth=False).modifiers.new("s", "SOLIDIFY").thickness = .015
        K.tube("ers", [(q * .07, .02, 0), (q * .11, .03, .26), (q * .16, .01, .48)], .055, FELT(4), GV, [.8, 1.2, .4])
        K.tube("eri", [(q * .072, -.030, .05), (q * .112, -.035, .26), (q * .155, -.03, .42)], .025, FELT(7), GV, [.8, 1.2, .4])
    ball(K.pbr("h_fd", (.16, .075, .028), .95, bump=1.6, bscale=36), TL, (0, .30, -.28), (.26, .10, .46), (.9, 0, 0))
    keylight(1.6, (0, 1.6, 1.9))

    def anim(t, lt, u):
        k = 0 if u < .28 else (1 if u < .50 else (2 if u < .72 else 3))
        tn = 2 * PI * sum(ease(seg(u, a, a + .10)) for a in (.23, .45, .67))
        for i, o in enumerate(CU):
            o.location = (0, 0, 0) if i == min(k, 2) else (0, 0, -30)
        z.location = (.0, 5.8, .20)
        z.rotation_euler = (0, 0, tn)
        WG.scale = (1, 1, 1) if k == 1 else (1e-4,) * 3
        WG.rotation_euler = (0, 0, .15 * math.sin(9 * t))
        TL.scale = (1, 1, 1) if k == 2 else (1e-4,) * 3
        TL.rotation_euler = (0, .5 * math.sin(7 * t), .7 * math.sin(3.5 * t) + .6)
        GV.scale = (1, 1, 1) if k == 3 else (1e-4,) * 3
        pt = ease(seg(u, .80, .88))
        sh = math.sin(PI * seg(u, .06, .22))
        zi(T, t, z, (lerp(.34 + .12 * sh, .30, pt), -.34, 1.05 + .15 * sh, -.2, .3), (lerp(-.34 - .12 * sh, -.10, pt), lerp(-.34, -.62, pt), lerp(1.05 + .15 * sh, 1.32, pt), lerp(-.2, .2, pt), .3), 1, yaw=0, pitch=.02, tilt=.08 * math.sin(2 * t), brows=.8, blink=lt - 2.7)
        dolly(ease(u), (-.45, 1.45, 1.35), (.25, 2.35, 1.55), (-.05, 6, 1.25), (.02, 6, 1.35), lerp(24, 27, u), (-.05, .05))
        return {}
    return anim


def s_fridge(S, T):
    """Burghi's dream: from his back grows a beaver tail as large as a cupboard, in it a small door with a brass handle; he opens it: light, cold mist, shelves with an oil can, a cake, a lemon, a shrimp; the platypus helps himself to the shrimp; Burghi slaps the tail shut: everything shakes."""
    P.air("shop54", 1.8)
    shop(3, 8.8, 154)
    b, TH = burghi()
    TL = K.empty("tal", (.75, 5.7, .95))
    fd = K.pbr("h_fd", (.16, .075, .028), .95, bump=1.6, bscale=36)
    n = 48
    PT_ = [((.78 + .06 * math.cos(2 * a)) * math.cos(a), .98 * math.sin(a)) for a in np.linspace(0, 2 * PI, n + 1)[:-1]]
    inn = [(max(-.47, min(.47, x * 1.2)), max(-.60, min(.60, z_ * 1.2))) for x, z_ in PT_]
    v = [(x, -.16, z_) for x, z_ in PT_] + [(x, -.16, z_) for x, z_ in inn] + [(x, .20, z_) for x, z_ in PT_]
    f = [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)] + [((i + 1) % n, i, 2 * n + i, 2 * n + (i + 1) % n) for i in range(n)] + [tuple(range(3 * n - 1, 2 * n - 1, -1))]
    K.mesh("tal", v, f, fd, TL, smooth=False)
    gl = glow("h_ice", (.86, .92, .66), .70)
    hb(gl, TL, (0, .12, 0), (.48, .01, .61), bevel=0)
    for q in (-1, 1):
        hb(IVOR(), TL, (q * .475, -.02, 0), (.012, .14, .61), bevel=0)
        hb(IVOR(), TL, (0, -.02, q * .605), (.48, .14, .012), bevel=0)
    for z_ in (-.20, .20):
        hb(STEEL(), TL, (0, -.02, z_), (.465, .13, .010), bevel=0)
    DO = K.empty("dor", (.49, -.18, 0), TL)
    hb(fd, DO, (-.49, -.03, 0), (.48, .035, .61), bevel=.02)
    for i in range(3):
        for q in (-1, 1):
            hb(INK(), DO, (-.49 + q * .20, -.070, -.36 + .34 * i), (.22, .004, .010), (0, q * .5, 0), bevel=0)
    K.tube("hnd", [(-.90, -.07, -.12), (-.90, -.13, -.10), (-.90, -.13, .10), (-.90, -.07, .12)], .018, BRAS(), DO)
    V.lathe("can", [(0, 0), (.10, 0), (.10, .16), (.03, .22), (.02, .30), (0, .30)], FELT(0), TL, n=40).location = (-.28, -.03, -.59)
    ball(K.pbr("h_lem", (.86, .60, .05), .4, coat=.6, bump=.4, bscale=40), TL, (.05, -.03, -.50), (.11, .085, .085))
    cyl(K.pbr("h_cak", (.52, .27, .085), .85, bump=.5, bscale=24), TL, (-.10, -.02, -.10), .17, .16, n=50)
    cyl(IVOR(), TL, (-.10, -.02, 0), .175, .03, n=50)
    for i in range(3):
        ball(FELT((2, 6, 1)[i]), TL, (.22 + .08 * (i % 2), -.05, -.13 + .08 * i), (.06, .06, .05))
    SM = K.empty("smp", (0, 0, 0))
    shrimp(SM, .9)
    p = Plat()
    PF = Puff(16, (.62, .62, .46), .3, 154)
    CON = K.tube("con", [(0, 0, .1 * i) for i in range(6)], .12, fd, None, [1, .9, .8, .9, 1.2, 1.6])
    keylight(1.5, (0, 1.6, 1.9))

    def anim(t, lt, u):
        g = ease(seg(u, .0, .16))
        o = ease(seg(u, .22, .36)) * (1 - ease(seg(u, .84, .89)))
        jl = .05 * math.sin(26 * t) * math.exp(-14 * max(0, u - .89)) * (u > .89)
        s = max(.02, g * (1 + .25 * math.sin(3 * PI * g) * (1 - g)))
        TL.scale = (s, s, s)
        TL.rotation_euler = (0, .05 * math.sin(2.4 * t) + jl, .12)
        DO.rotation_euler = (0, 0, 1.95 * o)
        bu(T, t, lt, b, -.85, 5.45, .35 - .25 * (u > .5), z=.02, look=(.7, .1) if .18 < u < .5 else (0, .1), wide=1.2, brow=.7, tilt=.05 * math.sin(4 * t) + jl, arms=(1.5, 1.75 + .25 * math.sin(PI * seg(u, .16, .38))), blink=lt - 2.6)
        A.pts(CON, [Vector((-.80, 5.70, .62)).lerp(Vector((.40, 5.85, .60)), i / 5 * max(.05, g)) + Vector((0, 0, -.22 * math.sin(PI * i / 5))) for i in range(6)])
        PF.put((.8 * t) % 1 if o > .4 else 1.3, (.75, 5.3, .5), .7)
        c = seg(u, .44, .56)
        px = lerp(3.2, 1.72, ease(c))
        gr = ease(seg(u, .60, .68))
        p.put(t, (px, 4.75, .02 + .02 * abs(math.sin(9 * t)) * (0 < c < 1)), -1.15 + .9 * gr, 1.55, (-.4, .5) if gr < .5 else (0, .1), .9, lt - 9, .4, tail=.4, pitch=-.55, nod=.10, open=.8 * seg(u, .56, .60) * (1 - gr) + .3 * gr * abs(math.sin(9 * t)), cheek=.8 * gr)
        sp = TL.matrix_basis @ Vector((.12, -.05, .30))
        bl = p.E.matrix_basis @ (Vector(p.H.location) + Vector((0, -.36, -.02)))
        k = ease(seg(u, .58, .64))
        SM.location = sp.lerp(bl, k) if u < .70 else (0, 0, -30)
        SM.scale = (max(.01, g * (1 - .6 * seg(u, .64, .70))),) * 3
        dolly(ease(u), (-.65, .95, 1.35), (.65, 1.35, 1.35), (-.15, 6, 1.12), (.45, 6, .98), lerp(23, 25, u), (.05, -.05))
        return {}
    return anim


def s_follow(S, T):
    """Ziad sits on the counter among all the guests, a basket before him with a slit: letters rain into it from above, one lands on the nose of the hen; Ziad catches one, waves with it at us; all animals look up, then at us."""
    P.air("eve54", 1.7)
    shop(2, 8.6, 155)
    h = bench(.05, 6.0, 1.75, .5, .66, 1)
    BK = K.empty("bsk", (.0, 4.75, 0))
    st = K.pbr("h_bsk", (.52, .32, .11), .8, bump=1.2, bscale=26)
    for i in range(9):
        ring(st, BK, (0, 0, .05 + .065 * i), .34 + .014 * i, .038)
    hb(FELT(0), BK, (0, -.42, .34), (.13, .02, .13), bevel=.02)
    ball(IVOR(), BK, (0, -.45, .34), (.06, .015, .075))
    r = random.Random(6)
    LT = []
    for i in range(22):
        e = K.empty("ltr", (0, 0, -30))
        hb(IVOR(), e, (0, 0, 0), (.13, .005, .085), bevel=0)
        K.tube("fld", [(-.12, -.008, .075), (0, -.008, -.01), (.12, -.008, .075)], .005, THR(5), e)
        ball(FELT(i % 8), e, (0, -.012, -.012), (.022, .006, .022))
        LT.append((e, i, r.uniform(-.8, .8), r.uniform(0, 6)))
    z, (b, TH) = ziad(), burghi()
    d, hn, bv, ot, p = Duck(), Hen(), Beaver(), Otter(), Plat()
    L1 = K.empty("lt1", (0, 0, 0))
    hb(IVOR(), L1, (0, 0, 0), (.15, .005, .10), bevel=0)
    K.tube("fld", [(-.14, -.008, .09), (0, -.008, -.01), (.14, -.008, .09)], .006, THR(5), L1)
    ball(FELT(0), L1, (0, -.012, -.012), (.026, .006, .026))
    keylight(1.6, (0, 1.6, 1.8))

    def anim(t, lt, u):
        up = u < .55
        lk = lambda x: (.2 * math.sin(2 * t + x), .8) if up else (0, 0)
        z.location = (.05, 6.75, .0)
        ct = ease(seg(u, .30, .42))
        wv = .10 * math.sin(9 * t) * (u > .5)
        zi(T, t, z, (.30, -.38, 1.02, -.3, .3), (lerp(-.30, -.42, ct) + wv, lerp(-.38, -.30, ct), lerp(1.02, 1.72, ct), lerp(-.3, -1.4, ct), .3), 1, yaw=.05, pitch=-.12 if u < .4 else .02, brows=.8, blink=lt - 2.8)
        hd = z.matrix_basis @ Vector((lerp(-.30, -.42, ct) + wv, -.40, lerp(1.02, 1.86, ct)))
        L1.location = Vector((-.5, 6.2, 4.2)).lerp(hd, seg(u, .12, .40)) if u < .40 else hd
        L1.rotation_euler = (0, .2 * math.sin(7 * t), 0)
        bu(T, t, lt, b, -2.05, 5.45, .45, z=.02, look=lk(0), wide=1.1, brow=.7, tilt=.05 * math.sin(3 * t), arms=(1.6, 1.7), blink=lt - 3.5)
        d.put(t, (-1.05, 5.95, h), .15, 1.15, lk(1), 1.0, lt - 2.5, .4, step=0, flap=.5 * (.4 < u < .5))
        hn.put(t, (1.02, 5.95, h), -.15, 1.25, lk(2), 1.0, lt - 3.2, .4)
        bv.put(t, (1.95, 5.75, .02), -.35, 1.35, lk(3), 1.0, lt - 4.1, .4)
        ot.put(t, (2.65, 6.3, .02), -.35, 1.35, lk(4), 1.0, lt - 3.8, .4)
        p.put(t, (.98, 4.75, .02), -.45, 1.45, lk(5), 1.0, lt - 3.0, .6, tail=.4, pitch=-.55, nod=.35 - .3 * up)
        for e, i, x, a in LT:
            q = (.34 * t + i / 22) % 1
            e.location = (lerp(x * 1.6, x * .25, q) + .12 * math.sin(7 * q + a), 4.75 + .1 * math.sin(a), 4.0 - 3.6 * q)
            e.rotation_euler = (.9 * math.sin(6 * q + a), 1.2 * math.sin(5 * q + 2 * a), .6 * math.sin(4 * q + a))
        dolly(ease(u), (-.65, .55, 1.25), (.45, 1.35, 1.45), (-.05, 6, 1.45), (.05, 6, 1.18), lerp(21, 24, u), (.05, -.05))
        return {}
    return anim


def s_seller(S, T):
    """A knock; the door opens by a hand; night; in it a man in a huge coat; he opens the coat: inside, in rows, hundreds of small bottles and boxes that clink and shine; his eyes go left and right; Burghi bends back."""
    P.air("nite54", 2.0)
    shop(1, 8.8, 156)
    for q in (-1, 1):
        hb(O.WOOD(1), None, (.55 + q * 1.05, 7.9, 1.5), (.13, .30, 1.5), bevel=.03)
    hb(O.WOOD(1), None, (.55, 7.9, 3.08), (1.22, .32, .13), bevel=.02)
    hb(glow("h_ngt", (.035, .10, .085), .8), None, (.55, 8.22, 1.5), (.98, .02, 1.48), bevel=0)
    for i in range(9):
        ball(glow("h_gln", (1, .88, .50), 1.3), None, (-.25 + .20 * i, 8.18, 2.2 + .35 * math.sin(4 * i)), (.018, .01, .018))
    DR = K.empty("dor", (1.48, 7.72, 1.5))
    hb(O.WOOD(2), DR, (-.93, 0, 0), (.92, .04, 1.45), bevel=.02)
    ball(BRAS(), DR, (-1.70, -.08, -.05), (.06,) * 3)
    f = M3.joker(1.25)
    CO_ = []
    r = random.Random(7)
    ct = K.pbr("h_cot", (.17, .115, .045), .95, bump=.8, bscale=40)
    for q in (-1, 1):
        e = K.empty("cot", (q * .20, -.10, 0), f.R)
        K.mesh("cot", [(0, 0, 1.02), (q * .40, 0, .98), (q * .54, 0, .10), (0, 0, .10)], [(0, 1, 2, 3)], ct, e, smooth=False).modifiers.new("s", "SOLIDIFY").thickness = .05
        for i in range(5):
            for j in range(3):
                x, z_ = q * (.08 + .125 * j), .20 + .165 * i
                m = K.pbr("h_pb%d" % ((i + j) % 4), ((.62, .16, .03), (.72, .46, .04), (.05, .30, .24), (.20, .36, .05))[(i + j) % 4], .08, coat=1.)
                V.lathe("pbt", [(0, 0), (.040, 0), (.042, .06), (.018, .085), (.018, .105), (0, .105)], m, e, n=16).location = (x, -.06, z_)
                cyl(O.WOOD(0), e, (x, -.06, z_ + .115), .018, .025, n=12)
        CO_.append((q, e))
    b, TH = burghi()
    GL = [(ball(glow("h_gln", (1, .88, .50), 1.3), None, (0, 0, -30), .03), r.uniform(-.65, .65), r.uniform(.3, 1.2), i) for i in range(8)]
    keylight(1.2, (0, 1.6, 1.8))

    def anim(t, lt, u):
        o = ease(seg(u, .10, .24))
        DR.rotation_euler = (0, 0, 2.0 * o + .02 * math.sin(50 * t) * (u < .07))
        g = ease(seg(u, .22, .44))
        c = Vector((.55, lerp(8.05, 6.15, g), .02 + .03 * abs(math.sin(8 * t)) * (0 < g < 1)))
        f.R.location, f.R.rotation_euler = c, (0, 0, -.10)
        op = ease(seg(u, .50, .62))
        f.pose(t, (.8 * math.sin(3.4 * t) * (u > .4), 0), .9, (-.5, .6)[u > .5], yaw=.25 * math.sin(3.4 * t) * (u > .4), talk=.8 * max(0, math.sin(9 * t)) * (u > .45), blink=lt - 4.4, a=(.24 + .42 * op, -.24, .95), b=(-.24 - .42 * op, -.24, .95))
        for q, e in CO_:
            e.rotation_euler = (0, 0, q * lerp(-2.1, .05, op) + .02 * math.sin(12 * t))
        for s_, x, z_, i in GL:
            k = max(0, math.sin(4 * t + 1.7 * i)) ** 6 * op
            s_.location = c + Vector((x * 1.25, -.30, z_ * 1.2)) if op > .7 else (0, 0, -30)
            s_.scale = (.008 + .035 * k, .01, .008 + .035 * k)
        bk = ease(seg(u, .5, .62))
        bu(T, t, lt, b, -1.15 - .25 * bk, 5.15, 1.0 if u < .12 else .75, z=.02, look=(.8, .2), wide=1.1 + .4 * bk, brow=.8, tilt=.16 * bk + .04 * math.sin(3 * t), arms=(1.4 + .5 * bk, 1.6 + .4 * bk), blink=lt - 3.0)
        dolly(ease(u), (-.95, .85, 1.35), (.55, 1.05, 1.35), (-.25, 6, 1.32), (.25, 6, 1.18), lerp(23, 25, u), (-.05, .05))
        return {}
    return anim


def s_pill(S, T):
    """Close: a tin box springs open, in it rows of pills like buttons; one jumps out, rolls along the edge of the counter, spins like a coin and falls; Ziad's eye behind a lens, huge; he smells it, looks at us; under the lens the pill has a stamp of a star with a tail."""
    P.air("eve54", 1.5)
    shop(2, 9.2, 157)
    h = bench(.05, 5.0, 2.2, .55, .80, 2)
    BX = K.empty("box", (-.62, 4.95, h))
    ti = K.pbr("h_tin", (.62, .25, .070), .3, coat=.8)
    hb(ti, BX, (0, 0, .02), (.42, .28, .02), bevel=.01)
    for q in (-1, 1):
        hb(ti, BX, (q * .41, 0, .10), (.014, .28, .10), bevel=.006)
        hb(ti, BX, (0, q * .27, .10), (.42, .014, .10), bevel=.006)
    LD = K.empty("lid", (0, .28, .20), BX)
    hb(ti, LD, (0, -.28, .012), (.43, .29, .014), bevel=.008)

    def tail_star(par, y, s, m):
        ball(m, par, (s * .30, y, s * -.18), (s * .16, .004, s * .16))
        for k in range(3):
            K.tube("tls", [(s * (.20 - .02 * k), y, s * (-.10 + .07 * k)), (s * -.12, y, s * (.10 + .10 * k)), (s * -.52, y, s * (.26 + .17 * k))], s * .035, m, par, [1.1, .9, .2])
    e = K.empty("lds", (0, -.28, .028), LD)
    e.rotation_euler = (-PI / 2, 0, 0)
    tail_star(e, 0, .40, BRAS())
    pw = K.pbr("h_pil", (.82, .66, .40), .45, coat=.5)
    for i in range(6):
        for j in range(4):
            cyl(pw, BX, (-.32 + .128 * i, -.18 + .12 * j, .075), .052, .05, n=30, bevel=.012)
    PL = K.empty("pil", (0, 0, 0))
    cyl(pw, PL, (0, 0, 0), .13, .07, (PI / 2, 0, 0), n=50, bevel=.02)
    tail_star(PL, -.037, .15, K.pbr("h_pst", (.46, .20, .040), .5))
    LN = CB.lens(None, 2.6)
    z, (b, TH) = ziad(), burghi()
    keylight(1.5, (0, 1.6, 1.7))

    def anim(t, lt, u):
        o = seg(u, .05, .11)
        LD.rotation_euler = (-1.9 * o * (1 + .25 * math.sin(9 * o) * (1 - o)) + .10 * math.sin(30 * t) * math.exp(-20 * max(0, u - .11)) * (o == 1), 0, 0)
        j = seg(u, .12, .24)
        r = ease(seg(u, .24, .48))
        up = ease(seg(u, .56, .68))
        c = Vector((-.30, 4.85, h + .10)).lerp(Vector((-.05, 4.62, h + .13)), j) + Vector((0, 0, .5 * math.sin(PI * j)))
        c = c.lerp(Vector((.62, 4.60, h + .13)), r)
        sp = seg(u, .44, .56)
        c = c.lerp(Vector((.52, 4.72, 1.42)), up)
        PL.location = c if u > .115 else (0, 0, -30)
        PL.rotation_euler = (0, -(.92 / .13) * r + 2 * PI * j, 4 * PI * sp + .10 * math.sin(3 * t) * up)
        PL.scale = (1 + .5 * up,) * 3
        z.location = (.62, 6.05, 0)
        zi(T, t, z, (.34, -.48, 1.42 + .02 * math.sin(3 * t), -.6, .3), (-.24, -.50, lerp(1.05, 1.30, up), -.5, .3), 1, yaw=-.15 + .30 * (u > .84), pitch=.16 - .10 * up, lean=.10, brows=.9, blink=lt - 3.8)
        LN.location = Vector((.52, 4.42, 1.46 + .02 * math.sin(3 * t))) if u > .60 else (0, 0, -30)
        LN.scale = (2.6 * max(.01, ease(seg(u, .60, .70))),) * 3
        bu(T, t, lt, b, -1.65, 5.85, .55, z=.12, look=(.8, -.1), wide=1.3, brow=.8, tilt=.05 * math.sin(3 * t), arms=(1.5, 1.6), blink=lt - 2.4)
        dolly(ease(u), (-.75, 2.05, 1.45), (.35, 2.15, 1.55), (-.40, 6, 1.12), (.42, 6, 1.35), lerp(28, 30, u), (-.05, .05))
        return {}
    return anim


def s_star(S, T):
    """The roof of the shop by night: over the hills of cloth stands the star with the tail, huge, over half the sky, threads of light blowing; Burghi with the telescope the wrong way round, a pill box in his hand; roofs, chimneys; the hills shine in its light; everybody looks up with open mouths."""
    P.air("nite54", 2.0)
    h = patch(-1.6, 158, y=(6, 30), amp=.8, flat=8)
    stars(150, 158, (22, 30))
    CM, TT = _comet(None, 1.9)
    m = K.pbr("h_rof", (.32, .14, .055), .8, bump=.5, bscale=20)
    for i in range(8):
        for j in range(17):
            ball((m, FELT(0), FELT(5))[(i * 3 + j) % 3], None, (-3.9 + .5 * j + .25 * (i % 2), 3.6 + .42 * i, -.32 + .10 * i - .010 * i * i), (.27, .30, .06), (.22, 0, 0))
    hb(FELT(7), None, (-1.95, 6.6, .55), (.30, .28, .62), bevel=.03)
    hb(O.WOOD(2), None, (-1.95, 6.6, 1.20), (.36, .34, .06), bevel=.02)
    for i, (x, y) in enumerate(((-4.4, 13), (3.9, 14), (1.6, 17))):
        z0 = h(x, y)
        hb(FELT((7, 4, 1)[i]), None, (x, y, z0 + .7), (.9, .7, .9), bevel=.04)
        for q in (-1, 1):
            hb(FELT((0, 2, 0)[i]), None, (x + q * .50, y, z0 + 1.95), (.75, .85, .05), (0, q * .75, 0), bevel=.02)
        hb(glow("h_win", (.98, .82, .42), .85), None, (x, y - .72, z0 + .8), (.20, .02, .24), bevel=0)
    b, TH = burghi()
    TS = K.empty("tsc", (0, 0, 0))
    for i in range(3):
        cyl((BRAS(), FELT(0), BRAS())[i], TS, (.20 * i, 0, 0), .05 + .018 * i, .24, (0, PI / 2, 0), n=40)
    p, d = Plat(), Duck()
    LI = K.light("AREA", (4, 14, 8), 900, (1, .78, .42), 4)
    LI.rotation_euler = (-.9, .3, 0)
    keylight(1.2, (0, 1.6, 1.9))

    def anim(t, lt, u):
        CM.location = (lerp(2.5, 3.0, u), 21, lerp(5.3, 5.7, u))
        _blow(TT, t, 4.6)
        k = ease(seg(u, .56, .66))
        bu(T, t, lt, b, -.45, 5.35, .5 - .3 * k, z=.10, look=(.6, .8) if k < .5 else (0, .1), wide=1.35, brow=.9, tilt=-.06 + .05 * math.sin(3 * t), nod=-.12, arms=(1.6 + .6 * k, 2.35), blink=lt - 9)
        TS.location = (.02, 4.85, 1.62) if k < .5 else (.12, 4.80, 1.38)
        TS.rotation_euler = (0, -.50 + .06 * math.sin(2 * t), .35)
        p.put(t, (1.15, 5.15, .02), -.35, 1.55, (.2, .9), 1.1, lt - 3.6, .8, tail=.3, pitch=-.75, nod=.10, open=.9 * (u > .3))
        d.put(t, (2.05, 5.75, .10), -.45, 1.25, (.2, .9), 1.2, lt - 2.9, .8, jaw=.9 * (u > .35), nod=-.25)
        dolly(ease(u), (-.85, .45, 1.25), (.65, .75, 1.65), (-.45, 6, 1.35), (.45, 6, 2.35), lerp(23, 20, u), (-.06, .05))
        return {}
    return anim


def s_shut(S, T):
    """The last picture: windows all round, through each the yellow light of the star; Ziad and Burghi race: shutter, shutter, curtain, shutter, each slam makes the room darker; the platypus pulls the hat over his eyes; the last window is stuck; Burghi leans against it with his whole body; it closes; dark; only the keyhole glows, and in the dark their eyes."""
    P.air("nite54", 1.5)
    hb(K.pbr("h_flr", (.24, .125, .048), .45, bump=.3, bscale=9, coat=.35, col2=(.31, .17, .065), cscale=1.4), None, (0, 5, -.06), (9, 5, .05), bevel=0)
    wm = FELT(6)                                                     # the wall has four real holes: the comet passes outside
    hb(wm, None, (0, 8.1, .415), (9, .06, .515), bevel=0)
    hb(wm, None, (0, 8.1, 3.735), (9, .06, 1.165), bevel=0)
    for x0, x1 in ((-9, -3.62), (-2.38, -1.67), (-.43, .33), (1.57, 2.33), (3.57, 9)):
        hb(wm, None, ((x0 + x1) / 2, 8.1, 1.75), ((x1 - x0) / 2, .06, .82), bevel=0)
    hb(O.WOOD(1), None, (0, 8.0, .14), (9, .06, .16), bevel=.02)
    sky = glow("h_ngt", (.045, .13, .105), .9)
    WD = []
    for i, x in enumerate((-3.0, -1.05, .95, 2.95)):
        hb(sky, None, (x, 9.3, 1.75), (.97, .01, 1.3), bevel=0)
        for q in (-1, 1):
            hb(O.WOOD(1), None, (x + q * .66, 7.96, 1.75), (.055, .07, .90), bevel=.015)
            hb(O.WOOD(1), None, (x, 7.96, 1.75 + q * .86), (.71, .07, .055), bevel=.015)
        LV = []
        for q in (-1, 1):
            e = K.empty("sht", (x + q * .62, 7.88, 1.75))
            hb(FELT((0, 1, 2, 7)[i]), e, (-q * .31, 0, 0), (.305, .022, .80), bevel=.012)
            for k in range(7):
                hb(O.WOOD(0), e, (-q * .31, -.03, -.62 + .205 * k), (.24, .008, .045), (.4, 0, 0), bevel=.005)
            LV.append((q, e))
        L_ = K.light("SPOT", (x, 7.7, 2.3), 170, (1, .74, .34), .3)
        L_.rotation_euler = (-.95, 0, 0)
        WD.append((x, LV, L_, i))
    CM, TT = _comet(None, .46)
    b, TH = burghi()
    z = ziad()
    p = Plat()
    HT = K.empty("hht", (0, 0, 0))
    V.lathe("hht", [(0, .21), (.13, .20), (.165, .15), (.17, .03), (.26, .01), (.26, -.012), (.16, .0)], FELT(1), HT, n=60)
    ring(FELT(2), HT, (0, 0, .035), .172, .020)
    KH = [ball(glow("h_gln", (1, .88, .50), 1.3), None, (0, 0, -30), .03) for _ in range(2)]
    KH[1].scale = (.016, .008, .030)
    kl = K.light("AREA", (-1.5, 2.2, 3.6), 60, (1, .86, .62), 2.5)
    kl.rotation_euler = (.75, -.25, 0)
    BG = (.10, .24, .38, .74)

    def anim(t, lt, u):
        dk = 0
        for x, LV, L_, i in WD:
            c = ease(seg(u, BG[i], BG[i] + .07)) if i < 3 else ease(seg(u, .52, .58)) * .55 * (1 - .4 * abs(math.sin(9 * t)) * (u < .74)) if u < .74 else lerp(.5, 1, ease(seg(u, .74, .80)))
            for q, e in LV:
                e.rotation_euler = (0, 0, q * 2.5 * (1 - c))
            L_.data.energy = 170 * (1 - c) ** 1.5
            dk += c / 4
        kl.data.energy = 90 * (1 - .82 * dk ** 2)
        CM.location = (lerp(-2.6, 3.35, u), 8.75, 2.10)
        _blow(TT, t, 2.2)
        st = abs(math.sin(11 * t))
        zx = -3.0 + .85 if u < .18 else lerp(-2.15, .15, ease(seg(u, .20, .34)))
        z.location = (lerp(zx, .75, ease(seg(u, .50, .60))), 6.95 - .9 * ease(seg(u, .50, .60)), .03 * st * (u < .60))
        z.rotation_euler = (0, 0, PI * .85 * (1 - ease(seg(u, .46, .56))))
        cv = ease(seg(u, .84, .90))
        zi(T, t, z, (.36, -.46, 1.45 - .4 * (u > .5), -.6, .3), (-.36, -.46, 1.45 - .4 * (u > .5), -.6, .3), 1, yaw=.55 * (.5 < u < .84), pitch=.0, brows=.9, blink=lt - 9)
        g = ease(seg(u, .26, .38))
        h2 = ease(seg(u, .50, .58))
        bx = lerp(lerp(-1.75, .55, g), 2.55, h2)
        ps = (u > .58) * (u < .80)
        bu(T, t, lt, b, bx + .05 * math.sin(18 * t) * ps, lerp(6.9, 7.15, h2) - 1.2 * cv, lerp(2.6, 1.9, h2) * (1 - cv), z=.02 + .03 * st * (0 < g < 1), look=(0, .1), wide=1.4, brow=.9, tilt=-.18 * ps, arms=(2.0, 2.0) if u < .82 else (1.4, 1.4), blink=lt - 9)
        p.put(t, (-1.15, 4.75, .02), .35, 1.65, (.5 * math.sin(4 * t), .3), 1.1, lt - 9, .8, tail=.5, pitch=-.55, nod=.35)
        w = p.E.matrix_basis @ (Vector(p.H.location) + Vector((0, -.03, .165)))
        dn = ease(seg(u, .62, .70))
        HT.location = w + Vector((0, -.10 * dn, -.10 * dn))
        HT.rotation_euler = (-.10 + .35 * dn, .10, .35)
        HT.scale = (1.42,) * 3
        KH[0].location = (2.95, 7.80, 1.62) if u > .81 else (0, 0, -30)
        KH[0].scale = (.030, .008, .030)
        KH[1].location = (2.95, 7.80, 1.575) if u > .81 else (0, 0, -30)
        dolly(ease(u), (-.95, .85, 1.45), (.75, .65, 1.45), (-1.05, 6, 1.35), (.95, 6, 1.28), lerp(22, 21, u), (.06, -.05))
        return {}
    return anim
