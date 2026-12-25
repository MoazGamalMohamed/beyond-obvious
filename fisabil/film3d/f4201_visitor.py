"""FILM 42, scene 1: the visitor at midnight.

Lines: 0 B who knocks at the door of the newspaper at this time of night?! | 1 Z Burghi... we have a visitor! and she has a beak! | 2 B a dinosaur?! with a handbag?! | 3 Z she says: they wrote a lie about me... a hundred years ago! | 4 B show me the story! good heavens! the egg thief! | 5 Z this is not a story! this is her scientific name! | 6 B her name is thief?! who calls anybody that?! | 7 Z and she wants a correction... on the first page! | 8 B we shall look into it, Lady Rishe! where were the eggs?"""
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
    import marac as L
    import lost as O
    import neigh as G
    import nerves as W
    import numpy as np
    import oklo as OK
    import rogue as U
    import milpa as M
    import plug as Q
    import punch as R
    import taiga as A
    import marac as L
    import theia as H
    import villa as V
    from club import bu, zi
    from mathutils import Matrix, Vector
    from m001_knock import cam, live
    from milpa import glow
    import rishe as S0
    from rishe import FEA, TEAL, TOM, Chick, Nest, Rishe, egg, hb, keylight, page
    from rogue import GOLD, IRON, RL, RR, ball, cyl, dolly, ease, folk, l3, lerp, mat, ring, seg
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
SOURCES = [(5, 5, "Arizona State University")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_knock)), dict(t0=w(1) - .3, f=live(s_beak)), dict(t0=w(2) - .3, f=live(s_bag)), dict(t0=w(3) - .3, f=live(s_clicks)),
            dict(t0=w(4) - .3, f=live(s_paper)), dict(t0=w(5) - .3, f=live(s_name)), dict(t0=w(6) - .3, f=live(s_card)), dict(t0=w(7) - .3, f=live(s_desk)),
            dict(t0=w(8) - .3, f=live(s_press))]


def _door(y=5.4, x=0., lit=1.):
    """A tall street door with a pane of frosted glass. Returns the leaf (hinged at its left side)."""
    hb(S0.WALN(0), None, (x - .72, y, 1.25), (.07, .10, 1.32), bevel=.015)
    hb(S0.WALN(0), None, (x + .72, y, 1.25), (.07, .10, 1.32), bevel=.015)
    hb(S0.WALN(0), None, (x, y, 2.55), (.80, .10, .08), bevel=.015)
    D = K.empty("dor", (x - .65, y, 0))
    m = S0.WALN(2)
    for a in ((.65, .28, .65, .28), (.65, 2.40, .65, .08), (.09, 1.45, .09, 1.0), (1.21, 1.45, .09, 1.0)):
        hb(m, D, (a[0], 0, a[1]), (a[2], .035, a[3]), bevel=.012)
    G_ = hb(K.pbr("v_frg", (.70, .52, .22), .35, emit=(1, .62, .22), es=.55 * lit), D, (.65, .02, 1.45), (.50, .006, .88), bevel=0)
    ball(O.BRASS(), D, (1.20, -.07, 1.05), .045)
    return D, G_


def s_knock(S, T):
    """Midnight in the printing house: the great press runs, pages fly; Burghi with an eyeshade counts them; three knocks; in the pane of the door stands a shadow with a crest."""
    pr = S0.newsroom(1.05)
    b = S0.burghi()
    D, G_ = _door(4.2, 2.35)
    hb(mat("v_wal", (.052, .105, .058), .9), None, (6.2, 4.22, 1.75), (3.1, .06, 1.75), bevel=0)
    v = Rishe(True, 1.02)
    for o in v.E.children_recursive:
        o.visible_shadow = False
    SH = mat("v_shw", (.050, .026, .012), 1.)
    F = [ball(SH, None, (2.35, 4.15, 1.05), (.20, .004, .24)), ball(SH, None, (2.33, 4.15, 1.46), (.085, .004, .34)), ball(SH, None, (2.27, 4.15, 1.80), (.13, .004, .10)), ball(SH, None, (2.30, 4.15, 1.95), (.045, .004, .10)), ball(SH, None, (2.13, 4.15, 1.77), (.07, .004, .035), (0, .3, 0))]
    v.E.scale = (.0001,) * 3
    P_ = [page(None, (0, 0, 0), .42, kind="nest") for _ in range(9)]
    keylight(1., (0, 3.0, 1.1))
    ds = S0.dust(120)

    def anim(t, lt, u):
        pr.set(4.2 * lt * (1 if u < .55 else 1 - .8 * seg(u, .55, .75)))
        ds(t)
        kn = max(0, math.sin(2 * PI * 3.2 * lt)) ** 6 * (seg(u, .18, .20) - seg(u, .42, .44))
        D.rotation_euler.z = -.018 * kn
        for i, o in enumerate(F):
            o.location.z = (1.05, 1.46, 1.80, 1.95, 1.77)[i] + .012 * math.sin(2 * t) + .02 * kn
        for i, p in enumerate(P_):
            f = (lt / 2.6 + i / 9) % 1
            p.location = (-.6 + 1.3 * math.sin(2.2 * i) + .5 * math.sin(3 * f + i), 4.4 - 1.6 * f - .3 * (i % 2), .9 + 2.6 * f * (1 - f) * 1.6 + .2 * (i % 3))
            p.rotation_euler = (.6 * math.sin(4 * f + i), .7 * math.sin(3 * f + 2 * i), .5 * math.sin(5 * f + i))
        tr = ease(seg(u, .40, .55))
        bu(T, t, lt, b, -.75 + .35 * tr, 2.35, lerp(-.35, .55, tr), z=.03 * abs(math.sin(5 * t)), look=(lerp(-.4, .7, tr), .15), wide=.55 + .7 * tr, brow=lerp(.1, 1., tr), tilt=.05 * math.sin(3 * t), arms=(1.3 - .3 * tr, .9 + .5 * abs(math.sin(4 * t)) * (1 - tr)), blink=lt - 1.1)
        dolly(u, (-1.05, -1.15, 1.75), (-.15, -.95, 1.35), (.25, 3.4, 1.22), (.85, 3.4, 1.18), 22, (-.05, .03))
        return {}
    return anim


def s_beak(S, T):
    """The door swings open; gold fog, and out of it, step by step, a crest, a beak, two very round eyes, feathers, a handbag held in front; Ziad has opened and stands flat behind the door."""
    S0.newsroom(.8, press=False, y=5.6)
    D, G_ = _door(4.3, 0)
    hb(mat("v_wal", (.052, .105, .058), .9), None, (-2.6, 4.35, 1.75), (1.85, .06, 1.75), bevel=0)
    hb(mat("v_wal", (.052, .105, .058), .9), None, (2.6, 4.35, 1.75), (1.85, .06, 1.75), bevel=0)
    hb(mat("v_wal", (.052, .105, .058), .9), None, (0, 4.35, 3.1), (.9, .06, .5), bevel=0)
    hb(glow("v_fog", (1, .60, .20), .62), None, (0, 5.3, 1.3), (1.4, .01, 1.6), bevel=0)
    K.light("AREA", (0, 5.0, 1.9), 210, (1, .70, .32), 1.2, (0, 2.6, .6)).visible_glossy = False
    v, z = Rishe(True, 1.05), S0.ziad()
    keylight(1.05, (0, 3.0, 1.1))
    ds = S0.dust(200, box_=((-1.5, 1.5), (2, 5), (0, 2.6)), es=.5)

    def anim(t, lt, u):
        ds(t, (.2, 0, .05))
        op = ease(seg(u, .0, .22))
        D.rotation_euler.z = -1.75 * op
        k = ease(seg(u, .12, .82))
        w = 9.5 * k
        st = 0 < k < 1
        v.put(t, (.06 * math.sin(w), lerp(5.0, 2.75, k), 0), 0, look=(.35 * math.sin(1.4 * t), .1), wide=1.1, blink=lt - .9, brow=.4, step=w if st else None, tilt=.10 * math.sin(1.6 * t), turn=.25 * math.sin(1.1 * t), head=(0, .05 * math.sin(2 * w) * st, 0), jaw=(math.sin(22 * t) > 0) * .6 * (u > .80))
        z.location = (-1.32, 3.55, 0)
        zi(T, t, z, (.30, -.34, 1.10, .1, .2), (-.24, -.30, 1.0, -.1, .1), 1, yaw=.75, pitch=.0, brows=1., tilt=-.05, blink=lt - .7)
        dolly(u, (.55, -.35, .85), (.10, -.55, 1.30), (-.10, 3.8, 1.12), (-.12, 3.0, 1.05), 25, (.05, -.04))
        return {}
    return anim


def s_bag(S, T):
    """Nose to beak: Burghi rolls round her once, looks from the beak to the claws to the bag; he reaches for the bag; she raps his claw with her beak: tock."""
    S0.newsroom(.95, press=False)
    b, v = S0.burghi(), Rishe(True, 1.05)
    keylight(1.05, (0, 2.8, 1.1))
    ds = S0.dust(120)

    def anim(t, lt, u):
        ds(t)
        a = lerp(-.9, .75, ease(seg(u, 0, .55)))
        r = 1.10
        bx, by = .30 + r * math.sin(a), 2.95 - r * math.cos(a) * .62
        pk = ease(seg(u, .70, .76)) - ease(seg(u, .80, .90))
        rc = ease(seg(u, .58, .68))
        bu(T, t, lt, b, bx, by, -a * 1.1, z=0, look=(-.5 * math.sin(a), -.3 + .3 * math.sin(2 * t)), wide=1.1, brow=.8, nod=.12, tilt=.10 * math.sin(2.4 * t), arms=(1.0 + .5 * rc, .8 + .3 * rc), blink=lt - 1.4)
        v.put(t, (-.35, 3.2, 0), .30 * math.sin(a), look=(.7 * math.sin(a), -.35), wide=.35, blink=lt - .8, brow=-.5, turn=.8 * a, head=(.22 * pk, -.20 * pk, -.34 * pk), nod=.55 * pk, jaw=.3 * pk)
        dolly(u, (-.9, -.45, 1.45), (.25, -.35, 1.15), (.05, 3.0, 1.12), (.05, 3.0, 1.02), 27, (-.05, .05))
        return {}
    return anim


def s_clicks(S, T):
    """She speaks: clack, clack-clack; every click flies out of her beak as a little lead letter and lines up in the air; Ziad on a stool reads them off with a finger and grows pale."""
    S0.newsroom(.95, press=False)
    v, z = Rishe(True, 1.05), S0.ziad()
    r = random.Random(8)
    B_ = []
    for i in range(26):
        E = K.empty("typ", (0, 0, -9))
        hb(IRON(), E, (0, 0, 0), (.040, .050, .055), bevel=.006)
        q = r.randrange(4)
        for a in range(q + 1):
            hb(GOLD(), E, (-.020 + .014 * a, -.054, .0), (.005, .004, r.uniform(.012, .032)), (0, r.uniform(-.7, .7), 0), .001)
        B_.append(E)
    keylight(1.05, (0, 2.8, 1.1))
    ds = S0.dust(120)

    def anim(t, lt, u):
        ds(t)
        jw = max(0, math.sin(17 * t)) * (u < .85)
        v.put(t, (1.02, 3.0, 0), -.38, look=(-.6, .15), wide=.75, blink=lt - 1.1, brow=-.6, jaw=1.1 * jw, head=(-.03, -.03 * jw, .01), nod=-.10, wing=.22, tilt=.06 * math.sin(3 * t))
        for i, E in enumerate(B_):
            f = seg(u, .02 + .029 * i, .14 + .029 * i)
            row, c = i // 13, i % 13
            a = Vector((.92, 2.55, 1.32))
            q = Vector((.55 - .135 * c - .02 * (row % 2), 2.62, 1.98 - .17 * row + .015 * math.sin(3 * t + i)))
            k = ease(f)
            E.location = a.lerp(q, k) + Vector((0, -.2 * math.sin(PI * k), .25 * math.sin(PI * k)))
            E.rotation_euler = (4 * (1 - k), 5 * (1 - k), .05 * math.sin(2 * t + i))
            E.scale = (max(.0001, min(1, 4 * f)),) * 3
        z.location = (-.78, 3.0, 0)
        c = min(12, max(0, (u - .10) / .029 * .5))
        zi(T, t, z, (lerp(.55, .02, seg(u, .1, .8)), -.42, 1.52, .3, .6), (-.30, -.19, .98, 1.05, .35), ease(seg(u, .02, .12)), yaw=.25, pitch=-.22, brows=.9 * u, tilt=.05, blink=lt - .9)
        dolly(u, (.45, -.55, 1.05), (-.30, -.75, 1.40), (.12, 3.0, 1.32), (.08, 3.0, 1.36), 24, (.04, -.04))
        return {}
    return anim


def s_paper(S, T):
    """She slaps an old yellow front page on the desk: a picture of herself with a mask and an egg under her arm; the inkwell jumps, dust flies; Burghi's eyeshade shoots up."""
    S0.newsroom(.95, press=False)
    S0.desk((0, 2.35, 0), .95)
    b, v = S0.burghi(), Rishe(True, 1.05)
    PG = page(None, (0, 0, 0), .92, kind="thief", old=True)
    SP = S0.Splash(70, (.80, .55, .24), .2, 5, .012)
    keylight(1.05, (0, 2.5, 1.0))
    HV = bpy.data.objects["vis"]
    ds = S0.dust(100)

    def anim(t, lt, u):
        ds(t)
        k = seg(u, .10, .24)
        q = ease(k) if k < 1 else 1
        up = math.exp(-5 * max(0, u - .24)) * math.sin(26 * max(0, u - .24)) * (u > .24)
        PG.location = (-.02, lerp(2.75, 2.33, q), lerp(1.75, .835, q ** 2) + .03 * abs(up))
        PG.rotation_euler = (lerp(-.2, -1.32, q), 0, .10)
        SP.set(lt, .24 * lt / max(u, 1e-6), (0, 2.16, .80), .55) if u > .23 else SP.set(0, 1, (0, 0, -9), .1)
        v.put(t, (.66, 3.10, 0), -.25, look=(-.5, -.3), wide=.6, blink=lt - 1.3, brow=-.8, wing=.9 * (1 - q * .6), lift=.8 * (1 - q), jaw=.5 * max(0, math.sin(15 * t)) * (u > .6), nod=.10, turn=-.2, wing2=.1)
        sc = ease(seg(u, .34, .42))
        bu(T, t, lt, b, -.72, 3.02, .28, z=.05 + .06 * abs(up), look=(.55, -.85), wide=.7 + .7 * sc, brow=1.2 * sc, nod=.20, tilt=.05 * math.sin(5 * t), arms=(1.1 + .5 * sc, .9 + .6 * sc), blink=lt - 1.9)
        HV.location.z = .325 + .17 * abs(math.sin(9 * max(0, u - .34))) * math.exp(-4 * max(0, u - .34)) * (u > .34)
        dolly(u, (-.35, -.25, 1.65), (.10, .35, 1.72), (.0, 2.8, 1.05), (.0, 2.55, .98), 25, (-.05, .05))
        return {}
    return anim


def s_name(S, T):
    """Ziad pulls a museum ticket on a string out of the feathers at her neck, as long as a scarf: a skull, a stamp, a number; she looks at the ceiling; the lamp swings."""
    S0.newsroom(.9, press=False)
    v, z = Rishe(True, 1.12), S0.ziad()
    TG = K.empty("tag", (0, 0, 0))
    hb(S0.CREAM(), TG, (0, 0, 0), (.30, .006, .15), bevel=.012)
    ring(O.BRASS(), TG, (.265, -.008, 0), .018, .005, (PI / 2, 0, 0))
    ball(S0.INK(), TG, (-.20, -.009, .01), (.050, .003, .045))                      # her own skull, drawn
    ball(S0.CREAM(), TG, (-.205, -.011, .018), (.016, .003, .016))
    K.prim("cone", "tag", S0.INK(), TG, loc=(-.262, -.009, -.012), rot=(0, -PI / 2, 0), radius1=.026, radius2=.004, depth=.055, vertices=12, scale=(1, .12, 1))
    for i in range(4):
        hb(S0.INK(), TG, (.055, -.008, .085 - .045 * i), (.155 - .02 * (i % 2), .001, .008 if i == 0 else .004), bevel=0)
    ring(TOM(), TG, (.16, -.010, -.075), .040, .005, (PI / 2, .2, 0))
    ST = K.tube("str", [(0, 0, 0)] * 12, .006, TOM(), None)
    keylight(1.05, (0, 2.9, 1.2))
    ds = S0.dust(100)

    def anim(t, lt, u):
        ds(t)
        k = ease(seg(u, .06, .34))
        v.put(t, (.55, 3.05, 0), -.15, look=(.35 * math.sin(1.3 * t), .95), wide=.5, blink=lt - 1.2, brow=.7, turn=.30, nod=-.20, tilt=.10, wing=.05)
        nk = Vector((.50, 2.62, 1.20))
        tg = nk.lerp(Vector((-.10, 2.28, 1.12)), k)
        TG.location, TG.rotation_euler, TG.scale = tg, (0, .06 * math.sin(2 * t), .05), (.35 + .85 * k,) * 3
        h_ = tg + Vector((.30, -.01, 0)) * (.35 + .85 * k)
        A.pts(ST, [tuple(nk.lerp(h_, j / 11) + Vector((0, 0, -.10 * math.sin(PI * j / 11)))) for j in range(12)])
        z.location = (-.80, 3.0, 0)
        zi(T, t, z, (.42, -.52, 1.13, .2, .5), (-.20, -.46, 1.36, .2, .8), ease(seg(u, 0, .12)), yaw=.10, pitch=.10, brows=.6, tilt=.06, blink=lt - .7)
        dolly(u, (.45, -.55, 1.30), (-.20, -.05, 1.36), (-.02, 2.9, 1.25), (-.02, 2.8, 1.22), 26, (.04, -.05))
        return {}
    return anim


def s_card(S, T):
    """Burghi's idea of it: a cradle of stone, a proud pair of dinosaurs over it, and a registrar who writes a wanted poster instead of a birth certificate; the little one's eyes brim over."""
    S0.gobi(1.05, "dus42", tgt=(0, 3, .9))
    pa, ma = Rishe(False, 1.05, "rpa", neck=(.16, .075, .030)), Rishe(False, .98, "rma")
    CR = K.empty("crd", (0, 2.75, 0))
    V.lathe("crd", [(0, .20), (.30, .24), (.38, .42), (.42, .42), (.36, .18), (.14, .10), (.22, .0), (0, 0)], K.pbr("v_sto", (.42, .34, .20), .9, bump=1., bscale=8), CR, n=60)
    ck = Chick(1.7, "chk")
    cl = Z.folk("clerk2", (1.38, 2.75, 0), -.55, 1.)
    BD = K.empty("wnt", (0, 0, 0))
    page(BD, (0, 0, 0), .78, kind="thief")
    b = S0.burghi()
    keylight(1., (0, 2.8, .9))
    ds = S0.dust(120)
    TR = [ball(K.pbr("v_ter", (.75, .80, .50), .05, coat=1., alpha=.7), None, (0, 0, -9), .02) for _ in range(4)]

    def anim(t, lt, u):
        ds(t)
        hp = ease(seg(u, .40, .55))
        pa.put(t, (-.72, 3.35, 0), .30, look=(.5, -.4 + .6 * hp), wide=.7 + .6 * hp, blink=lt - .7, brow=lerp(.4, -1., hp), head=(.10, 0, -.10), nod=.15 * (1 - hp), jaw=.5 * hp, wing=.2)
        ma.put(t, (.62, 3.45, 0), -.30, look=(-.5 + hp, -.4 + .5 * hp), wide=.7 + .7 * hp, blink=lt - 1.4, brow=lerp(.4, -1., hp), head=(-.10, 0, -.10), nod=.15 * (1 - hp), jaw=.5 * hp, wing=.2)
        ck.put((0, 2.70, .27), .15 * math.sin(2 * t), t, look=(.6, .3), wide=1.2, blink=lt - 1., jaw=.8 * hp * (math.sin(14 * t) > 0), hop=6 * t * (1 - hp), turn=.5 * hp, tilt=.08 * math.sin(3 * t))
        cl.pose(t, look=(-.5, -.2), wide=.4, brow=-.2, yaw=-.1, nod=.05, tilt=.03, lean=0, talk=0, blink=lt - .5, a=(-.20, -.32, 1.02), b=(.16, -.34, 1.06), bob=.01)
        BD.location, BD.rotation_euler = (1.10, 2.28, lerp(.55, 1.06, hp)), (0, 0, -.30)
        for i, o in enumerate(TR):
            f = (lt * 1.1 + i / 4) % 1
            o.location = ((-1) ** i * .10, 2.48, .70 - .42 * f ** 2) if hp > .8 else (0, 0, -9)
        bu(T, t, lt, b, -1.45, 2.45, .60, z=0, look=(.6, -.1), wide=1., brow=1.1 - 1.8 * hp, tilt=.06, arms=(1.2, 1.3 + .3 * hp), blink=lt - 1.1)
        dolly(u, (-.5, -.95, 1.45), (.40, -.60, 1.15), (.0, 2.9, .92), (.05, 2.9, .88), 24, (-.04, .05))
        return {}
    return anim


def s_desk(S, T):
    """She stands on the desk now, one foot on the bell, bag on her arm, and unrolls the first page over the whole edge of the desk down to the floor; there, in the middle, a hole the size of a hand: here."""
    S0.newsroom(.95, press=False)
    S0.desk((0, 2.6, 0), 1.05)
    v, z = Rishe(True, .92), S0.ziad()
    PG = K.mesh("frp", np.zeros((40 * 2, 3)), OK.grid(2, 40), S0.CREAM(), None)
    BL = [hb(S0.INK(), None, (0, 0, -9), (.05, .001, .012), bevel=0) for _ in range(56)]
    SQ = K.empty("sqr", (0, 0, 0))
    for a in ((0, .13, .20, .008), (0, -.13, .20, .008), (-.20, 0, .008, .13), (.20, 0, .008, .13)):
        hb(TOM(), SQ, (a[0], 0, a[1]), (a[2], .004, a[3]), bevel=.002)
    keylight(1.05, (0, 2.6, 1.2))
    ds = S0.dust(100)

    def at(s, x, L_):
        y = s * L_
        return (x, 2.30 - y, .752) if y < .12 else (x, 2.18 - .03 * math.sin(6 * y), .752 - (y - .12))

    def anim(t, lt, u):
        ds(t)
        L_ = lerp(.03, .84, ease(seg(u, .10, .48)))
        v.put(t, (.05, 2.62, .745), .10 * math.sin(1.2 * t), look=(.2, -.5 + .7 * seg(u, .7, .8)), wide=.75, blink=lt - 1.1, brow=-.3, wing2=.75, wing=.1, lift=.05, nod=.22 * (1 - seg(u, .7, .8)), jaw=.5 * max(0, math.sin(15 * t)) * (u > .5))
        A.put(PG, np.array([at(j / 39, x, L_) for j in range(40) for x in (-.46, .46)]))
        n = 0
        for j in range(14):
            for c in range(4):
                s = .10 + .062 * j
                x = -.33 + .22 * c
                o = BL[n]
                n += 1
                hole = 5 <= j <= 9 and c in (1, 2)
                p = at(s, x, L_)
                o.location = (p[0], p[1] - .006, p[2]) if s * L_ > .14 and not hole else (0, 0, -9)
                o.scale = (.085 if j else .10, .001, .0045 if j > 1 else .015)
        p = at(.56, 0, L_)
        k = ease(seg(u, .50, .62))
        SQ.location, SQ.scale = (p[0], p[1] - .012, p[2]), ((1 + .06 * math.sin(6 * t)) * k + .0001,) * 3
        z.location = (-1.22, 2.75, 0)
        zi(T, t, z, (.42, -.50, .96, .3, .3), (-.30, -.19, .98, 1.05, .35), ease(seg(u, .45, .6)), yaw=.35, pitch=.05, brows=.7, tilt=.05, blink=lt - .8)
        dolly(u, (.55, -.85, .95), (-.35, -.55, 1.35), (-.15, 2.6, 1.12), (-.12, 2.6, 1.05), 24, (.05, -.04))
        return {}
    return anim


def s_press(S, T):
    """Burghi throws his weight on the great lever; the press stops with a groan; he takes the pencil from behind his ear, opens a notebook as big as a door and looks at her, all business; she bows; sand runs out of the handbag."""
    pr = S0.newsroom(1.05)
    b, v, z = S0.burghi(), Rishe(True, 1.05), S0.ziad()
    LV = K.empty("lev", (-1.35, 3.55, .35))
    cyl(O.BRASS(), LV, (0, 0, .45), .030, .95)
    ball(TOM(), LV, (0, 0, .95), .075)
    NB = K.empty("ntb", (0, 0, 0))
    for s in (-1, 1):
        hb(S0.CREAM(), NB, (s * .19, 0, 0), (.185, .010, .25), (0, 0, s * .12), .006)
        for i in range(7):
            hb(S0.INK(), NB, (s * .19, -.014 - .0, .19 - .055 * i), (.14 - .03 * (i % 3), .001, .004), (0, 0, s * .12), 0)
    SA = W.Dots(90, (.72, .40, .13), .2, "v_run")
    q = np.random.default_rng(3).random((90, 4))
    keylight(1., (0, 3.0, 1.1))
    ds = S0.dust(120)

    def anim(t, lt, u):
        ds(t)
        k = ease(seg(u, .10, .28))
        pr.set(4.0 * (min(u, .28) + .06 * min(1, 4 * max(0, u - .28))) * lt / max(u, 1e-6))
        LV.rotation_euler = (.0, lerp(-.55, .60, k), 0)
        op = ease(seg(u, .34, .48))
        bx = lerp(-1.02, -.62, op)
        bu(T, t, lt, b, bx, lerp(3.0, 2.45, op), lerp(-.35, .30, op), z=.10 * math.sin(PI * k), look=(lerp(-.5, .65, op), lerp(.1, .05, op)), wide=.6 + .2 * op, brow=lerp(-.6, .2, op), tilt=.06, arms=(lerp(1.7, 1.15, op), lerp(1.2, 1.30, op)), blink=lt - 1.6)
        NB.location, NB.rotation_euler, NB.scale = (bx + .14, 1.94, .86), (-.35, 0, .28), (max(.0001, op),) * 3
        v.put(t, (.62, 2.85, 0), -.32, look=(-.6, 0), wide=.7, blink=lt - .8, brow=.3, nod=.45 * (ease(seg(u, .60, .70)) - ease(seg(u, .80, .9))), head=(0, -.10 * ease(seg(u, .60, .70)), -.12 * (ease(seg(u, .60, .70)) - ease(seg(u, .80, .9)))))
        f = (q[:, 0] + 1.3 * t) % 1
        on = u > .5
        bpy.context.view_layer.update()
        g = v.bag.matrix_world.translation
        SA.set(np.stack([g.x + .04 * (q[:, 1] - .5) + .10 * (q[:, 1] - .5) * f, g.y - .02 + .04 * (q[:, 2] - .5), np.maximum(.01, g.z - .42 - .62 * f ** 2)], 1) if on else np.full((90, 3), -50.), .004 + .006 * q[:, 3])
        z.location = (1.55, 3.45, 0)
        zi(T, t, z, None, None, 0, yaw=-.45, brows=.4, tilt=.04, blink=lt - .7)
        dolly(u, (-.95, -1.05, 1.25), (.20, -.75, 1.50), (-.20, 3.2, 1.18), (.0, 3.0, 1.10), 23, (-.05, .05))
        return {}
    return anim
