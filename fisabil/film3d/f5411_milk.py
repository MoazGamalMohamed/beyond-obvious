"""FILM 54, scene 11: milk without a bottle

Lines: 0 Z then out comes a little one, the size of a bean! | 1 B and what does it eat? give me the bottle! | 2 Z no need of a bottle! its mother sweats milk! | 3 B sweats milk?! I sweat oil! | 4 Z it comes out of her skin, and the little one licks it from her fur! | 5 B and a cow came, and with her a bucket! | 6 Z tell her this milk is not hers! | 7 B she says: I want to learn the way! | 8 Z egg and milk together! he can make a cake alone!"""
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
SOURCES = [(0, 0, "BBC Science Focus"), (2, 2, "Wikipedia"), (4, 4, "BBC Science Focus")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_bean)), dict(t0=w(1) - .3, f=live(s_bottles)), dict(t0=w(2) - .3, f=live(s_sun)), dict(t0=w(3) - .3, f=live(s_oil)),
            dict(t0=w(4) - .3, f=live(s_dew)), dict(t0=w(5) - .3, f=live(s_cow)), dict(t0=w(6) - .3, f=live(s_referee)), dict(t0=w(7) - .3, f=live(s_school)),
            dict(t0=w(8) - .3, f=live(s_cake))]


def MILK():
    return K.pbr("h_mlk", (.86, .76, .56), .15, coat=1., sss=.25)


def _bottle(par=None, s=1.):
    """A round bottle for a small child: glass, milk, a cork with a felt cap."""
    E = K.empty("bot", (0, 0, 0), par)
    E.scale = (s,) * 3
    V.lathe("bot", [(0, .01), (.13, .01), (.15, .04), (.15, .20), (.12, .27), (.075, .30), (.075, .33)], K.pbr("h_bg2", (.60, .72, .44), .05, coat=1., alpha=.35), E, n=40)
    cyl(MILK(), E, (0, 0, .11), .135, .19, n=40)
    V.lathe("btc", [(.095, .32), (.10, .36), (.06, .39), (.035, .42), (0, .43)], K.pbr("h_rub", (.62, .34, .12), .5, coat=.3), E, n=30)
    for i in range(3):
        hb(INK(), E, (.02, -.150, .08 + .05 * i), (.035, .004, .005), bevel=0)
    return E


def _fur(n, x, y, z, h_, m, seed=1, w=.012, lean=.3):
    """n hairs with their feet in the boxes x, y at height z (a function): one mesh."""
    r = random.Random(seed)
    V_, F_ = [], []
    for i in range(n):
        a, b = r.uniform(*x), r.uniform(*y)
        c = z(a, b)
        L_, d = h_ * r.uniform(.7, 1.25), lean * r.uniform(.4, 1.3)
        k = len(V_)
        dy = r.uniform(-.3, .3) * lean
        for q, s in ((0, 1), (.35, .85), (.7, .55), (1, .08)):
            cx, cy, cz = a + d * L_ * q * q, b + dy * L_ * q * q, c + L_ * q * (1 - .15 * q)
            V_ += [(cx - w * s, cy, cz), (cx + w * s, cy - w * .6 * s, cz)]
        F_ += [(k + 2 * j, k + 2 * j + 1, k + 2 * j + 3, k + 2 * j + 2) for j in range(3)]
    return K.mesh("fur", V_, F_, m, None)


def s_bean(S, T):
    """Close by: the soft egg wobbles, tears open like a paper bag with a small pop; out of a green pod beside it rolls a bean; the little one tumbles out and rolls to the bean: exactly the same size; Ziad's huge face appears behind the two and whispers."""
    P.air("eve54", 1.7)
    shop(2, 9.6, 111)
    hb(FELT(6), None, (0, 5.0, .30), (6, 1.9, .30), bevel=.05)
    stitches([[(-3.5 + .1 * i, 3.6, .605) for i in range(70)]], THR(4), .12, .08, .02, .014)
    E = K.empty("egh", (-.55, 5.0, .62))
    ew = K.pbr("h_egg", (.78, .62, .40), .6, coat=.25, bump=.3, bscale=30, sss=.12)
    BO = V.lathe("ebo", [(0, 0), (.20, .03), (.33, .16), (.36, .34), (.345, .34), (.31, .17), (.19, .05), (0, .02)], ew, E, n=60)
    for v in BO.data.vertices:
        if v.co.z > .30:
            a = math.atan2(v.co.y, v.co.x)
            v.co.z += .045 * math.sin(7 * a) + .03 * math.sin(11 * a)
    TP = K.empty("etp", (0, .10, .34), E)
    V.lathe("etp", [(.355, 0), (.33, .20), (.22, .38), (.10, .45), (0, .465)], ew, TP, n=60).location = (0, -.10, -.0)
    BB, bt = baby(None, 1.35)
    PO = K.empty("pod", (1.35, 5.1, .66))
    gp = K.pbr("h_pod", (.16, .34, .045), .5, coat=.5, bump=.3, bscale=20)
    for q in (-1, 1):
        o = V.lathe("pod", [(0, -.75), (.06, -.70), (.17, -.45), (.20, 0), (.17, .45), (.06, .70), (0, .75)], gp, PO, n=30)
        o.rotation_euler, o.scale, o.location = (0, PI / 2, 0), (1, .32, 1), (0, q * .11 + .05, .02 + .10 * (q > 0))
    bn = K.pbr("h_ben", (.50, .13, .045), .25, coat=1.)

    def bean():
        e = K.empty("ben", (0, 0, 0))
        K.tube("ben", [(-.17, 0, .03), (-.09, 0, -.015), (0, 0, -.03), (.09, 0, -.015), (.17, 0, .03)], .115, bn, e, [.75, 1.05, 1.0, 1.05, .75])
        for q in (-1, 1):
            ball(bn, e, (q * .185, 0, .035), (.075, .087, .085))
        ball(IVOR(), e, (0, -.095, .04), (.045, .02, .018))
        return e
    BN = [bean() for _ in range(4)]
    z = ziad()
    z.scale = (2.6,) * 3
    keylight(1.4, (0, 1.6, 1.9))

    def anim(t, lt, u):
        wb = .05 * math.sin(17 * t) * seg(u, .02, .2) * (1 - seg(u, .26, .30))
        E.rotation_euler = (0, wb, 0)
        op = ease(seg(u, .27, .34))
        TP.rotation_euler = (-2.35 * op, .15 * op, 0)
        TP.location = (0, .10 + .30 * op, .34 - .08 * op)
        o = seg(u, .33, .44)
        r = ease(seg(u, .46, .70))
        c = Vector((-.55, 5.0, .75)).lerp(Vector((-.50, 4.45, .62)), o) + Vector((0, 0, .75 * math.sin(PI * min(1, .15 + .85 * o)) if o < 1 else 0))
        c = c.lerp(Vector((.22, 4.42, .62)), r)
        BB.location = c if u > .27 else (0, 0, -30)
        BB.rotation_euler = (2 * PI * o * (o < 1), 2 * PI * r * (r < 1), .15 * math.sin(3 * t) * (r == 1))
        bt.rotation_euler = (0, 0, .5 * math.sin(9 * t))
        BB.location.z += .13 * (abs(math.sin(2 * PI * r))) if 0 < r < 1 else 0
        for i, e in enumerate(BN):
            if i < 3:
                e.location, e.rotation_euler = (1.02 + .33 * i, 5.05, .74), (.3, .1, 0)
            else:
                q = ease(seg(u, .10, .42))
                e.location = Vector((1.0, 4.85, .74)).lerp(Vector((.72, 4.42, .73)), q)
                e.rotation_euler = (0, -2 * PI * q, .1)
        g = ease(seg(u, .60, .80))
        z.location = (.35, 7.3, lerp(-4.4, -2.25, g))
        zi(T, t, z, (.30, -.19, .98, 1.05, .35), (-.30, -.19, .98, 1.05, .35), 1, yaw=-.05 + .08 * math.sin(2 * t), pitch=.18, brows=.7, blink=lt - 4.2)
        dolly(ease(u), (-.75, 1.35, 1.25), (.55, 1.25, 1.55), (-.45, 6, .92), (.25, 6, 1.08), lerp(28, 26, u), (-.05, .05))
        return {}
    return anim


def s_bottles(S, T):
    """Burghi as a nurse in a storm: he pulls a cart with bottles from tiny to the size of a barrel; he tests one on his wheel, shakes one like a cocktail; the last one is so big that he rides on it; the little one on the table looks at the sky and yawns."""
    P.air("shop54", 1.8)
    shop(4, 8.7, 112)
    h = bench(1.35, 5.9, .75, .45, .72, 4)
    cu = cushion(None, (1.35, 5.75, h), .85, 3, 0)
    BB, bt = baby(None, 1.35)
    CA = K.empty("crt", (0, 0, 0))
    hb(O.WOOD(1), CA, (0, 0, .30), (.85, .34, .035), bevel=.01)
    WH = []
    for x in (-.6, .6):
        for y in (-.36, .36):
            e = K.empty("whl", (x, y, .16), CA)
            ring(O.WOOD(2), e, (0, 0, 0), .13, .028, (PI / 2, 0, 0))
            hb(O.WOOD(0), e, (0, 0, 0), (.12, .012, .014), bevel=0)
            hb(O.WOOD(0), e, (0, 0, 0), (.014, .012, .12), bevel=0)
            WH.append(e)
    K.tube("shf", [(-.85, 0, .30), (-1.20, 0, .50), (-1.42, 0, .85)], .022, O.WOOD(0), CA)
    BS = []
    for i, s in enumerate((.42, .62, .85, 1.15)):
        e = _bottle(CA, s)
        e.location = (-.62 + .36 * i + .06 * i * i * .5, (-.05, .10, -.05, .04)[i], .335)
        BS.append((e, i))
    BG = _bottle(None, 2.9)
    SH = _bottle(None, .75)
    b, TH = burghi()
    DR = [(ball(MILK(), None, (0, 0, -30), .03), i) for i in range(10)]
    keylight(1.4, (0, 1.6, 1.8))

    def anim(t, lt, u):
        g = ease(seg(u, .0, .34))
        x = lerp(-3.4, -.35, g)
        CA.location = (x, 4.75, .02)
        for e in WH:
            e.rotation_euler = (0, x / .14, 0)
        for e, i in BS:
            e.rotation_euler = (.05 * math.sin(9 * t + i), .07 * math.sin(11 * t + 2 * i) * (0 < g < 1), 0)
        BB.location, BB.rotation_euler = (1.35, 5.62, h + .30), (.04 * math.sin(2.5 * t) - .25 * math.sin(PI * seg(u, .55, .75)), 0, .3 * math.sin(1.1 * t))
        bt.rotation_euler = (0, 0, .4 * math.sin(6 * t))
        sk = seg(u, .36, .40) * (1 - seg(u, .60, .63))
        rd = ease(seg(u, .66, .92))
        if u < .64:
            bx, bz, rot = x - 1.05, .02, .75
            bu(T, t, lt, b, bx, 5.25, rot, z=bz, look=(.7, .1), wide=1.2, brow=-.3, tilt=.07 * math.sin(6 * t), arms=(1.5 + .9 * sk + .5 * sk * math.sin(26 * t), 1.6 + .9 * sk + .5 * sk * math.sin(26 * t + 1)), blink=lt - 2.0)
            SH.location = (bx + .28, 4.72, 1.42 + .10 * math.sin(26 * t)) if sk > .2 else (0, 0, -30)
            SH.rotation_euler = (0, .9 + .5 * math.sin(26 * t), 0)
            BG.location = (0, 0, -30)
        else:
            bx = lerp(-3.9, -.55, rd)
            BG.location = (bx, 4.05, .47)
            BG.rotation_euler = (0, PI / 2, 0)
            SH.location = (0, 0, -30)
            CA.location = (.55, 6.6, .02)
            bu(T, t, lt, b, bx + .55, 4.05, .55, z=.92 + .03 * math.sin(12 * t), look=(.6, .1), wide=1.3, brow=.6, tilt=.12 * math.sin(7 * t), arms=(2.2 + .2 * math.sin(9 * t), 2.3), blink=lt - 9)
        for o, i in DR:
            q = (3.1 * t + i / 10) % 1
            a = 2 * PI * i / 10
            o.location = Vector((b.location.x + .28, 4.70, 1.75)) + Vector((math.cos(a) * .5 * q, -.1, .45 * q - .9 * q * q + .2 * math.sin(a))) if sk > .5 else (0, 0, -30)
            o.scale = (.024, .024, .028)
        dolly(ease(u), (.45, .75, 1.25), (-.25, .65, 1.45), (.05, 6, 1.02), (.05, 6, 1.15), lerp(23, 22, u), (.05, -.05))
        return {}
    return anim


def s_sun(S, T):
    """A deck chair of striped cloth on a felt meadow under a button sun; the mother lies there with a fan; on the fur of her belly pearls of milk stand like dew; Ziad takes the bottle softly out of Burghi's hand."""
    P.air("day54", 1.9)
    h = patch(-.05, 113, amp=.4, flat=10)
    button(None, (3.4, 24, 6.3), 1.25, 1)
    tree((-4.6, 11.5, 0), 1.5, 2)
    DC = K.empty("dck", (.95, 5.6, 0), None)
    DC.rotation_euler = (0, 0, -.35)
    for q in (-1, 1):
        for a, c in (((0, -.75, .05), (0, .55, 1.15)), ((0, .45, .05), (0, -.55, .55))):
            K.tube("dck", [(q * .50, a[1], a[2]), (q * .50, c[1], c[2])], .032, O.WOOD(1), DC)
    for j in range(9):
        x = -.44 + .11 * j
        K.mesh("dcl", [(x + sx, -.55 + .125 * i, .52 - .16 * math.sin(PI * i / 8) + .075 * i) for i in range(9) for sx in (-.056, .056)], OK.grid(2, 9), FELT((1, 4)[j % 2]), DC).modifiers.new("s", "SOLIDIFY").thickness = .02
    m = Plat(DC)
    PE = []
    r = random.Random(4)
    for i in range(14):
        PE.append((ball(MILK(), DC, (0, 0, 0), .02), r.uniform(-.17, .17), r.uniform(-.10, .24), r.uniform(0, .6)))
    FN = K.empty("fan", (0, 0, 0))
    for i in range(7):
        a = -.9 + .3 * i
        K.mesh("fan", [(0, 0, 0), (.30 * math.sin(a - .14), 0, .30 * math.cos(a - .14)), (.33 * math.sin(a), -.015, .33 * math.cos(a)), (.30 * math.sin(a + .14), 0, .30 * math.cos(a + .14))], [(0, 1, 2, 3)], FELT((0, 1)[i % 2]), FN, smooth=False).modifiers.new("s", "SOLIDIFY").thickness = .008
    z, (b, TH) = ziad(), burghi()
    BT = _bottle(None, .85)
    keylight(1.5, (0, 1.6, 1.9))

    def anim(t, lt, u):
        br = .012 * math.sin(2.1 * t)
        m.put(t, (0, .02, .66 + br), 0, 1.75, (-.3, .2), .5, lt - 3.6, .5, tail=.1, pitch=-1.05, nod=.85)
        for o, x, y, d in PE:
            q = min(1, max(0, (u - .25 - .5 * d) * 5))
            s = .034 * q * (1 + .08 * math.sin(5 * t + 9 * x)) + 1e-4
            o.location = (x * 1.35, -.28 + y * .9, .93 + br + y * 1.15 - .8 * x * x)
            o.scale = (s, s, s)
        FN.location, FN.rotation_euler = (1.72, 5.05, 1.05), (0, .3 + .35 * math.sin(6 * t), 0)
        gv = ease(seg(u, .10, .26))
        z.location = (-.62, 5.35, 0)
        zi(T, t, z, (.30, -.38, 1.05 + .12 * (u > .5), -.6, .3), (lerp(-.42, -.14, gv), -.46, 1.12, -.6, .3), 1, yaw=lerp(-.6, .55, ease(seg(u, .34, .46))), pitch=.05, brows=.6, blink=lt - 2.8)
        bu(T, t, lt, b, -1.95, 5.35, .65, z=.02, look=(.8, .1) if u < .45 else (.9, -.1), wide=1.0 + .5 * (u > .5), brow=.3 + .6 * (u > .5), tilt=.05 * math.sin(3 * t), arms=(1.85 if u < .28 else 1.5, 1.6), blink=lt - 3.3)
        p0 = Vector((-1.42, 5.0, .98)).lerp(Vector((-.76, 4.86, .92)), gv)
        BT.location = p0
        BT.rotation_euler = (0, .10 * math.sin(3 * t), 0)
        dolly(ease(u), (-1.05, 1.15, 1.35), (.95, 1.75, 1.45), (-.65, 6, 1.08), (.62, 6, .98), lerp(24, 28, u), (-.05, .05))
        return {}
    return anim


def s_oil(S, T):
    """Burghi exercises on a big rolling spool: thread flies, he sweats dark golden oil, it runs down his ball of a belly and drips into a puddle; the duck comes, slides through it on her behind, right through the picture; he wipes his brow with a cloth and wrings it: a jet."""
    P.air("shop54", 1.8)
    shop(0, 8.7, 114)
    sp = spool(None, (.35, 5.6, .60), 1.15, 0, (0, PI / 2, 0))
    for q in (-1, 1):
        hb(O.WOOD(1), None, (.35 + q * .72, 5.6, .30), (.07, .42, .30), bevel=.03)
    b, TH = burghi()
    oi = K.pbr("h_oil", (.42, .22, .025), .08, coat=1.)
    DR = [(ball(oi, None, (0, 0, -30), .03), i) for i in range(30)]
    PD = K.mesh("pud", [(0, 0, 0)] + [((1 + .13 * math.sin(3 * a) + .07 * math.sin(7 * a)) * math.cos(a), (1 + .13 * math.sin(3 * a) + .07 * math.sin(7 * a)) * math.sin(a), 0) for a in np.linspace(0, 2 * PI, 60)[:-1]], [(0, i, i % 59 + 1) for i in range(1, 60)], oi, None)
    d = Duck()
    CL = K.empty("clo", (0, 0, 0))
    K.tube("clo", [(-.25 + .1 * i, 0, 0) for i in range(6)], .045, FELT(4), CL, [.8, 1, .8, .8, 1, .8])
    ST = [(K.tube("fly", [(0, 0, .1 * j) for j in range(6)], .010, THR(0), None), i) for i in range(4)]
    keylight(1.4, (0, 1.6, 1.8))

    def anim(t, lt, u):
        rn = 1 - ease(seg(u, .66, .76))
        sp.rotation_euler = (6.5 * t if rn > 0 else 0, PI / 2, 0)
        bo = .04 * abs(math.sin(11 * t)) * rn
        bu(T, t, lt, b, .35 + .10 * math.sin(2 * t) * rn, 5.55, -.25, z=1.16 + bo, look=(-.4, -.2) if u < .66 else (0, .1), wide=1.1 + .3 * rn, brow=.5 + .3 * math.sin(3 * t), tilt=.10 * math.sin(5.5 * t) * rn, nod=.05, arms=(1.6 + .6 * math.sin(11 * t) * rn, 1.6 - .6 * math.sin(11 * t) * rn) if rn > .3 else (1.75, 1.75), blink=lt - 9)
        for o, i in DR:
            q = (1.3 * t + i / 30 * 3) % 1
            a = -PI / 2 + (-1.2 + 2.4 * ((7 * i) % 30) / 30)
            rr = .30 + .10 * q
            top = 1.95 + bo
            if i % 3 == 0:
                o.location = (.35 + math.cos(a) * (.55 + .5 * q), 5.45 + math.sin(a) * .3, top + .35 + .5 * q - 1.6 * q * q)
            else:
                o.location = (.35 + math.cos(a) * rr, 5.5 + math.sin(a) * rr, lerp(1.75, .06, q * q))
            o.scale = (.026, .026, .040) if u > .05 else (1e-4,) * 3
        s = .25 + .85 * ease(seg(u, .05, .7))
        PD.location, PD.scale = (.2, 4.75, .008), (1.15 * s, .40 * s, 1)
        g = seg(u, .42, .62)
        d.put(t, (lerp(-3.6, 3.6, g), 4.70, .0 - .10 * (g > 0)), PI / 2 - .25 + (2 * PI * 1.0 * g if .35 < g else 0), 1.35, (.0, .3), 1.3, 9, .9, jaw=.8, flap=1.2, step=0)
        wr = seg(u, .76, .84)
        CL.location = (.35, 4.98, 1.62) if u > .74 else (0, 0, -30)
        CL.rotation_euler = (3.0 * wr, 0, .1 * math.sin(20 * t) * wr)
        for o, i in ST:
            A.pts(o, [Vector((.35 + (-.5 + .33 * i) - .05 * j * (i - 1.5), 5.3 - .22 * j, 1.05 + .10 * j - .035 * j * j + .10 * math.sin(14 * t + j + i))) for j in range(6)] if rn > .5 else [Vector((0, 0, -30 - .01 * j)) for j in range(6)])
        dolly(ease(u), (-.75, .85, 1.05), (.65, 1.35, 1.55), (-.05, 6, 1.32), (.30, 6, 1.48), lerp(23, 26, u), (-.05, .05))
        return {}
    return anim


def s_dew(S, T):
    """A forest of brown hair in warm light, seen from the height of a grain of rice; out of the ground between the hairs well pearls of milk; they climb the hairs like dew and run together; the little one, as large as a hill now, comes on its belly and licks them, one after the other, blind and content; Ziad, tiny, on a leaf, catches a drop with a spoon."""
    P.air("eve54", 1.7)

    def gz(x, y):
        return .10 * math.sin(.8 * x + .4) + .12 * math.sin(.5 * y) + .05 * y * .3
    n = 46
    X_, Y_ = np.meshgrid(np.linspace(-7, 7, n), np.linspace(.6, 15, n))
    K.mesh("skn", [(float(a), float(b_), gz(a, b_)) for a, b_ in zip(X_.ravel(), Y_.ravel())], OK.grid(n, n), K.pbr("h_skn", (.42, .24, .115), .7, bump=.4, bscale=14, sss=.15), None)
    mf = K.pbr("h_hai", (.20, .092, .034), .55, coat=.4, col2=(.30, .15, .055), cscale=1.5)
    _fur(900, (-6, 6), (7.2, 14), gz, 1.9, mf, 1, .035, .25)
    _fur(150, (-4.5, -1.9), (4.4, 7.2), gz, 1.5, mf, 2, .032, .25)
    _fur(110, (2.7, 5.0), (4.4, 7.2), gz, 1.5, mf, 3, .032, -.25)
    _fur(46, (-1.9, 2.7), (6.3, 7.2), gz, 1.2, mf, 4, .030, .25)
    BB, bt = baby(None, 5.2)
    TO = K.tube("ton", [(0, 0, 0), (0, -.2, 0), (0, -.4, 0)], .10, K.pbr("h_ton", (.56, .17, .085), .4, coat=.8), None, [1, 1.1, .8])
    r = random.Random(6)
    PE = [(ball(MILK(), None, (0, 0, -30), .1), -2.0 + .52 * i, 4.05 + .35 * (i % 3) + r.uniform(-.1, .1), i) for i in range(10)]
    HD = [(ball(MILK(), None, (0, 0, -30), .1), r.uniform(-3.2, 4.0), r.uniform(6.5, 8.0), r.uniform(0, 1)) for i in range(26)]
    z = ziad()
    z.scale = (.62,) * 3
    LF = K.mesh("lef", [(0, -.55, .06), (.28, -.2, .0), (.30, .2, .0), (0, .55, .10), (-.30, .2, .0), (-.28, -.2, .0)], [(0, 1, 2, 3, 4, 5)], FELT(6), None, smooth=False)
    LF.modifiers.new("s", "SOLIDIFY").thickness = .03
    SPO = K.empty("spo", (0, 0, 0))
    ball(STEEL(), SPO, (0, 0, 0), (.11, .15, .04))
    K.tube("spo", [(0, .13, 0), (0, .35, .03), (0, .62, .05)], .02, STEEL(), SPO)
    keylight(1.5, (0, 1.6, 2.0))

    def anim(t, lt, u):
        g = seg(u, .14, .95)
        bx = lerp(-3.4, 1.35, g)
        cy = 5.55
        lk = .5 + .5 * math.sin(6 * t)
        BB.location = (bx, cy, gz(bx, cy) - .18 + .05 * abs(math.sin(3 * t)))
        BB.rotation_euler = (.06 * lk, 0, .55 + .10 * math.sin(3 * t))
        bt.rotation_euler = (0, 0, .5 * math.sin(6 * t))
        hd = BB.matrix_basis @ Vector((0, -.235, .085))
        d = (BB.matrix_basis.to_3x3() @ Vector((0, -1, 0))).normalized()
        A.pts(TO, [hd, hd + d * (.12 + .22 * lk) + Vector((0, 0, -.06)), hd + d * (.22 + .48 * lk) + Vector((0, 0, -.28 * lk))])
        for o, x, y, i in PE:
            q = ease(min(1, max(0, (u - .02 - .035 * i) * 6)))
            eaten = seg(bx + .75, x - .15, x + .1)
            s = .17 * q * (1 - eaten) * (1 + .05 * math.sin(5 * t + i)) + 1e-4
            o.location, o.scale = (x, y, gz(x, y) + s * .75), (s, s, s * .95)
        for o, x, y, d_ in HD:
            q = (.22 * t + d_) % 1
            s = .085 * math.sin(PI * min(1, q * 1.4)) if q < .71 else 1e-4
            o.location, o.scale = (x + .05 * q, y - .15, gz(x, y) + .15 + 1.0 * q), (s + 1e-4,) * 3
        z.location = (2.25, 4.25, gz(2.25, 4.25) + .07)
        LF.location = (2.25, 4.22, gz(2.25, 4.25) + .02)
        zi(T, t, z, (.30, -.19, .98, 1.05, .35), (-.22, -.42, 1.12 + .03 * math.sin(3 * t), -.6, .3), 1, yaw=-.45, pitch=-.12, brows=.8, blink=lt - 3.0)
        SPO.location, SPO.rotation_euler = Vector(z.location) + Vector((-.30, -.42, .74 + .02 * math.sin(3 * t))), (0, 0, -.7)
        dolly(ease(u), (-1.05, .85, 1.05), (.85, 1.15, 1.35), (-.65, 6, 1.05), (.65, 6, .98), 24, (-.05, .05))
        return {}
    return anim


def s_cow(S, T):
    """The shop door again: a bell rings, but not the one of the shop: a cow pushes in, she fits only just, the frame creaks; a bucket in her mouth, a small bow on one horn; she puts the bucket down and looks at us."""
    P.air("shop54", 1.8)
    shop(2, 8.8, 116)
    for q in (-1, 1):
        o = hb(O.WOOD(1), None, (.55 + q * .92, 7.9, 1.35), (.12, .30, 1.35), bevel=.03)
        if q < 0:
            FL = o
        else:
            FR_ = o
    hb(O.WOOD(1), None, (.55, 7.9, 2.78), (1.12, .32, .13), bevel=.02)
    hb(glow("h_dor", (1, .66, .28), .8), None, (.55, 8.22, 1.35), (.86, .02, 1.33), bevel=0)
    CW, hh, jw, pu = L.cow((0, 0, 0), 0, 1.35)
    for q in (-1, 1):
        ball(FELT(0), hh, (.17 + q * .05, .0, .36), (.055, .025, .040), (0, q * .3, 0))
    BK = K.empty("bkt", (0, 0, 0))
    V.lathe("bkt", [(0, .02), (.17, .02), (.23, .34), (.25, .34), (.25, .37), (.21, .37), (.16, .05), (0, .05)], STEEL(), BK, n=50)
    K.tube("bkh", [(.23 * math.cos(a), 0, .34 + .22 * math.sin(a)) for a in np.linspace(0, PI, 11)], .012, BRAS(), BK)
    SB = K.empty("sbl", (.55, 7.45, 3.02))
    V.lathe("sbl", [(.13, 0), (.11, .02), (.08, .12), (.03, .17), (0, .17)], BRAS(), SB, n=40)
    b, TH = burghi()
    p = Plat()
    PF = Puff(12, (.44, .36, .22), .4, 116)
    keylight(1.4, (0, 1.6, 1.8))

    def anim(t, lt, u):
        g = seg(u, .06, .62)
        st = g * 5
        k = abs(math.sin(PI * st)) if 0 < g < 1 else 0
        y = lerp(8.9, 5.75, ease(g))
        sq = math.exp(-((y - 7.6) / .5) ** 2)
        CW.location = (.55, y, .03 * k)
        CW.rotation_euler = (0, .05 * math.sin(PI * st) * (0 < g < 1) + .10 * sq * math.sin(20 * t), 0)
        for q, o in ((-1, FL), (1, FR_)):
            o.location.x = .55 + q * (.92 + .12 * sq)
            o.rotation_euler = (0, q * .05 * sq, 0)
        pd = ease(seg(u, .66, .76))
        hh.rotation_euler = (.10 * math.sin(4 * t) * (g < 1) + .55 * math.sin(PI * seg(u, .64, .80)), 0, .10 * math.sin(1.6 * t))
        jw.location.z = -.12 - .03 * (u < .72) - .035 * abs(math.sin(6 * t)) * (u > .82)
        for q, o in zip((-1, 1), pu):
            o.location.x = q * .105 + (-.02 if u < .85 else .0)
        m_ = CW.matrix_basis @ (Matrix.Translation(hh.location) @ hh.rotation_euler.to_matrix().to_4x4()) @ Vector((0, -.32, -.18))
        BK.location = Vector((m_.x, m_.y - .02, m_.z - .56)).lerp(Vector((.42, 4.55, .02)), pd)
        BK.rotation_euler = (.12 * math.sin(5 * t) * (1 - pd), 0, 0)
        SB.rotation_euler = (0, .5 * math.sin(18 * t) * math.exp(-3 * max(0, u - .30)) * (u > .28), 0)
        PF.put(seg(u, .24, .5), (.55, 7.3, .2), .5)
        bu(T, t, lt, b, -1.45, 5.35, .6 + .2 * (u > .6), z=.02, look=(.7, .3), wide=1.2 + .3 * (u > .25), brow=.8, tilt=.05 * math.sin(3 * t), arms=(1.4, 1.75 + .1 * math.sin(6 * t)), blink=lt - 2.5)
        p.put(t, (1.75, 4.95, .02), -.45 - .9 * (u > .30), 1.45, (-.5, .8), 1.1, lt - 3.0, .8, tail=.3, nod=-.35)
        dolly(ease(u), (-.75, .75, .95), (.75, .95, 1.35), (.0, 6, 1.25), (.30, 6, 1.08), lerp(24, 22, u), (-.05, .05))
        return {}
    return anim


def s_referee(S, T):
    """A tug of war for a jug: the cow at one side, the platypus at the other, a rope of wool with a button in the middle; Ziad as referee with a whistle and a line of chalk; the cow leans back, the platypus is dragged over the floor on his belly; Ziad cuts in: a card of felt: yellow."""
    P.air("day54", 1.8)
    h = patch(-.05, 117, amp=.42, flat=10)
    button(None, (-4.2, 24, 6.2), 1.15, 1)
    tree((4.8, 11.5, 0), 1.5, 3)
    CW, hh, jw, pu = L.cow((0, 0, 0), 0, 1.05)
    p = Plat()
    n = 15
    RP = K.tube("rop", [(0, 0, .1 * i) for i in range(n)], .028, THR(4), None)
    BU = button(None, (0, 0, 0), .13, 0)
    hb(IVOR(), None, (.15, 4.75, .035), (.03, .9, .006), bevel=0)
    JG = K.empty("jug", (.15, 5.95, .0))
    V.lathe("jug", [(0, .02), (.20, .02), (.27, .14), (.27, .30), (.15, .48), (.14, .58), (.18, .64), (.165, .64), (.12, .58), (.13, .48), (.24, .30), (.24, .15), (0, .05)], K.pbr("h_jug", (.62, .25, .070), .4, coat=.8), JG, n=60)
    cyl(MILK(), JG, (0, 0, .50), .13, .02, n=40)
    K.tube("jgh", [(.14, 0, .56), (.32, 0, .52), (.34, 0, .32), (.26, 0, .24)], .026, K.pbr("h_jug", (.62, .25, .070), .4, coat=.8), JG)
    z = ziad()
    WS = K.empty("whs", (0, 0, 0))
    cyl(BRAS(), WS, (0, 0, 0), .045, .05, (0, PI / 2, 0), n=24)
    hb(BRAS(), WS, (0, .05, .03), (.02, .05, .014), bevel=.005)
    CD = hb(FELT(1), None, (0, 0, 0), (.10, .008, .14), bevel=.01)
    PF = Puff(12, (.40, .36, .20), .35, 117)
    keylight(1.5, (0, 1.6, 1.9))

    def anim(t, lt, u):
        a = .16 * math.sin(4.5 * t) + .20 * seg(u, .1, .55)
        stp = seg(u, .60, .66)
        a = a * (1 - stp) + .1 * stp
        CW.location, CW.rotation_euler = (-1.95 - a * 1.2, 5.25, .0), (0, .10 * (1 - stp), PI / 2 * .82)
        hh.rotation_euler = (-.15 - .1 * math.sin(4.5 * t) * (1 - stp), 0, .0)
        jw.location.z = -.13
        for o, q in zip(pu, (-1, 1)):
            o.location.x = q * .105 + .015
        p.put(t, (2.05 - a * 1.6, 5.05, .02 + .02 * abs(math.sin(9 * t)) * (1 - stp)), -PI / 2 * .85, 1.55, (.2, -.1), 1.2, lt - 5.0, -.8 + 1.3 * stp, tail=.6, swim=1.0 * (1 - stp), nod=-.1)
        pa = CW.matrix_basis @ (Vector(hh.location) + Vector((0, -.34, -.14)))
        pb = p.E.matrix_basis @ Vector((0, -.52, .16))
        sg = .02 + .35 * stp
        A.pts(RP, [pa.lerp(pb, i / (n - 1)) + Vector((0, 0, -sg * math.sin(PI * i / (n - 1)) + .015 * math.sin(30 * t + i) * (1 - stp))) for i in range(n)])
        md = pa.lerp(pb, .5) + Vector((0, -.06, -sg))
        BU.location = md
        z.location = (.35, 6.25, .0)
        up = ease(seg(u, .60, .70))
        zi(T, t, z, (.30, -.19 - .1 * up, lerp(.98, 1.98, up), lerp(1.05, -1.6, up), .3), (lerp(-.05, -.30, up), lerp(-.36, -.19, up), lerp(1.45, .98, up), lerp(-1.2, 1.05, up), .3), 1, yaw=.5 * math.sin(4.5 * t) * (1 - up) - .25 * up, pitch=.02, brows=-.3, blink=lt - 3.0)
        WS.location = Vector(z.location) + Vector((0, -.32, 1.49)) if u < .66 else Vector(z.location) + Vector((.0, -.24, 1.18))
        CD.location = Vector(z.location) + Vector((.31, -.32, 2.12)) if up > .3 else (0, 0, -30)
        CD.rotation_euler = (0, .10 * math.sin(6 * t), 0)
        PF.put((2.2 * t) % 1 if u < .6 else 1.2, (2.3, 5.0, .1), .4)
        dolly(ease(u), (-.75, .65, 1.25), (.75, 1.05, 1.45), (.0, 6, 1.02), (.15, 6, 1.12), lerp(21, 23, u), (.05, -.05))
        return {}
    return anim


def s_school(S, T):
    """Evening school: the board shows a drop and an arrow and a hair; the platypus as teacher on a pile of books with a pointer; the cow at a school desk far too small, a pencil behind the ear; she strains, shakes, turns her eyes; one single drop falls from her brow in the bucket: it is water; Burghi claps."""
    P.air("eve54", 1.6)
    shop(3, 8.9, 118)
    BD = K.empty("brd", (.95, 7.4, 1.72))
    hb(O.WOOD(1), BD, (0, .03, 0), (1.28, .05, .88), bevel=.03)
    hb(FELT(6), BD, (0, -.03, 0), (1.18, .02, .78), bevel=0)
    ck = K.pbr("h_chk", (.86, .78, .58), .9)
    a = np.linspace(0, 2 * PI, 30)
    K.tube("chk", [(-.68 + .20 * math.sin(x), -.06, -.10 - .20 * math.cos(x) + (.24 * max(0, -math.cos(x)) ** 3)) for x in a], .014, ck, BD)
    K.tube("chk", [(-.36, -.06, -.08), (-.02, -.06, -.08)], .014, ck, BD)
    K.tube("chk", [(-.14, -.06, .04), (-.01, -.06, -.08), (-.14, -.06, -.20)], .014, ck, BD)
    for i in range(6):
        K.tube("chk", [(.18 + .14 * i, -.06, -.40), (.20 + .14 * i, -.06, .0), (.28 + .14 * i, -.06, .28)], .012, ck, BD)
    K.tube("chk", [(.10, -.06, -.42), (.50, -.06, -.38), (1.02, -.06, -.42)], .014, ck, BD)
    for i in range(4):
        ball(ck, BD, (.27 + .20 * i, -.06, -.28 + .13 * (i % 2)), (.032, .012, .040))
    r = random.Random(3)
    for i in range(4):
        hb(FELT((0, 5, 2, 1)[i]), None, (1.95, 6.35, .09 + .17 * i), (.42, .32, .08), (0, 0, r.uniform(-.2, .2)), bevel=.02)
        hb(IVOR(), None, (1.95, 6.02, .09 + .17 * i), (.36, .012, .055), (0, 0, 0), bevel=0)
    p = Plat()
    PT = K.empty("ptr", (0, 0, 0))
    cyl(O.WOOD(0), PT, (0, 0, .45), .014, .9, n=12)
    ball(FELT(0), PT, (0, 0, .92), (.03, .03, .03))
    CW, hh, jw, pu = L.cow((0, 0, 0), 0, 1.15)
    cyl(FELT(1), hh, (.27, -.03, .19), .018, .30, (1.2, 0, .3), n=8)
    hb(O.WOOD(0), None, (-.72, 4.55, .60), (.42, .26, .03), (.10, 0, .3), bevel=.02)
    for q in (-1, 1):
        for y in (-.18, .18):
            cyl(BRAS(), None, (-.72 + q * .33 * .95 - y * .3, 4.55 + y + q * .10, .29), .018, .58, n=12)
    hb(IVOR(), None, (-.70, 4.50, .645), (.15, .11, .006), (.10, 0, .2), bevel=0)
    BK = K.empty("bkt", (.18, 4.62, .02))
    V.lathe("bkt", [(0, .02), (.17, .02), (.23, .34), (.25, .34), (.25, .37), (.21, .37), (.16, .05), (0, .05)], STEEL(), BK, n=50)
    wt = K.pbr("h_ter", (.62, .78, .60), .05, coat=1., alpha=.6)
    dr = ball(wt, None, (0, 0, -30), .03)
    b, TH = burghi()
    keylight(1.4, (0, 1.6, 1.8))

    def anim(t, lt, u):
        p.put(t, (1.95, 6.25, .70), -.35, 1.35, (-.6, .1), .8, lt - 2.4, -.2 + .8 * (u > .72), tail=.4, yaw=.15 * math.sin(2 * t), pitch=-.35, nod=.2)
        tp = max(0, math.sin(6 * t)) * (u < .34)
        PT.location, PT.rotation_euler = (1.62, 6.05, 1.05), (-.75 + .10 * tp, -.72 + .15 * math.sin(1.7 * t), 0)
        st = seg(u, .34, .40) * (1 - seg(u, .66, .70))
        sh = .018 * math.sin(48 * t) * st
        CW.location, CW.rotation_euler = (-.72 + sh, 5.75, .02), (0, sh, .22)
        hh.rotation_euler = (.10 - .22 * st, .04 * math.sin(2 * t), .25 * (u < .34) + .1)
        hh.scale = (1 + .10 * st, 1 + .05 * st, 1 + .05 * st)
        for o, q in zip(pu, (-1, 1)):
            o.location.x = q * .105 + lerp(.02, -q * .035, st)
            o.location.z = .09 + .02 * st
        jw.location.z = -.12 + .02 * st - .05 * (u > .72)
        w0 = CW.matrix_basis @ (Vector(hh.location) + Vector((.23, -.18, .12)))
        f = seg(u, .60, .73)
        q = seg(u, .44, .60)
        end = Vector((.18, 4.62, .16))
        dr.location = w0 + Vector((.04 * q, -.03, -.10 * q)) if f == 0 else (w0 + Vector((.04, -.03, -.10))).lerp(end, f) + Vector((0, 0, .30 * math.sin(PI * f)))
        s = .045 * ease(q) + 1e-4
        dr.scale = (s, s, s * 1.25) if f < 1 else (1e-4,) * 3
        cl = abs(math.sin(9 * t)) * (u > .75)
        bu(T, t, lt, b, -2.15, 5.15, .55, z=.02, look=(.8, .1), wide=1.1 + .3 * st, brow=.7, tilt=.05 * math.sin(4 * t), arms=(1.75 + .25 * cl, 1.75 + .25 * cl), blink=lt - 3.5)
        dolly(ease(u), (.75, .85, 1.45), (-.45, 1.05, 1.35), (.35, 6, 1.32), (-.05, 6, 1.12), 23, (.05, -.05))
        return {}
    return anim


def s_cake(S, T):
    """The platypus as a baker, all alone: he beats an egg with his bill, stirs with the flat tail like with a whisk, milk rains from his own fur; the oven is a drawer; out jumps a cake of three floors; on top stands he himself, a small one of sugar; all clap flour from their hands."""
    P.air("shop54", 1.8)
    shop(2, 8.7, 119)
    h = bench(.10, 5.6, 1.65, .6, .72, 1)
    p = Plat()
    HT = K.empty("chf", (0, 0, 0))
    cyl(IVOR(), HT, (0, 0, .05), .105, .10, n=40)
    for i in range(7):
        a = 2 * PI * i / 7
        ball(IVOR(), HT, (.075 * math.cos(a), .075 * math.sin(a), .15), (.065, .065, .06))
    ball(IVOR(), HT, (0, 0, .17), (.08, .08, .07))
    BW = K.empty("bwl", (-.55, 5.25, h))
    V.lathe("bwl", [(0, .01), (.14, .01), (.30, .16), (.34, .28), (.36, .28), (.32, .15), (.15, -.0), (0, -.0)], K.pbr("h_bow", (.045, .30, .30), .3, coat=1.), BW, n=60)
    dg = K.pbr("h_dgh", (.78, .56, .24), .4, coat=.6)
    DO = cyl(dg, BW, (0, 0, .19), .295, .02, n=50)
    ta = K.empty("tll", (0, 0, 0))
    ball(K.pbr("h_fd", (.16, .075, .028), .95, bump=1.6, bscale=36), ta, (0, 0, .28), (.13, .05, .24))
    SPL = [(ball(dg, None, (0, 0, -30), .02), i) for i in range(14)]
    DM = [(ball(MILK(), None, (0, 0, -30), .02), i) for i in range(12)]
    CK = K.empty("cke", (0, 0, 0))
    cr = K.pbr("h_crm", (.86, .74, .50), .4, coat=.5)
    for i in range(3):
        rr = .52 - .14 * i
        cyl(K.pbr("h_cak", (.52, .27, .085), .85, bump=.5, bscale=24), CK, (0, 0, .12 + .25 * i), rr, .20, n=60)
        cyl(cr, CK, (0, 0, .235 + .25 * i), rr + .015, .045, n=60)
        for j in range(12 - 2 * i):
            a = 2 * PI * j / (12 - 2 * i)
            ball(cr, CK, ((rr + .01) * math.cos(a), (rr + .01) * math.sin(a), .20 + .25 * i - .03 * (j % 2)), (.045, .045, .06))
            if j % 2 == 0:
                button(CK, ((rr + .02) * math.cos(a), (rr + .02) * math.sin(a), .10 + .25 * i), .045, j // 2 + i, (PI / 2, 0, a + PI / 2))
    q_ = Plat(CK)
    z, (b, TH) = ziad(), burghi()
    PF = Puff(18, (.80, .72, .52), .55, 119)
    keylight(1.5, (0, 1.6, 1.9))

    def anim(t, lt, u):
        mx = u < .52
        ph = 9 * t
        p.put(t, (-.55, 5.75, h) if mx else (-.62, 5.45, h), (.05 if u < .20 else PI + .15 * math.sin(4 * t)) if mx else .25, 1.45, (0, -.4) if mx else (.5, .4), .9, lt - 9, .2, tail=.1, nod=.45 * abs(math.sin(8 * t)) * (u < .20), pitch=-.15, swim=.3, bob=0)
        hd = p.E.matrix_basis @ Vector((0, -.30, .33))
        HT.location, HT.rotation_euler = hd + Vector((0, .02, .02)), (0, .06 * math.sin(6 * t), 0)
        ta.location = (-.55 + .14 * math.cos(ph), 5.28 + .10 * math.sin(ph), h + .20) if .20 < u < .52 else (0, 0, -30)
        ta.rotation_euler = (-.55, .35 * math.cos(ph), 0)
        DO.location.z = .13 + .09 * seg(u, .05, .5)
        s = .225 + .07 * seg(u, .05, .5)
        DO.scale = (s / .295, s / .295, 1)
        for o, i in SPL:
            q = (2.0 * t + i / 14) % 1
            a = 2.4 * i
            o.location = Vector((-.55, 5.25, h + .28)) + Vector((math.cos(a) * .7 * q, math.sin(a) * .35 * q, .75 * q - 1.0 * q * q)) if .22 < u < .52 else (0, 0, -30)
            o.scale = (.020, .020, .024)
        for o, i in DM:
            q = (1.6 * t + i / 12) % 1
            o.location = (-.55 + .22 * math.sin(2.4 * i), 5.42 - .06 * (i % 3), lerp(h + .42, h + .20, q * q)) if .22 < u < .52 else (0, 0, -30)
            o.scale = (.018, .018, .024)
        PF.put(seg(u, .53, .92), (.62, 5.3, h + .35), .8)
        r = seg(u, .55, .66)
        k = r * (1 + .30 * math.sin(3 * PI * r) * (1 - r)) + 1e-3
        CK.location, CK.rotation_euler = (.68, 5.45, h), (0, 0, .5 * t)
        CK.scale = (1.1 * k, 1.1 * k, 1.1 * k * (1 + .06 * math.sin(16 * t) * math.exp(-9 * max(0, u - .66)) * (r == 1)))
        q_.put(t, (0, 0, .77), .3, .62, (0, 0), .8, 9, .5, tail=.2)
        z.location = (1.95, 6.25, 0)
        cl = abs(math.sin(8 * t)) * (u > .70)
        zi(T, t, z, (.16 - .10 * cl, -.42, 1.25, -.9, .25), (-.16 + .10 * cl, -.42, 1.25, -.9, .25), 1, yaw=-.45, pitch=.10, brows=.7, blink=lt - 2.9)
        bu(T, t, lt, b, -2.05, 5.75, .6, z=.02, look=(.8, .2), wide=1.2 + .3 * (u > .55), brow=.8, tilt=.06 * math.sin(4 * t), arms=(1.7 + .3 * cl, 1.7 + .3 * cl), blink=lt - 3.8)
        dolly(ease(u), (-1.05, 1.05, 1.55), (.75, 1.25, 1.75), (-.45, 6, 1.18), (.35, 6, 1.32), lerp(25, 24, u), (-.05, .05))
        return {}
    return anim
