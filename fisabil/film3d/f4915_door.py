"""FILM 49, scene 15: a present at the door.

Lines: 0 B Ziad! Ziad! I found something at my door! | 1 Z it is shiny and small... this is a screw! | 2 B it is the one that fell from my head! that is why it shook the whole film! | 3 Z it seems they have forgiven you! | 4 B and now they know my face... and that is the most beautiful news! | 5 Z who knows faces... knows friends too! | 6 B and to celebrate I bought an island! here it is on the map! | 7 Z but the ships went there... and found nothing but water! follow us: next film, an island that does not exist! | 8 B what?! and where do I put my chair?!"""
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
SOURCES = []


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_door)), dict(t0=w(1) - .3, f=live(s_screwbig)), dict(t0=w(2) - .3, f=live(s_fits)), dict(t0=w(3) - .3, f=live(s_pardon)),
            dict(t0=w(4) - .3, f=live(s_portrait)), dict(t0=w(5) - .3, f=live(s_table)), dict(t0=w(6) - .3, f=live(s_mapshop)), dict(t0=w(7) - .3, f=live(s_ships)),
            dict(t0=w(8) - .3, f=live(s_chair))]


def s_door(S, T):
    """Early morning: a round door in a small house of brass and wood opens; Burghi in a night cap finds on the mat, in a nest of leaves, something that gleams; crows hide badly behind flower pots; he drives off with it like a rocket."""
    P.air("gold49", 1.15)
    ground((.20, .20, .060), (.25, .165, .050), amp=.02, seed=161)
    hb(K.pbr("n_wsd", (.60, .43, .23), .85, bump=.3), None, (.2, 7.4, 1.8), (2.6, .6, 1.8), bevel=.05)
    for q in (-1, 1):
        hb(S0.TOM(), None, (.2 + q * 1.45, 7.4, 4.2), (1.75, .85, .07), (0, q * .55, 0), bevel=.03)
    cyl(BRAS(), None, (.2, 6.80, 1.12), 1.02, .10, (PI / 2, 0, 0), n=80)
    cyl(LEATHER(), None, (.2, 6.76, 1.12), .90, .10, (PI / 2, 0, 0), n=80)
    DR = K.empty("dor", (-.70, 6.68, 1.12))
    cyl(OLIV(), DR, (.90, 0, 0), .88, .07, (PI / 2, 0, 0), n=80)
    ring(BRAS(), DR, (.90, -.05, 0), .55, .03, (PI / 2, 0, 0))
    ball(BRAS(), DR, (1.60, -.08, 0), .055)
    for x in (-1.6, 2.0):
        cyl(BRAS(), None, (x, 6.78, 1.75), .36, .06, (PI / 2, 0, 0), n=50)
        cyl(glow("n_win", (1, .72, .34), .9), None, (x, 6.74, 1.75), .30, .06, (PI / 2, 0, 0), n=50)
        for a in (0, PI / 2):
            hb(BRAS(), None, (x, 6.69, 1.75), (.30, .012, .014), (0, a, 0), bevel=0)
    hb(K.pbr("n_mat", (.44, .24, .085), .95, bump=2., bscale=60), None, (.25, 5.25, .03), (.72, .42, .025), bevel=.02)
    PO = []
    for i, x in enumerate((-1.75, 1.75, 2.45)):
        V.lathe("pot", [(0, 0), (.20, 0), (.27, .38), (.30, .38), (.30, .44), (.25, .44), (.24, .38), (0, .36)], COPP(1), None, n=40).location = (x, 6.1, 0)
        for j in range(7):
            a = 2 * PI * j / 7
            K.tube("stm", [(x, 6.1, .38), (x + .10 * math.cos(a), 6.1 + .08 * math.sin(a), .62), (x + .22 * math.cos(a), 6.1 + .14 * math.sin(a), .70)], .014, OLIV(), None)
            ball((MUST(), S0.TOM(), IVOR())[i], None, (x + .22 * math.cos(a), 6.1 + .14 * math.sin(a), .72), (.065, .065, .04))
        PO.append(Crow(i, hat=(None, "cap", "specs")[i]))
    r = random.Random(3)
    for i in range(20):
        a, q = r.uniform(0, 2 * PI), r.uniform(.04, .19)
        hb((MUST(), COPP(1), OLIV())[i % 3], None, (.25 + q * math.cos(a), 5.05 + q * math.sin(a), .065 + .012 * (i % 3)), (.05, .028, .003), (r.uniform(-.3, .3), r.uniform(-.3, .3), a), bevel=0)
    SC = screw(None, (0, 0, 0), 1.5)
    GL = [ball(glow("n_spk", (1, .85, .5), 3.), None, (0, 0, -9), .012) for _ in range(6)]
    b = fug(False)
    noscrew()
    H_ = bpy.data.objects["b_head"]
    K.prim("cone", "ncp", S0.TOM(), H_, loc=(-.05, .02, .53), rot=(0, -.45, 0), radius1=.22, radius2=.015, depth=.42, vertices=40)
    ball(IVOR(), H_, (-.155, .02, .73), .055)
    keylight(1.15, (0, 2.8, 1.5))

    def anim(t, lt, u):
        op = ease(seg(u, .02, .16))
        DR.rotation_euler = (0, 0, -1.9 * op)
        x, y = .2, lerp(6.9, 5.75, ease(seg(u, .10, .30)))
        pk = ease(seg(u, .44, .56))
        go = seg(u, .80, 1.0) ** 2
        x += -6 * go
        bn = math.sin(PI * seg(u, .36, .52))
        bu(T, t, lt, b, x, y, .10 - 1.1 * seg(u, .74, .80), z=.10 * abs(math.sin(5 * t)) * (.56 < u < .74), look=(0, -.8 + 1.1 * pk), wide=1.0 + .5 * pk, brow=.6 + .7 * pk, tilt=.32 * seg(u, .78, .84), nod=.30 * bn + .1 * (u < .4), arms=(lerp(1.5, 2.5, pk), lerp(1.4, 2.75, pk)), blink=lt - .8)
        hd = Vector((x + .36, y - .30, .92 + .10 * abs(math.sin(5 * t)) * (.56 < u < .74)))
        SC.location = Vector((.25, 5.02, .15)).lerp(hd, pk)
        SC.rotation_euler = (0, 1.1 * (1 - pk) + .3 * math.sin(3 * t) * pk, .4)
        for i, o in enumerate(GL):
            e = (1.2 * t + i / 6) % 1
            a = 2 * PI * i / 6
            o.location = SC.location + Vector((.24 * e * math.cos(a), -.10, .24 * e * math.sin(a) + .06))
            o.scale = (.015 * math.sin(PI * e),) * 3
        for i, c in enumerate(PO):
            hi = .5 + .5 * math.sin(2.2 * t + 2 * i)
            c.put(t, ((-1.75, 1.75, 2.45)[i], 6.55, .30 + .16 * hi), (.7, -.7, -.8)[i], 1.05, ((.6, -.6, -.7)[i], -.2), .8, 0, 0, .05, .1 * math.sin(2 * t + i), 0, .9)
        dolly(ease(seg(u, 0, .8)), (-.55, .55, 1.35), (.45, .75, 1.25), (.10, 5.8, 1.12), (.15, 5.8, 1.05), lerp(23, 25, u), (.03, -.03))
        return {}
    return anim


def s_screwbig(S, T):
    """Ziad with a jeweller's glass: the screw as big as a lighthouse turns between them; in its slot sits a ladybird; round its thread runs a brass band of light; behind it the little crow, very proud."""
    P.air("head49", 1.2)
    hb(K.pbr("n_flr", (.12, .155, .085), .5, coat=.3), None, (0, 6, -.06), (9, 6, .05), bevel=0)
    cyl(O.WOOD(1), None, (.35, 5.6, .12), .78, .24, n=80)
    ring(BRAS(), None, (.35, 5.6, .24), .76, .025)
    SC = K.empty("big", (.35, 5.6, 0))
    pr = [(0, .26)]
    for i in range(12):
        z_ = .34 + .105 * i
        w = .10 + .16 * min(1, (i + 1) / 4)
        pr += [(w, z_), (w + .075, z_ + .045), (w, z_ + .09)]
    pr += [(.26, 1.62), (.52, 1.80), (.56, 1.90), (.54, 2.02), (.36, 2.14), (0, 2.18)]
    V.lathe("big", pr, BRAS(), SC, n=100)
    hb(INK(), SC, (0, 0, 2.15), (.44, .055, .05), bevel=.01)
    LB = K.empty("lby", (.10, -.02, 2.235), SC)
    ball(S0.TOM(), LB, (0, 0, 0), (.075, .060, .050))
    ball(INK(), LB, (.07, 0, .0), (.030, .034, .028))
    for x, y in ((-.02, -.035), (.02, .03), (-.04, .02), (.03, -.025)):
        ball(INK(), LB, (x, y, .038), (.012, .012, .008))
    z = ziad((-1.05, 4.9, 0))
    LO = K.empty("lup", (0, 0, 0))
    ring(BRAS(), LO, (0, 0, 0), .115, .014, (PI / 2, 0, 0))
    cyl(K.pbr("n_lup", (.8, .82, .6), .03, alpha=.10, coat=1.), LO, (0, 0, 0), .11, .01, (PI / 2, 0, 0))
    hb(O.WOOD(1), LO, (-.09, 0, -.17), (.018, .014, .10), (0, .5, 0), bevel=.006)
    C_ = Crow(2)
    b = fug(False)
    noscrew()
    SP_ = [(ball(glow("n_spk", (1, .85, .5), 2.6), None, (0, 0, -9), .012), i) for i in range(16)]
    keylight(1.2, (0, 2.8, 1.8))

    def anim(t, lt, u):
        SC.rotation_euler = (0, 0, .9 * t)
        LB.rotation_euler = (0, 0, .5 * math.sin(2 * t))
        for o, i in SP_:
            a = 2.2 * t + .55 * i
            h = ((i / 16 + .22 * t) % 1)
            o.location = (.35 + .62 * math.cos(a), 5.6 + .62 * math.sin(a), .35 + 1.75 * h)
            o.scale = (.018 * math.sin(PI * h),) * 3
        nr = ease(seg(u, .10, .32))
        z.location = (lerp(-1.35, -.78, nr), 4.9, 0)
        zi(T, t, z, (.36, -.36, 1.34, .1, .2), (-.36, -.24, 1.06 + .05 * math.sin(3 * t), -.1, .3), 1, yaw=.65, pitch=.04 - .12 * u, lean=.08 * nr, brows=.8 + .4 * u, blink=lt - 1.9)
        LO.location = (z.location.x + .34, 4.50, 1.52)
        LO.rotation_euler = (0, 0, .35)
        bu(T, t, lt, b, 1.72, 5.0, -.65, z=.05 * abs(math.sin(4 * t)), look=(-.6, .4), wide=1.2, brow=1.2, tilt=.08 * math.sin(4 * t), arms=(2.5, 2.2 + .3 * math.sin(8 * t)), blink=lt - 2.4)
        C_.put(t, (1.08, 4.45, .02), -.35, .70, (-.3, .5), 1., 0, 0, -.12, .10 * math.sin(2 * t), 0, 1.)
        dolly(u, (.75, .15, .95), (-.45, -.05, 1.65), (.20, 5.3, 1.25), (.22, 5.3, 1.38), 23, (-.04, .03))
        return {}
    return anim


def s_fits(S, T):
    """The head workshop: Burghi on a barber's chair; his head rattles one last time (tins on the shelf dance); two crows bring the screw, a third stands on his head with a screw driver, turns: crrrk; at once the tins are quiet; a pendulum stops; bliss."""
    P.air("room49", 1.15)
    hb(O.WOOD(0), None, (0, 5, -.06), (9, 5, .05), bevel=0)
    hb(K.pbr("n_wl1", (.10, .13, .075), .85, bump=.3, bscale=6), None, (0, 6.9, 2.2), (8, .08, 2.6), bevel=0)
    TN = []
    for j, z_ in enumerate((1.35, 2.15)):
        hb(O.WOOD(1), None, (0, 6.62, z_), (3.4, .20, .035), bevel=.01)
        for i in range(12):
            x = -3.0 + .545 * i
            if abs(x) < .55 and j == 0:
                continue
            E = K.empty("tin", (x, 6.58, z_ + .035))
            m = (COPP(1), MUST(), PETR(), S0.TOM(), OLIV(), BRAS())[(i + 2 * j) % 6]
            if i % 3 == 2:
                V.lathe("tin", [(0, 0), (.10, 0), (.13, .12), (.05, .24), (.06, .30), (0, .30)], m, E, n=36)
            else:
                cyl(m, E, (0, 0, .15), .12, .30)
                cyl(IVOR(), E, (0, 0, .15), .122, .12)
                cyl(BRAS(), E, (0, 0, .305), .105, .02)
            TN.append((E, x, z_ + .035))
    CR_ = K.empty("chr", (0, 5.15, 0))
    cyl(BRAS(), CR_, (0, 0, .06), .36, .10, n=60)
    cyl(BRAS(), CR_, (0, 0, .22), .07, .34)
    hb(LEATHER(), CR_, (0, 0, .42), (.36, .32, .07), bevel=.05)
    hb(LEATHER(), CR_, (0, .34, .88), (.34, .07, .42), bevel=.06)
    for q in (-1, 1):
        hb(LEATHER(), CR_, (q * .42, 0, .68), (.06, .28, .045), bevel=.03)
        cyl(BRAS(), CR_, (q * .42, 0, .54), .025, .24)
    b = fug(False)
    noscrew()
    SC = screw(None, (0, 0, 0), 1.35)
    C1, C2, C3 = Crow(0, hat="specs"), Crow(1), Crow(2)
    SD = K.empty("sdr", (0, 0, 0))
    cyl(S0.TOM(), SD, (0, 0, .30), .045, .20)
    cyl(BRAS(), SD, (0, 0, .11), .012, .22)
    n, m_ = 16, 10
    a, f = np.meshgrid(np.linspace(-1, 1, n), np.linspace(0, 1, m_))
    keylight(1.15, (0, 2.8, 1.6))
    assert C2 and a is not None and f is not None

    def anim(t, lt, u):
        ra = 1 - seg(u, .60, .64)
        for i, (E, x, z_) in enumerate(TN):
            k = abs(math.sin(23 * t + 1.7 * i)) * ra
            E.location.z = z_ + .055 * k
            E.rotation_euler = (0, .16 * math.sin(29 * t + 2.3 * i) * ra, 0)
        dn = ease(seg(u, .18, .34))
        tw = seg(u, .40, .60)
        bu(T, t, lt, b, 0, 5.0, .05 * math.sin(30 * t) * ra, z=.36, look=(.25 * math.sin(3 * t) * ra, .85 - .7 * (u > .7)), wide=lerp(.95, 1.3, ra), brow=1.1, tilt=.09 * math.sin(33 * t) * ra * (1 - .6 * tw), arms=(1.6, 1.6), blink=lt - 9 if u < .72 else .06 + .02 * math.sin(t))
        bpy.context.view_layer.update()
        H_ = bpy.data.objects["b_head"].matrix_world
        top = H_ @ Vector((0, 0, lerp(.62, .50, tw)))
        s0 = Vector((-1.9, 4.9, 2.5)).lerp(Vector((top.x, top.y, top.z + .05 * (1 - tw))), dn)
        SC.location = s0
        SC.rotation_euler = (0, 0, 9 * tw * PI)
        C1.put(t, s0 + Vector((-.36, 0, -.02)) + Vector((-1.6, 0, 1.2)) * ease(seg(u, .36, .56)), .9, .85, (.5, -.3), .3, .25, 0, .3, 0, 0, .7, 1., 13 * t)
        on = ease(seg(u, .30, .40)) * (1 - ease(seg(u, .66, .76)))
        p3 = Vector((1.35, 5.6, 1.45)).lerp(Vector((top.x + .24, top.y + .08, top.z - .13)), on) + Vector((0, 0, .3 * math.sin(PI * on)))
        C3.put(t, p3, -.9 + .3 * math.sin(18 * t) * (0 < tw < 1), .72, (-.5, -.5), .9, 0, .10 * abs(math.sin(9 * t)) * (0 < tw < 1), .35 * on, 0, 0, .9, .8 * (0 < on < 1), 14 * t)
        C2.put(t, (-1.55, 5.7, .02), .85, 1.15, (.5, .5), .6 + .4 * (u > .65), .3 * (u > .65) * abs(math.sin(5 * t)), .35 * (u > .65), -.1, 0, 0, .9)
        SD.location = Vector((top.x, top.y - .02, s0.z + .14)) if .38 < u < .64 else (p3.x - .10, p3.y - .22, p3.z + .10)
        SD.rotation_euler = (0, 0, 9 * tw * PI) if .38 < u < .64 else (0, 1.2, 0)
        dolly(ease(u), (-.65, .45, 1.55), (.45, 1.05, 1.62), (-.05, 5.5, 1.22), (.05, 5.4, 1.28), lerp(24, 29, u), (-.03, .03))
        return {}
    return anim


def s_pardon(S, T):
    """The wanted poster on the bark; a crow with a brush paints over it: the grim face gets a smile, a wreath of leaves round it, a red seal is stamped by a claw; Ziad reads it, thumbs up; from above it rains leaves as confetti."""
    P.air("gold49", 1.2)
    ground((.20, .18, .060), (.25, .155, .050), amp=.03, seed=171)
    litter(90, 172)
    cyl(BARK(), None, (.45, 6.4, 2.4), 1.15, 6., n=80)
    for i in range(5):
        tree((-7 + 3.6 * i, 11.5, 0), 1.7, 341 + i, 1.1, i)
    W_ = wanted(None, (.45, 5.18, 1.42), 1.25, 0)
    for q in (-1, 1):
        ball(BRAS(), None, (.45 + q * .42, 5.13, 1.95), .025)
    WR = []
    r = random.Random(6)
    for i in range(44):
        a = 2 * PI * i / 44
        o = ball((OLIV(), MUST(), COPP(1), OLIV())[i % 4], None, (.45 + (.62 + .05 * (i % 2)) * math.cos(a), 5.10, 1.42 + (.74 + .05 * (i % 2)) * math.sin(a)), (.095, .020, .045), (0, -a - 1.2, 0))
        WR.append((o, i / 44))
    SE = K.empty("sea", (.78, 5.06, .98))
    cyl(S0.TOM(), SE, (0, 0, 0), .13, .03, (PI / 2, 0, 0), n=40)
    for i in range(12):
        ball(S0.TOM(), SE, (.13 * math.cos(PI * i / 6), 0, .13 * math.sin(PI * i / 6)), (.030, .016, .030))
    nut(SE, (0, -.03, 0), .9)
    for q in (-1, 1):
        hb(S0.TOM(), SE, (q * .05, .01, -.20), (.035, .006, .11), (0, q * .2, 0), bevel=0)
    SM_ = K.tube("smi", [(0, 0, 0)] * 9, .016, S0.TOM(), None)
    C1, C2 = Crow(0, hat="specs"), Crow(3, hat="cap")
    ST = K.empty("ste", (-.62, 5.1, 0))
    for q in (-1, 1):
        cyl(O.WOOD(0), ST, (q * .17, 0, .42), .022, .85, (0, q * .10, 0))
    for j in range(3):
        hb(O.WOOD(0), ST, (0, 0, .2 + .25 * j), (.20, .07, .015), bevel=.004)
    hb(O.WOOD(0), ST, (0, 0, .86), (.22, .14, .02), bevel=.01)
    BR_ = K.empty("bru", (0, 0, 0))
    cyl(O.WOOD(1), BR_, (0, 0, 0), .012, .30)
    ball(S0.TOM(), BR_, (0, 0, .18), (.022, .022, .045))
    z = ziad((1.95, 4.7, 0))
    LV = Leaves(90, 173, ((-3, 3.5), (3.6, 6.), (0, 3.6)))
    keylight(1.2, (0, 2.8, 1.6))
    assert r and W_

    def anim(t, lt, u):
        LV.put(t, 1.1, .8)
        pt = seg(u, .04, .34)
        cx, cz, sc = .45, 1.42 + .03, 1.25
        k = max(.02, pt)
        pts = []
        for j in range(9):
            a = PI * (1.12 + .76 * k * j / 8)
            pts.append((cx + .175 * sc * math.cos(a), 5.12, cz + .05 + .13 * sc * math.sin(a)))
        A.pts(SM_, pts)
        tip = Vector(pts[-1])
        for o, q in WR:
            g = ease(seg(u, .30 + .30 * q, .36 + .30 * q))
            o.scale = (.095 * g + .0001, .020 * g + .0001, .045 * g + .0001)
        se = seg(u, .68, .74)
        SE.scale = (max(.001, lerp(2.2, 1, se) if se > 0 else 0),) * 3
        SE.location.y = lerp(4.2, 5.06, se)
        C1.put(t, (-.62, 5.1, .88), .95, .82, (.6, .1), .8, 0, .02 * abs(math.sin(8 * t)), .05, .1 * math.sin(2 * t), 0, .85)
        bt = tip + Vector((-.13, -.12, -.10)) if u < .36 else Vector((-.30, 4.92, 1.28))
        BR_.location, BR_.rotation_euler = bt, (0, .9 if u < .36 else -.3, 0)
        in_ = ease(seg(u, .56, .68)) - ease(seg(u, .80, .92))
        C2.put(t, Vector((3.0, 4.6, 2.6)).lerp(Vector((1.16, 4.72, .80)), in_), -.9, .92, (-.6, 0), .6, .3 * (.7 < u < .78), 0, 0, 0, 0, .9, 1., 13 * t)
        th = ease(seg(u, .40, .54))
        zi(T, t, z, (.30, -.19, .98, 1.05, .35), (-.36, -.30, lerp(1.0, 1.34, th), -.3, .1), 1, yaw=-.55, pitch=-.02, tilt=.08 * math.sin(1.6 * t), brows=.9, blink=lt - 1.1)
        dolly(u, (-.55, .35, 1.35), (.55, .65, 1.45), (.35, 5.4, 1.32), (.55, 5.3, 1.32), 24.5, (.03, -.03))
        return {}
    return anim


def s_portrait(S, T):
    """The crows' portrait studio: on every bough a picture of Burghi in a small frame, painted from memory: one much too fat, one with a beak, one only an eye, one perfect; he walks along them under the lamps and melts; the little one paints the next."""
    P.air("dusk49", 1.1)
    ground((.18, .16, .060), (.22, .14, .050), amp=.03, seed=175)
    litter(80, 176)
    for i in range(7):
        cyl(BARK(), None, (-6 + 2.0 * i, 8.6 + (i % 2) * .7, 2.4), .24, 5.6)
    K.tube("lin", [(-4 + .5 * i, 6.3, 2.72 - .16 * math.sin(PI * ((i % 4) / 4))) for i in range(17)], .012, LEATHER(), None)
    tq, eye = K.pbr("n_tq", (.02, .32, .34), .35, coat=.6), IVOR()
    FR = []
    for i in range(5):
        x = -2.5 + 1.25 * i
        E = K.empty("pic", (x, 6.2, 1.72))
        w, h = (.46, .52, .40, .46, .50)[i], (.56, .50, .56, .44, .58)[i]
        hb((BRAS(), O.WOOD(1), S0.TOM(), BRAS(), O.WOOD(0))[i], E, (0, .03, 0), (w + .06, .03, h + .06), bevel=.015)
        hb(K.pbr(f"n_cv{i}", ((.56, .40, .18), (.30, .32, .12), (.60, .46, .24), (.45, .20, .08), (.62, .48, .26))[i], .9, bump=.6, bscale=30), E, (0, -.002, 0), (w, .012, h), bevel=0)
        for q in (-1, 1):
            K.tube("cor", [(q * w * .7, 0, h + .05), (0, .04, .96)], .007, LEATHER(), E)
        def face(X, Z_, R1, R2, B1, B2, ey):
            ball(tq, E, (X, -.02, Z_ - R2 - B2 * .75), (B1, .014, B2))
            ball(tq, E, (X, -.03, Z_), (R1, .016, R2))
            for q in (-1, 1):
                ball(COPP(1), E, (X + q * R1, -.025, Z_), (.030, .012, .045))
                ball(eye, E, (X + q * R1 * .40, -.046, Z_ + .01), (ey, .008, ey * 1.05))
                ball(INK(), E, (X + q * R1 * .34, -.055, Z_ + .01), (ey * .45, .006, ey * .48))
        if i == 0:
            face(0, .22, .22, .14, .36, .24, .070)
        elif i == 1:
            face(0, .12, .24, .19, .15, .12, .085)
            K.mesh("bek", np.array([(-.02, -.07, .14), (-.02, -.07, .02), (.30, -.07, .05)]), [(0, 1, 2)], MUST(), E)
        elif i == 2:
            ball(eye, E, (0, -.02, 0), (.30, .015, .31))
            ball(tq, E, (0, -.030, 0), (.17, .012, .18))
            ball(INK(), E, (0, -.040, 0), (.10, .010, .11))
            ball(eye, E, (-.05, -.050, .06), (.03, .006, .03))
        elif i == 3:
            for j in range(3):
                hb((tq, eye, COPP(1))[j], E, ((-.15, .14, .02)[j], -.02 - .008 * j, (.08, .14, -.16)[j]), ((.18, .11, .20)[j], .006, (.14, .10, .08)[j]), (0, (.3, .8, -.4)[j], 0), bevel=0)
            hb(INK(), E, (.14, -.045, .14), (.05, .005, .05), (0, .3, 0), bevel=0)
        else:
            face(0, .18, .20, .165, .165, .15, .078)
            hb(S0.TOM(), E, (0, -.045, -.02), (.12, .010, .028), bevel=.008)
        cyl(BRAS(), None, (x, 5.95, 2.52), .06, .10)
        FR.append((E, i))
    for x in (-2.0, 0, 2.0):
        l_ = K.light("SPOT", (x, 4.6, 3.3), 60, (1, .80, .50), .15)
        l_.rotation_euler = (.85, 0, 0)
    b = fug(False)
    C_ = Crow(2)
    EA = K.empty("eas", (1.72, 4.75, 0))
    for q in (-1, 1):
        cyl(O.WOOD(0), EA, (q * .15, 0, .36), .014, .74, (0, q * .16, 0))
    hb(IVOR(), EA, (0, -.03, .52), (.20, .010, .24), bevel=.004)
    PB = ball(tq, EA, (0, -.045, .54), (.10, .006, .085))
    keylight(1.1, (0, 2.8, 1.6))
    CB = [Crow(i, hat=(None, "bow", None, "tie")[i % 4]) for i in range(4)]

    def anim(t, lt, u):
        for E, i in FR:
            E.rotation_euler = (0, .05 * math.sin(1.5 * t + i), 0)
        x = lerp(-1.95, .35, ease(seg(u, 0, .62)))
        ml = ease(seg(u, .64, .78))
        bu(T, t, lt, b, x, 4.95, lerp(.55, .15, ml), z=.02 * abs(math.sin(4 * t)), look=(.2 * (1 - ml), lerp(.7, .1, ml)), wide=1.05, brow=1.2 - .3 * ml, tilt=.14 * ml * math.sin(2.4 * t) + .05, nod=-.06, arms=(lerp(1.7, 2.35, ml), lerp(1.9, 2.35, ml)), blink=lt - 1.7)
        PB.scale = (.10 * seg(u, .05, .4) + .001, .006, .085 * seg(u, .05, .4) + .001)
        C_.put(t, (1.22, 4.55, .02), .95, .72, (.5, .5 + .2 * math.sin(3 * t)), .9, 0, 0, -.05 + .06 * math.sin(8 * t), .12 * math.sin(2 * t), 0, .9)
        for i, c in enumerate(CB):
            c.put(t, (-3.0 + 1.75 * i + .3, 6.35, 2.72), 0, .82, (max(-.7, min(.7, x - (-2.7 + 1.75 * i))), -.6), .8, 0, 0, .15, .06 * math.sin(2 * t + i), 0, .85)
        dolly(u, (-1.05, .45, 1.45), (.65, .75, 1.55), (-.55, 5.8, 1.42), (.15, 5.8, 1.45), 24, (-.03, .03))
        return {}
    return anim


def s_table(S, T):
    """A long table in the wood in the evening: the man with the friendly face, the girl, the postman, Ziad, Burghi and crows between them on small chairs, all eat walnut cake; the caveman mask hangs on a chair with a party hat; lamps on strings; the camera flies along the table."""
    P.air("dusk49", 1.15)
    ground((.18, .16, .060), (.22, .14, .050), amp=.02, seed=181)
    litter(90, 182)
    for i in range(6):
        tree((-7 + 2.8 * i, 10 + (i % 2), 0), 1.7, 351 + i, 1.1, i)
    hb(O.WOOD(1), None, (0, 5.3, .70), (3.1, .52, .035), bevel=.02)
    hb(S0.TOM(), None, (0, 5.3, .742), (3.12, .26, .006), bevel=0)
    for x in (-2.6, 0, 2.6):
        hb(O.WOOD(1), None, (x, 5.3, .33), (.06, .36, .33), bevel=.01)
    for i in range(3):
        x = -2.05 + 2.05 * i
        cyl(IVOR(), None, (x, 5.3, .765), .30, .02, n=60)
        cyl(BRAS(), None, (x, 5.3, .775), .05, .03)
        cyl(K.pbr("n_cak", (.50, .28, .10), .85, bump=1., bscale=30), None, (x, 5.3, .87), .24, .18, n=60)
        cyl(IVOR(), None, (x, 5.3, .97), .245, .03, n=60)
        for j in range(8):
            nut(None, (x + .18 * math.cos(PI * j / 4), 5.3 + .18 * math.sin(PI * j / 4), 1.01), .45)
    FL = []
    for i in range(11):
        x = -2.8 + .56 * i
        cyl(IVOR(), None, (x, 4.95, .757), .11, .012, n=40)
        o = ball(glow("n_cdl", (1, .74, .34), 2.4), None, (x + .28, 5.12, .97), (.016, .016, .034))
        cyl(IVOR(), None, (x + .28, 5.12, .85), .022, .20)
        FL.append(o)
    LN = [ball(glow("n_ltn", (1, .66, .26), 1.5), None, (-4 + .9 * i, 6.7, 2.62 - .16 * math.sin(PI * ((i % 3) / 3))), (.09, .09, .115)) for i in range(10)]
    K.tube("lin", [(-4.4 + .45 * i, 6.7, 2.78 - .15 * math.sin(PI * ((i % 6) / 6))) for i in range(21)], .008, LEATHER(), None)
    f1, m1 = masked("clerk1", "kind", (-2.35, 6.05, 0), 0, 1.)
    f2 = Z.folk("lady", (-.80, 6.05, 0), 0, .82)
    f3 = Z.folk("mason", (2.30, 6.05, 0), 0, 1.)
    z = ziad((.80, 6.05, 0))
    b = fug(False)
    CC = [Crow(i, hat=(None, "bow", "specs", None, "cap", "tie")[i]) for i in range(6)]
    CX = [(-1.58, 6.0), (.0, 6.05), (1.55, 6.0), (-2.3, 4.45), (-.35, 4.40), (1.75, 4.42)]
    for x, y in CX:
        cyl(O.WOOD(0), None, (x, y, .30), .14, .60)
    MK = mask("cave", None, (3.02, 5.6, 1.02), 1.0)
    K.prim("cone", "pht", MUST(), MK, loc=(0, 0, .40), radius1=.13, radius2=.01, depth=.28, vertices=30)
    ball(S0.TOM(), MK, (0, 0, .55), .04)
    K.light("POINT", (0, 4.9, 1.5), 40, (1, .76, .42), .2)
    keylight(1.1, (0, 2.8, 1.6))
    assert LN and m1

    def anim(t, lt, u):
        for i, o in enumerate(FL):
            o.scale = (.016, .016, .034 * (1 + .25 * math.sin(11 * t + 2 * i)))
        for i, f in enumerate((f1, f2, f3)):
            e = .5 + .5 * math.sin(2.2 * t + 2 * i)
            f.R.rotation_euler = (0, .04 * math.sin(1.7 * t + i), (.3, .1, -.4)[i])
            f.pose(t, (.6 * math.sin(.9 * t + i), -.2), 1., .8, .8, .03, .06 * math.sin(2 * t + i), blink=lt - .8 - .5 * i, a=(.30, -.40, .72 + .22 * e), b=(-.30, -.40, .74))
        zi(T, t, z, (.42, -.34, 1.14 + .05 * math.sin(3 * t), .1, .3), (-.30, -.40, .98, 0, .1), 1, yaw=.35 * math.sin(.9 * t), pitch=-.02, tilt=.05 * math.sin(1.4 * t), brows=.9, blink=lt - 1.5)
        bu(T, t, lt, b, 1.02 - .1, 4.40, .75, z=.18, look=(.5, .4), wide=1.0, brow=.8, tilt=.08 * math.sin(3 * t), arms=(2.2, 1.7), blink=lt - 1.9)
        for i, (c, (x, y)) in enumerate(zip(CC, CX)):
            pk = max(0, math.sin(3 * t + 1.3 * i)) ** 2
            c.put(t, (x, y, .60), .35 * math.sin(i * 2.) if y > 5 else (.7, -.6, .5)[i - 3], .85, (.4 * math.sin(t + i), -.4), 1., .25 * pk, 0, .35 * pk, .1 * math.sin(1.6 * t + i), 0, 1.)
        e = ease(u)
        dolly(e, (-1.55, 1.15, 1.75), (1.15, .85, 1.85), (-.75, 5.6, 1.08), (.70, 5.6, 1.12), 24, (.05, -.05))
        return {}
    return anim


def s_mapshop(S, T):
    """The celebration goes too far: Burghi rolls out a sea map as large as a carpet over the ground, plants a deck chair on a small brown spot in the middle of the blue, a flag, a parasol, a name plate; round it paper waves; he strokes his island."""
    P.air("gold49", 1.15)
    hb(O.WOOD(0), None, (0, 6, -.08), (9, 6, .05), bevel=0)
    sea_ = K.pbr("n_mse", (.075, .25, .22), .8, bump=.5, bscale=18)
    n, m = 60, 24
    MP = K.mesh("map", np.zeros((n * m, 3)), OK.grid(n, m), sea_, None)
    BO = [K.tube("mbo", [(0, 0, 0)] * 20, .012, MUST(), None) for _ in range(3)]
    RL = cyl(IVOR(), None, (0, 0, .12), .11, 2.75, (PI / 2, 0, 0), n=40)
    ISL = K.empty("isl", (.55, 5.3, .015))
    a_ = np.linspace(0, 2 * PI, 48, endpoint=False)
    rr = .46 + .06 * np.sin(3 * a_) + .035 * np.sin(5 * a_ + 1)
    K.mesh("isl", np.stack([1.25 * rr * np.cos(a_), .95 * rr * np.sin(a_), 0 * a_ + .012], -1), [tuple(range(48))], K.pbr("n_isl", (.56, .38, .14), .9, bump=.5), ISL)
    K.tube("isl", [(1.25 * q * math.cos(a), .95 * q * math.sin(a), .014) for q, a in zip(list(rr) + [rr[0]], list(a_) + [2 * PI])], .012, LEATHER(), ISL)
    for i in range(3):
        K.tube("dep", [(1.25 * q * (1.18 + .16 * i) * math.cos(a), .95 * q * (1.18 + .16 * i) * math.sin(a), .010) for q, a in zip(list(rr) + [rr[0]], list(a_) + [2 * PI])], .005, IVOR(), ISL)
    CH = K.empty("chr", (.28, .02, 0), ISL)
    for q in (-1, 1):
        hb(O.WOOD(0), CH, (0, q * .19, .22), (.36, .014, .016), (0, .75, 0), bevel=.004)
        hb(O.WOOD(0), CH, (0, q * .16, .20), (.32, .014, .016), (0, -.65, 0), bevel=.004)
    n2 = 12
    a, f = np.meshgrid(np.linspace(0, 1, n2), np.linspace(-1, 1, 7))
    for k in range(3):
        aa, ff = np.meshgrid(np.linspace(0, 1, n2), np.linspace(-1 + 2 * k / 3, -1 + 2 * (k + 1) / 3, 3))
        K.mesh("clo", np.stack([.27 - .56 * aa, .17 * ff, .10 + .38 * aa ** 2 - .05 * np.sin(PI * aa)], -1).reshape(-1, 3), OK.grid(n2, 3), (S0.TOM(), IVOR(), S0.TOM())[k], CH)
    PA = K.empty("par", (.02, .30, 0), ISL)
    cyl(O.WOOD(1), PA, (0, 0, .55), .016, 1.1)
    for k in range(8):
        aa, ff = np.meshgrid(np.linspace(0, 1, 6), np.linspace(PI * k / 4, PI * (k + 1) / 4, 5))
        K.mesh("par", np.stack([.52 * aa * np.cos(ff), .52 * aa * np.sin(ff), 1.16 - .22 * aa ** 1.6], -1).reshape(-1, 3), OK.grid(6, 5), (MUST(), OLIV())[k % 2], PA)
    ball(BRAS(), PA, (0, 0, 1.18), .03)
    CMP = K.empty("cmp", (-1.75, 4.75, .02))
    for k in range(8):
        a = PI * k / 4
        L_ = .30 if k % 2 == 0 else .18
        K.mesh("cmp", np.array([(L_ * math.cos(a), L_ * math.sin(a), 0), (.06 * math.cos(a + .4), .06 * math.sin(a + .4), .004), (0, 0, .004), (.06 * math.cos(a - .4), .06 * math.sin(a - .4), .004)]), [(0, 1, 2), (0, 2, 3)], (S0.TOM() if k == 2 else MUST()), CMP)
    ring(MUST(), CMP, (0, 0, .0), .22, .006)
    WV = [K.tube("wav", [(-2.6 + .62 * i + .12 * j - .24, 4.3 + .52 * k, .014 + .0) if j % 2 == 0 else (-2.6 + .62 * i + .12 * j - .24, 4.36 + .52 * k, .014) for j in range(5)], .006, IVOR(), None) for i in range(9) for k in range(5) if math.hypot((-2.6 + .62 * i - .55) / 1.2, 4.3 + .52 * k - 5.3) > .95 and math.hypot(-2.6 + .62 * i + 1.75, 4.3 + .52 * k - 4.75) > .5]
    WX = [-2.6 + .62 * i for i in range(9) for k in range(5) if math.hypot((-2.6 + .62 * i - .55) / 1.2, 4.3 + .52 * k - 5.3) > .95 and math.hypot(-2.6 + .62 * i + 1.75, 4.3 + .52 * k - 4.75) > .5]
    b = fug(False)
    z = ziad((2.35, 6.9, 0))
    keylight(1.15, (0, 2.8, 1.8))
    H_ = bpy.data.objects["b_head"]
    cyl(K.pbr("n_bsk", (.62, .42, .16), .9, bump=2., bscale=26), H_, (0, 0, .43), .36, .02)
    cyl(K.pbr("n_bsk", (.62, .42, .16), .9, bump=2., bscale=26), H_, (0, 0, .52), .20, .18)
    cyl(S0.TOM(), H_, (0, 0, .46), .205, .05)

    def anim(t, lt, u):
        ro = ease(seg(u, .0, .28))
        x1 = lerp(-2.9, 3.0, ro)
        a, f = np.meshgrid(np.linspace(0, 1, n), np.linspace(0, 1, m))
        X = -3.0 + (x1 + 3.0) * a
        A.put(MP, np.stack([X, 4.05 + 2.7 * f, .008 + .012 * np.sin(4 * X + 2 * f) * np.exp(-((X - x1) / .5) ** 2)], -1).reshape(-1, 3))
        for k, o in enumerate(BO):
            A.pts(o, [(-3.0 + (x1 + 3.0) * j / 19, (4.12, 6.68, 6.60)[k], .02) for j in range(20)])
        RL.location, RL.rotation_euler = (x1 + .06, 5.4, .10), (PI / 2, 0, 0)
        RL.scale = (lerp(1.6, .5, ro), lerp(1.6, .5, ro), 1)
        for i, (o, x) in enumerate(zip(WV, WX)):
            o.location = (.05 * math.sin(2 * t + i), 0, 0 if x < x1 - .3 else -9)
        ISL.scale = (1, 1, 1) if x1 > 1.4 else (.001,) * 3
        CMP.scale = (1, 1, 1) if x1 > -1.3 else (.001,) * 3
        CMP.rotation_euler = (0, 0, .2 * math.sin(2 * t))
        d1, d2 = ease(seg(u, .32, .44)), ease(seg(u, .44, .56))
        CH.location, CH.rotation_euler = (.28, .02, 2.6 * (1 - d1)), (0, 2 * PI * d1, 0)
        CH.scale = (1.1 if d1 > 0 else .001,) * 3
        PA.location, PA.rotation_euler = (.02, .30, 2.9 * (1 - d2)), (.05, .10, 3 * d2)
        PA.scale = (1.0 if d2 > 0 else .001,) * 3
        j = .12 * abs(math.sin(6 * t)) * (u > .6)
        bu(T, t, lt, b, lerp(min(x1 - .45, 1.4) * (1 if u < .28 else 1), -.42, ease(seg(u, .28, .42))), 4.75, lerp(.9, .45, seg(u, .3, .5)), z=.01 + j, look=(.4, -.3 + .4 * (u > .6)), wide=1.15, brow=1.2, tilt=.10 * math.sin(4 * t) * (u > .5), arms=(2.3, lerp(1.7, 2.5, seg(u, .5, .6))), blink=lt - 2.2)
        zi(T, t, z, (.30, -.19, .98, 1.05, .35), (-.22, -.32, 1.34, -.1, .2), 1, yaw=-.55, pitch=.12, tilt=.08, brows=.4 + 1.0 * seg(u, .7, .8), blink=lt - 1.6)
        dolly(ease(u), (-.65, .95, 2.35), (.35, .85, 2.05), (.0, 5.4, .72), (.25, 5.4, .82), lerp(23, 25, u), (-.03, .03))
        return {}
    return anim


def s_ships(S, T):
    """Night-green sea: three old ships and one modern one come from all four sides to one buoy with a sign; they meet, all captains look through telescopes at each other: only water; the island of the map rises for a moment as a mist, Ziad on the mast points, puff, gone."""
    P.air("park49", 1.1)
    n, m = 90, 60
    xx, yy = np.meshgrid(np.linspace(-9, 9, n), np.linspace(2.6, 15, m))
    SEA = K.mesh("sea", np.stack([xx, yy, 0 * xx], -1).reshape(-1, 3), OK.grid(n, m), K.pbr("n_sea", (.030, .17, .15), .22, bump=.4, bscale=9, coat=.4), None)
    def h_(x, y, t):
        return .075 * np.sin(1.3 * x + 1.6 * t) + .055 * np.sin(1.7 * y - 1.3 * t + .6 * x) + .025 * np.sin(3.7 * x + 2.2 * y + 2.6 * t)
    SH = []
    r = random.Random(5)
    for k in range(4):
        E = K.empty("shp", (0, 0, 0))
        sg = (np.linspace(0, 1, 20), np.linspace(-1, 1, 11))
        a, f = np.meshgrid(*sg)
        w = .30 * np.sin(PI * np.clip(a * .82 + .12, 0, 1)) ** .7
        z_ = .42 + .22 * (2 * a - 1) ** 2 - .55 * (1 - np.abs(f) ** 2.2)
        K.mesh("hul", np.stack([1.9 * a - .95, w * f, z_], -1).reshape(-1, 3), OK.grid(20, 11), (O.WOOD(1), LEATHER(), O.WOOD(0), S0.TOM())[k], E)
        hb(O.WOOD(0), E, (0, 0, .36), (.82, .24, .02), bevel=0)
        K.tube("rai", [(1.9 * q - .95, -.30 * math.sin(PI * min(1, max(0, q * .82 + .12))) ** .7, .43 + .22 * (2 * q - 1) ** 2) for q in np.linspace(0, 1, 16)], .018, BRAS(), E)
        if k < 3:
            for j, x in enumerate((-.42, .28)):
                cyl(O.WOOD(1), E, (x, 0, 1.12), .025, 1.6)
                for q, (zc, ww, hh) in enumerate(((.98, .42, .28), (1.55, .32, .22))):
                    aa, ff = np.meshgrid(np.linspace(-1, 1, 10), np.linspace(-1, 1, 8))
                    K.mesh("sai", np.stack([x + .04 + .13 * np.cos(aa * 1.3) * np.cos(ff * 1.2), ww * aa * (1 - .10 * ff), zc + hh * ff], -1).reshape(-1, 3), OK.grid(10, 8), (IVOR(), MUST(), COPP(1))[k], E)
                    cyl(O.WOOD(1), E, (x, 0, zc + hh), .014, 2 * ww, (PI / 2, 0, 0))
        else:
            hb(IVOR(), E, (-.30, 0, .62), (.30, .19, .24), bevel=.03)
            hb(IVOR(), E, (-.30, 0, .98), (.20, .15, .12), bevel=.02)
            for j in range(4):
                cyl(PETR(), E, (-.51 + .14 * j, -.195, .66), .035, .01, (PI / 2, 0, 0))
            cyl(BRAS(), E, (-.55, 0, 1.16), .07, .28)
            cyl(BRAS(), E, (-.20, 0, 1.28), .012, .36)
        c = Crow(k, hat=("cap", "specs", None, "cap")[k])
        T_ = K.empty("tel", (.62, -.02, .92), E)
        cyl(BRAS(), T_, (0, 0, 0), .030, .22, (0, PI / 2, 0))
        cyl(BRAS(), T_, (.14, 0, 0), .038, .10, (0, PI / 2, 0))
        SH.append((E, c, T_))
    BY = K.empty("buy", (.2, 6.2, 0))
    V.lathe("buy", [(0, -.2), (.22, -.1), (.26, .06), (.10, .20), (.06, .52), (0, .52)], S0.TOM(), BY, n=40)
    ball(glow("n_bul", (1, .74, .30), 2.), BY, (0, 0, .58), .05)
    MI = K.empty("mis", (.2, 6.6, 0))
    ms = K.pbr("n_mst", (.60, .46, .24), 1., alpha=.30)
    for i in range(12):
        ball(ms, MI, (r.uniform(-.8, .8), r.uniform(-.2, .2), r.uniform(.05, .35)), (r.uniform(.25, .5), .2, r.uniform(.12, .3)))
    for q, h in ((-.2, .8), (.25, .65)):
        K.tube("mis", [(q, 0, .3), (q + .05, 0, .3 + h * .5), (q + .16, 0, .3 + h)], .04, ms, MI)
        for j in range(5):
            a = PI * j / 4
            K.tube("mis", [(q + .16, 0, .3 + h), (q + .16 + .2 * math.cos(a), 0, .36 + h + .06 * math.sin(a)), (q + .16 + .36 * math.cos(a), 0, .22 + h)], .025, ms, MI, [1, .8, .2])
    z = ziad((-1.55, 4.55, .30))
    RF = K.empty("rft", (-1.55, 4.55, 0))
    V.lathe("brl", [(0, -.22), (.42, -.22), (.50, .05), (.43, .30), (.38, .30), (.36, .05), (0, .02)], O.WOOD(0), RF, n=50)
    for z_ in (-.1, .2):
        ring(BRAS(), RF, (0, 0, z_), .46, .018)
    keylight(1.15, (0, 2.8, 1.8))

    def anim(t, lt, u):
        A.put(SEA, np.stack([xx, yy, h_(xx, yy, t)], -1).reshape(-1, 3))
        e = ease(seg(u, .0, .42))
        P0 = ((-5.2, 7.4), (5.4, 6.0), (2.6, 12.5), (-2.8, 12.0))
        P1 = ((-1.35, 7.1), (1.80, 6.15), (1.50, 8.0), (-.55, 8.6))
        for k, (E, c, T_) in enumerate(SH):
            x, y = lerp(P0[k][0], P1[k][0], e), lerp(P0[k][1], P1[k][1], e)
            hz = float(h_(x, y, t))
            ro = math.atan2(6.4 - P1[k][1], .2 - P1[k][0]) if k != 0 else 0.05
            E.location, E.rotation_euler = (x, y, hz - .08), (.05 * math.sin(1.4 * t + k), .05 * math.sin(1.7 * t + 2 * k), ro)
            bpy.context.view_layer.update()
            p = E.matrix_world @ Vector((.34, 0, .36))
            sc_ = 1.0
            c.put(t, p, ro + PI / 2 if k else .9, .92 * sc_, (.4, 0), .1, 0, 0, -.05, 0, .2 * math.sin(2 * t + k), .7 + .3 * (u > .5))
            T_.rotation_euler = (0, -.05, .25 * math.sin(2 * t + k) * (u > .45))
        BY.location.z = float(h_(.2, 6.2, t))
        BY.rotation_euler = (.10 * math.sin(2 * t), .14 * math.sin(1.7 * t), 0)
        g = ease(seg(u, .46, .56)) * (1 - ease(seg(u, .66, .72)))
        MI.scale = (max(.001, 1.1 * g) * (1 + .6 * seg(u, .66, .72)), 1, max(.001, 1.2 * g))
        MI.location = (.2, 6.9, .0)
        hz = float(h_(-1.55, 4.55, t))
        RF.location, RF.rotation_euler = (-1.55, 4.55, hz + .10), (.03 * math.sin(2 * t), .05 * math.sin(1.6 * t), 0)
        z.location, z.rotation_euler = (-1.55, 4.55, hz - .10), (0, .05 * math.sin(1.6 * t), 0)
        sg_ = ease(seg(u, .72, .80))
        zi(T, t, z, (lerp(.60, .42, sg_), -.20, lerp(1.32, 1.12 + .05 * math.sin(4 * t), sg_), .1, .3), (-.38, -.24, 1.08 + .08 * sg_, -.1, .3), 1, yaw=lerp(.65, .05, sg_), pitch=-.02, brows=1.0, blink=lt - 1.8)
        dolly(ease(u), (-.95, .05, 1.85), (-.25, .35, 1.65), (.05, 6.2, 1.05), (-.10, 6, 1.10), lerp(23, 24, u), (.04, -.04))
        return {}
    return anim


def s_chair(S, T):
    """Burghi in the middle of the empty sea, holding his folding chair over his head, straw hat on; his wheel on a tiny tray; he looks left, right, down: only water; a fish looks up; the crow with the cap lands on the chair above him and lies down in it, parasol up; glug."""
    P.air("gold49", 1.2)
    n, m = 90, 60
    xx, yy = np.meshgrid(np.linspace(-9, 9, n), np.linspace(1.6, 15, m))
    SEA = K.mesh("sea", np.stack([xx, yy, 0 * xx], -1).reshape(-1, 3), OK.grid(n, m), K.pbr("n_sea", (.030, .17, .15), .22, bump=.4, bscale=9, coat=.4), None)
    def h_(x, y, t):
        return .065 * np.sin(1.3 * x + 1.6 * t) + .050 * np.sin(1.7 * y - 1.3 * t + .6 * x) + .02 * np.sin(3.7 * x + 2.2 * y + 2.6 * t)
    ball(glow("n_sun", (1, .70, .28), 1.4), None, (2.6, 24, 2.7), 1.25)
    for i in range(6):
        for j in range(4):
            ball(K.pbr("n_cld", (.74, .56, .32), 1., sss=.2), None, (-9 + 3.6 * i + .7 * j, 22, 4.6 + .5 * (i % 3) + .22 * math.sin(2 * j)), (.75, .4, .30 + .08 * (j % 2)))
    TR = K.empty("try", (0, 0, 0))
    V.lathe("try", [(0, 0), (.42, 0), (.50, .10), (.47, .10), (.40, .03), (0, .03)], BRAS(), TR, n=60)
    b = fug(False)
    H_ = bpy.data.objects["b_head"]
    CH = K.empty("chr", (0, 0, 0))
    for q in (-1, 1):
        hb(O.WOOD(0), CH, (0, q * .23, .20), (.44, .016, .018), (0, .62, 0), bevel=.004)
        hb(O.WOOD(0), CH, (0, q * .19, .19), (.38, .016, .018), (0, -.55, 0), bevel=.004)
    n2 = 12
    for k in range(3):
        aa, ff = np.meshgrid(np.linspace(0, 1, n2), np.linspace(-1 + 2 * k / 3, -1 + 2 * (k + 1) / 3, 3))
        K.mesh("clo", np.stack([.32 - .68 * aa, .20 * ff, .08 + .40 * aa ** 2 - .05 * np.sin(PI * aa)], -1).reshape(-1, 3), OK.grid(n2, 3), (S0.TOM(), IVOR(), S0.TOM())[k], CH)
    C_ = Crow(3, hat="cap")
    PA = K.empty("par", (0, 0, 0))
    cyl(O.WOOD(1), PA, (0, 0, .25), .010, .5)
    for k in range(8):
        aa, ff = np.meshgrid(np.linspace(0, 1, 6), np.linspace(PI * k / 4, PI * (k + 1) / 4, 5))
        K.mesh("par", np.stack([.32 * aa * np.cos(ff), .32 * aa * np.sin(ff), .53 - .13 * aa ** 1.6], -1).reshape(-1, 3), OK.grid(6, 5), (MUST(), OLIV())[k % 2], PA)
    FI = K.empty("fsh", (0, 0, 0))
    ball(COPP(1), FI, (0, 0, 0), (.17, .075, .11))
    K.mesh("tai", np.array([(-.14, 0, 0), (-.32, 0, .11), (-.27, 0, 0), (-.32, 0, -.11)]), [(0, 1, 2, 3)], COPP(1), FI)
    for q in (-1, 1):
        ball(IVOR(), FI, (.09, q * .055, .045), (.040, .030, .042))
        ball(INK(), FI, (.105, q * .080, .050), (.017, .010, .019))
    DP = [(ball(K.pbr("n_dro", (.30, .52, .42), .1, coat=1.), None, (0, 0, -9), .02), i) for i in range(12)]
    keylight(1.15, (0, 2.8, 1.5))
    assert H_

    def anim(t, lt, u):
        A.put(SEA, np.stack([xx, yy, h_(xx, yy, t)], -1).reshape(-1, 3))
        ln = ease(seg(u, .40, .56))
        sk = .42 * ease(seg(u, .60, .98))
        x, y = -.10, 4.9
        hz = float(h_(x, y, t))
        z_ = hz + .02 - sk
        rk = .06 * math.sin(1.7 * t)
        TR.location, TR.rotation_euler = (x, y, z_ - .04), (0, rk, 0)
        lk = (-.8 if u < .14 else .8 if u < .28 else .1)
        bu(T, t, lt, b, x, y, .10 + .45 * (lk if u < .28 else 0), z=z_, look=(lk * .6, .0 if u < .28 else -.6 if u < .42 else .8), wide=1.45, brow=1.4, tilt=rk, arms=(3.0, 3.0), blink=lt - 9)
        cz = z_ + 1.22 - .06 * math.sin(PI * seg(u, .54, .62))
        CH.location, CH.rotation_euler = (x, y - .05, cz), (0, rk, .30)
        p = Vector((3.2, 6.5, 3.4)).lerp(Vector((x - .02, y - .12, cz + .17)), ln)
        C_.put(t, p, -.65 if u < .56 else .55, .95, (.3, -.2 - .3 * (u > .6)), .9, .2 * (.6 < u < .7), 0, -.15 * (u > .58), 0, 0, .55 if u > .7 else .9, 1 - ln, 12 * t)
        pr_ = ease(seg(u, .62, .70))
        PA.location, PA.rotation_euler = (x + .26, y + .02, cz + .10), (0, .15 + rk, t * .3)
        PA.scale = (max(.001, pr_),) * 3
        jp = seg(u, .26, .50)
        fx = lerp(1.95, .95, jp)
        FI.location, FI.rotation_euler = ((fx, 4.35, float(h_(fx, 4.35, t)) - .20 + .75 * math.sin(PI * jp)), (0, 1.2 * (jp - .5), PI)) if 0 < jp < 1 else ((.95, 4.3, float(h_(.95, 4.3, t)) - .02 - .10 * (u < .5)), (0, .75, PI + .5))
        for o, i in DP:
            e = seg(u, .50, .60)
            a = 2 * PI * i / 12
            o.location = (.95 + .4 * e * math.cos(a), 4.35 + .3 * e * math.sin(a), .1 + 1.3 * e - 1.6 * e * e) if 0 < e < 1 else (0, 0, -9)
        dolly(u, (-.65, .35, 1.05), (.35, .05, 1.35), (.15, 5.2, 1.05), (.05, 5.2, 1.08), 24, (.04, -.04))
        return {}
    return anim
