"""FILM 52, scene 3: one bucket.

Lines: 0 Z come on! pour the water, Burghi! | 1 B I poured all of it... and it became steam in the air! | 2 Z because water cools it for a moment... then it comes back! | 3 B and who brings it back? has it got a lighter? | 4 Z this fire does not eat wood... it eats gas! | 5 B and where does this gas come from? | 6 Z from under the ground... and it never stops! | 7 B this is a restaurant that is open day and night! | 8 Z and we spray the guest... and do not close the restaurant!"""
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
SOURCES = []


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f                          # noqa: F841
    return [dict(t0=0, f=live(s_throw)), dict(t0=w(1) - .3, f=live(s_steam)), dict(t0=w(2) - .3, f=live(s_mole)), dict(t0=w(3) - .3, f=live(s_search)),
            dict(t0=w(4) - .3, f=live(s_straw)), dict(t0=w(5) - .3, f=live(s_under)), dict(t0=w(6) - .3, f=live(s_queue)), dict(t0=w(7) - .3, f=live(s_open)),
            dict(t0=w(8) - .3, f=live(s_shower))]


def s_throw(S, T):
    """The run-up: Burghi swings the bucket three times round himself like a hammer thrower; the water leaves in one long tongue; time slows; the great tired fire follows it with his eyes."""
    P.air("nite52", 1.8)
    stars(200, 33, (24, 44))
    PT = Pit((2.4, 11.0), 4.6, 2.4, None, 24, lit=480)
    FL = Flames([p for p in PT.spots(190, 15, .45, (.4, .95)) if math.hypot(p[0] - 2.6, p[1] - 11) > 1.9], 15)
    BZ = Blaze(3.5)
    b, z = burghi(), B0.ziad()
    BK, WA = bucket(None, .80)
    SPL = Splash(70, 2)
    keylight(1.15, (0, 1.9, 1.9))

    def anim(t, lt, u):
        FL.put(t)
        PT.light(t)
        go = u > .56
        e = seg(u, .56, .98)
        BZ.put((2.6, 11.0, -1.55), t, 1, (lerp(-.7, .05, e) if go else -.7, lerp(-.3, -.05, e) + .5 * math.sin(PI * e)), 1.0, lt - 1.9, .5, 0, .45, 0, None, 1., mood=-.25)
        sp = 2 * PI * 3 * seg(u, .10, .56) ** 1.7
        a = sp - .3
        bx, by = -1.55, 5.7
        r = .72
        if u < .10:
            p, rt = (bx, by - .45, .55), 0
        elif not go:
            p, rt = (bx + r * math.sin(a), by - r * math.cos(a), 1.02), a
        else:
            p, rt = (bx + r * .75, by + .25, 1.02), .9
        BK.location = p
        BK.rotation_euler = (0, 0, 0) if u < .10 else (1.15 if not go else 1.5, 0, rt)
        WA.location = (0, 0, 0) if not go else (0, 0, -30)
        bu(T, t, lt, b, bx, by, rt if u > .10 else .1, z=.02 + .05 * abs(math.sin(9 * t)) * (not go), look=(.2, .1) if not go else (.8, .3), wide=1.4 + .3 * go, brow=1.2, tilt=.06, arms=(1.75, 1.75), blink=9)
        SPL.put((bx + .8, by + .2, 1.1), (4.1, 4.6, 3.2), e, .13, 2.3, .30)
        z.location = (-3.0, 6.5, .02)
        c = ease(seg(u, .50, .58))
        zi(T, t, z, (lerp(.34, .62, c), -.34, lerp(1.45, 1.40, c), -.8, .3), (-.30, -.19, .98, 1.05, .35), 1, yaw=.45, lean=.04 * c, brows=1.1, blink=lt - 2.0)
        k = ease(u)
        cam((lerp(-1.4, .1, k), lerp(1.0, .35, k), lerp(1.3, 1.7, k)), (lerp(-1.3, .35, k), 6.2, lerp(1.10, 1.45, k)), lerp(25, 22, k), roll=lerp(-.06, .05, u))
        return {}
    return anim


def s_steam(S, T):
    """A column of steam goes up with a psss and rolls over the rim; out of it comes Burghi with a moustache and a beard of cloud; he turns the bucket over: one single drop; the drop is gone before it lands."""
    P.air("nite52", 1.9)
    stars(160, 34, (24, 44))
    dunes(-.02, 35, (1.2, 7.8), (-14, 14), .04, SCORCH())
    dunes(-.4, 36, (13, 32), (-18, 18), .30, SANDN())
    r = random.Random(5)
    FL = Flames([(r.uniform(-7, 7), r.uniform(8.6, 11.5), -.35, r.uniform(.6, 1.2)) for _ in range(64)], 16)
    K.light("POINT", (0, 8.0, 1.0), 330, (1, .48, .14), .7)
    sm = K.pbr("f_stm", (.62, .54, .38), 1., bump=.5, bscale=3, sss=.2)
    ST = [(ball(sm, None, (0, 0, -30), .1), r.uniform(-1, 1), r.random(), r.uniform(.6, 1.3)) for _ in range(54)]
    b = burghi()
    H_ = bpy.data.objects["b_head"]
    MS = [ball(sm, H_, (q * x, -.285 + abs(x) * .25, .02 - .02 * abs(x)), s_) for q in (-1, 1) for x, s_ in ((.06, .060), (.14, .055), (.21, .040))] + [ball(sm, H_, (.05 * i - .05, -.27, -.12 - .03 * (i == 1)), .062) for i in range(3)]
    BK, _ = bucket(None, .80, False)
    DR = ball(K.pbr("f_wat", (.10, .33, .24), .06, alpha=.8, coat=1.), None, (0, 0, -30), .035)
    PF = [(ball(sm, None, (0, 0, -30), .1), i) for i in range(5)]
    keylight(1.25, (0, 1.9, 1.8))

    def anim(t, lt, u):
        FL.put(t)
        for o, x, p, k in ST:
            e = seg(u, .02 + .20 * p, .42 + .30 * p)
            on = 0 < e < 1
            o.location = (.4 + 1.5 * x * (.3 + e) + .3 * math.sin(4 * e + 9 * p), 7.9 - 2.6 * e * p, .1 + 3.6 * e ** .7 * (.4 + .6 * p)) if on else (0, 0, -30)
            o.scale = (k * (.16 + .75 * e) * (1 - e ** 5),) * 3
        c = ease(seg(u, .34, .52))
        bx, by = lerp(.6, -.35, c), lerp(7.3, 5.0, c)
        tv = ease(seg(u, .60, .68))
        bu(T, t, lt, b, bx, by, .1, z=.02 + .05 * abs(math.sin(9 * t)) * (c < 1), look=(.3 * tv, -.4 * tv), wide=1.5, brow=1.1, tilt=.05 * math.sin(4 * t), nod=.10 * tv, arms=(lerp(1.7, 2.0, tv), 1.65), blink=lt - 2.9)
        for i, o in enumerate(MS):
            o.scale = (.058 * (1 + .12 * math.sin(3 * t + i)),) * 3
        BK.location, BK.rotation_euler = (bx + .60, by - .10, lerp(.55, 1.55, tv)), (0, lerp(0, PI * .92, tv), 0)
        e = seg(u, .74, .84)
        DR.location = (bx + .62, by - .10, lerp(1.18, .30, e ** 2)) if 0 < e < 1 else (0, 0, -30)
        for o, i in PF:
            q = seg(u, .84, .98)
            o.location = (bx + .62 + .10 * (i - 2) * q, by - .15, .30 + .5 * q * (1 + .2 * i)) if 0 < q < 1 else (0, 0, -30)
            o.scale = (.04 + .07 * q * (1 - q) * 3,) * 3
        dolly(ease(u), (.55, .45, 1.55), (-.05, 1.15, 1.40), (.35, 6, 1.45), (.0, 6, 1.18), lerp(23, 27, u), (.05, -.04))
        return {}
    return anim


def s_mole(S, T):
    """Six holes in the scorched ground like at a fair; a small flame looks out of one; Ziad waters it: it ducks, a grey puff; it looks out of the next, tongue out; faster and faster; at last all six are out and the watering can is empty."""
    P.air("nite52", 1.9)
    stars(160, 37, (24, 44))
    dunes(0, 38, (1.2, 30), (-16, 16), .05, SCORCH())
    HO = [(-1.25 + .95 * (i % 3) + .22 * (i // 3), 4.9 + 1.05 * (i // 3)) for i in range(6)]
    for x, y in HO:
        ring(K.pbr("f_ho", (.12, .055, .022), .95, bump=1.2, bscale=9), None, (x, y, .02), .27, .085)
        cyl(INK(), None, (x, y, .035), .25, .03, n=50)
        cyl(FM(0), None, (x, y, .055), .17, .012, n=50)
    BZ = [Blaze(.72, bags=False) for _ in range(6)]
    z = B0.ziad()
    CN = K.empty("can", (0, 0, 0))
    cyl(OLIV(), CN, (0, 0, 0), .15, .28, n=50, bevel=.02)
    K.tube("can", [(-.13, 0, -.06), (-.30, 0, .04), (-.42, 0, .17)], .030, OLIV(), CN)
    V.lathe("can", [(.03, 0), (.075, .06), (.07, .07), (0, .07)], BRAS(), CN, n=30).location = (-.43, 0, .17)
    K.tube("can", [(.13, 0, .10), (.27, 0, .12), (.26, 0, -.05), (.14, 0, -.08)], .016, BRAS(), CN)
    wm = K.pbr("f_wat", (.10, .33, .24), .06, alpha=.8, coat=1.)
    DP = [(ball(wm, None, (0, 0, -30), .02), i / 26, (i * .618) % 1) for i in range(26)]
    SM = [ball(K.pbr("f_stm", (.62, .54, .38), 1., bump=.5, bscale=3, sss=.2), None, (0, 0, -30), .1) for _ in range(8)]
    HT = [(.08, .28, 0), (.28, .44, 4), (.44, .56, 2), (.56, .66, 3), (.66, .74, 1), (.74, .82, 5)]
    keylight(1.25, (0, 1.9, 1.9))

    def anim(t, lt, u):
        cur = next((h for h in HT if h[0] <= u < h[1]), None)
        hit = None
        al = ease(seg(u, .84, .92))
        for i, B in enumerate(BZ):
            up = 0.
            for a, c, j in HT:
                if j == i and a <= u < c:
                    w = (u - a) / (c - a)
                    up = ease(seg(w, 0, .25)) * (1 - ease(seg(w, .70, .85)))
                    if w > .45:
                        hit = (i, w)
            up = max(up, al * (1 + .12 * math.sin(9 * t + 2 * i)))
            B.put((*HO[i], lerp(-1.0, .02, up)), t + i, 1, (.4, .5) if not al else (.3, .4), 1.3, 9, .1 - .5 * al, .55 * al * abs(math.sin(8 * t + i)), .02, 0, None, mood=.9)
        tg = HO[cur[2]] if cur else (HO[2] if not al else HO[2])
        w = ((u - cur[0]) / (cur[1] - cur[0])) if cur else 0
        px = lerp(tg[0] + .95, tg[0] + .82, w)
        py = tg[1] + .05
        zx = min(2.35, max(.55, px + .75))
        z.location = (lerp(1.3, zx, .85), py + .30, .02 + .04 * abs(math.sin(14 * t)) * (not al))
        pr = seg(w, .30, .45) * (cur is not None) * (1 - seg(w, .80, .95))
        zi(T, t, z, (.34, -.30, 1.25, -.5, .3), (-.60, -.34, 1.16 + .10 * pr, -.2, .2), 1, yaw=-.45 + .4 * al, pitch=-.16, lean=.05, brows=1.0, blink=lt - 2.4)
        z.rotation_euler = (0, 0, -.35)
        M_ = Matrix.Translation(z.location) @ Matrix.Rotation(-.35, 4, "Z")
        p = M_ @ Vector((-.66, -.36, 1.13 + .10 * pr))
        CN.location, CN.rotation_euler = p, (0, -.75 * pr - 1.6 * al, -.2)
        sp = p + Vector((-.52, -.02, .02 - .16 * pr))
        for o, f, c in DP:
            e = (2.4 * t + f) % 1
            o.location = sp.lerp(Vector((tg[0] + .12 * (c - .5), tg[1] - .1, .35)), e) + Vector((.05 * (c - .5), .04 * math.sin(20 * c), .10 * e * (1 - e))) if pr > .5 else (0, 0, -30)
            o.scale = (.018, .018, .032)
        for j, o in enumerate(SM):
            if hit:
                q = seg(hit[1], .45, 1.0)
                h = HO[hit[0]]
                o.location = (h[0] + .10 * math.sin(2.4 * j) * (1 + q), h[1] - .15, .35 + 1.0 * q * (.4 + .09 * j))
                o.scale = ((.05 + .12 * math.sin(PI * q)),) * 3
            else:
                o.location = (0, 0, -30)
        dolly(ease(u), (-.35, .55, 2.45), (.15, .75, 2.05), (.05, 5.4, .55), (.10, 5.6, .72), lerp(23, 25, u), (-.05, .05))
        return {}
    return anim


def s_search(S, T):
    """Burghi as a detective with a lamp: the great fire has to turn out his pockets of flame; nothing: no match, no lighter; he shrugs with both hands of fire; Burghi looks under his own helmet: there is the lighter? no, a boiled egg."""
    P.air("nite52", 1.9)
    stars(160, 39, (24, 44))
    dunes(0, 40, (1.2, 30), (-16, 16), .06, SCORCH())
    BZ = Blaze(1.95)
    PK = [K.mesh("pok", np.zeros((60, 3)), OK.grid(10, 6), K.pbr("f_pok", (.70, .55, .30), .9, bump=.6, bscale=40), None) for _ in range(2)]
    X, V_ = np.meshgrid(np.linspace(-1, 1, 10), np.linspace(0, 1, 6))
    b = burghi()
    LM = K.empty("lam", (0, 0, 0))
    cyl(BRAS(), LM, (0, 0, 0), .045, .26, (0, PI / 2, 0), n=30)
    V.lathe("lam", [(.045, 0), (.10, .09), (.095, .10), (0, .085)], BRAS(), LM, n=40).rotation_euler = (0, PI / 2, 0)
    SL = K.light("SPOT", (0, 0, 0), 520, (1, .86, .58), .05, None, None, 34, .4)
    EG = ball(IVOR(), None, (0, 0, -30), (.10, .10, .135))
    FLL = K.light("POINT", (1.4, 4.9, 1.0), 130, (1, .5, .15), .4)
    keylight(1.1, (0, 1.9, 1.9))

    def anim(t, lt, u):
        a = ease(seg(u, .14, .30))
        sh = ease(seg(u, .50, .60)) * (1 - ease(seg(u, .92, 1.0)))
        FLL.data.energy = 130 * (1 + .15 * math.sin(12 * t))
        h = [(q * lerp(lerp(.55, .47, a), .66, sh), lerp(-.16, -.34, a), lerp(lerp(.22, .20, a), .66 + .03 * math.sin(6 * t), sh)) for q in (-1, 1)]
        BZ.put((1.25, 6.3, .0), t, 1, (-.6, -.25), 1.15, lt - 2.1, lerp(.5, -.9, sh), 0, .28, 0, h, 1.05, .03 * math.sin(3 * t), mood=lerp(-.2, .1, sh))
        for j, o in enumerate(PK):
            q = -1 if j == 0 else 1
            ln = .34 * a
            A.put(o, np.stack([1.25 + q * (.72 + .30 * V_ * ln / .34) + .10 * X * (1 + .5 * V_), 5.42 - .10 * V_ + .02 * np.cos(9 * X), .55 - ln * V_ * (1 - .25 * X * X) + .02 * np.sin(8 * t + 3 * X) * V_], -1).reshape(-1, 3) if a > 0 else np.zeros((60, 3)) + np.array([0, 0, -30 + 0]))
        sc = .35 * math.sin(3.2 * t) * (u < .5)
        eg = ease(seg(u, .66, .76))
        bx = -1.25
        bu(T, t, lt, b, bx, 5.3, .65 - .35 * eg, z=.02, look=(.7, .2 + sc) if u < .66 else (.0, .9), wide=1.4, brow=1.1 - 1.4 * (u < .5), tilt=.05 * math.sin(3 * t), arms=(1.85 + .4 * sc, 1.6 + 1.0 * eg), blink=lt - 2.6)
        LM.location = (bx + .55, 5.05, 1.12 + .10 * sc)
        LM.rotation_euler = (0, -.10 - .5 * sc, .30)
        SL.location = (bx + .72, 5.0, 1.14 + .1 * sc)
        SL.rotation_euler = (Vector((1.25, 6.0, .9 + 1.0 * sc)) - Vector(SL.location)).to_track_quat("-Z", "Y").to_euler()
        EG.location = (bx + .02, 5.15, 1.62 + .22 * eg + .03 * math.sin(14 * t) * (eg == 1)) if eg > 0 else (0, 0, -30)
        dolly(ease(u), (-.75, .75, 1.45), (.25, 1.05, 1.50), (.05, 6, 1.10), (.10, 6, 1.18), lerp(24, 26, u), (-.05, .05))
        return {}
    return anim


def s_straw(S, T):
    """Dinner: Ziad offers a log on a silver plate; the fire sniffs, pushes the plate away with one finger, pulls a straw as thick as a pipe out of the ground, and sips: green bubbles run up the straw; he grows a head taller and sighs."""
    P.air("nite52", 1.9)
    stars(160, 41, (24, 44))
    dunes(0, 42, (1.2, 30), (-16, 16), .06, SCORCH())
    BZ = Blaze(1.85)
    PL_ = K.empty("pla", (0, 0, 0))
    V.lathe("pla", [(0, 0), (.30, .0), (.44, .05), (.43, .065), (.29, .02), (0, .02)], STEEL(), PL_, n=70)
    cyl(BARK(), PL_, (0, 0, .13), .105, .56, (0, PI / 2, .2), n=30, bevel=.01)
    for q in (-1, 1):
        cyl(O.WOOD(2), PL_, (q * .283 * math.cos(.2), q * .283 * math.sin(.2), .13), .095, .01, (0, PI / 2, .2), n=30)
    ST = K.tube("str", [(0, 0, 0)] * 6, .075, K.pbr("f_str", (.70, .60, .34), .1, alpha=.32, coat=1.), None)
    gm = K.pbr("f_gas", (.30, .44, .10), .2, emit=(.42, .62, .10), es=.30, coat=.6)
    BB = [(ball(gm, None, (0, 0, -30), .05), i / 16, (i * .618) % 1) for i in range(16)]
    z = B0.ziad()
    FLL = K.light("POINT", (1.2, 4.9, .9), 140, (1, .5, .15), .4)
    keylight(1.15, (0, 1.9, 1.9))

    def anim(t, lt, u):
        push = ease(seg(u, .28, .40))
        pull = ease(seg(u, .46, .58))
        sip = seg(u, .60, .92)
        gr = 1 + .22 * ease(seg(u, .62, .95))
        FLL.data.energy = 140 * gr * (1 + .15 * math.sin(12 * t))
        x0 = 1.15
        hd = [(-.55, -.20, .22), (.55, -.20, .22)]
        hd[0] = (lerp(lerp(-.55, -.62, push), -.40, pull), lerp(lerp(-.20, -.44, seg(u, .22, .28)), -.60, pull), lerp(.42, .34, pull))
        BZ.put((x0, 6.3, 0), t, gr, (lerp(-.7, -.1, pull), -.35), 1.05 + .3 * pull, lt - 1.6, .7 - 1.0 * pull, 0, .35, .10 * (sip > 0) * (sip < 1), hd, 1 + .08 * math.sin(9 * t) * (0 < sip < 1), mood=-.7 if u < .5 else .4)
        px = lerp(.05, -.62, push)
        z.location = (px - .95, 5.7, .02)
        zi(T, t, z, (.56, -.42, 1.02, .9, .1), (.10, -.44, 1.02, .9, .1), 1, yaw=.35 - .2 * push, pitch=-.03, lean=-.04 * push, brows=1.0, blink=lt - 2.5)
        PL_.location, PL_.rotation_euler = (px - .55, 5.12, 1.06), (0, -.12 * push * (1 - push) * 4, .1)
        top = Vector((x0 - .06, 5.28, .43 * gr))
        lo = Vector((x0 - .75, 4.85, lerp(-1.2, -.12, 1)))
        P5 = [lo, lo + Vector((0, 0, .35)), lo + Vector((.05, .03, .66)), lo + Vector((.22, .12, .80)), top + Vector((-.25, -.10, .02)), top]
        A.pts(ST, [q_ + Vector((0, 0, lerp(-1.7, 0, pull))) for q_ in P5])
        for o, f, c in BB:
            e = (1.1 * t + f) % 1
            s_ = e * 5
            i = min(4, int(s_))
            p = P5[i].lerp(P5[i + 1], s_ - i)
            o.location = p + Vector((.02 * (c - .5), -.03, .02 * (c - .5))) if 0 < sip else (0, 0, -30)
            o.scale = (.050 + .012 * c,) * 3
        dolly(ease(u), (-.25, .85, 1.35), (.45, .95, 1.45), (-.05, 6, 1.10), (.25, 6, 1.15), lerp(25, 26, u), (.05, -.05))
        return {}
    return anim


def s_under(S, T):
    """The camera sinks through the floor of the hole into the rock: cracks like rivers seen from the air; in them green bubbles hurry upwards; Burghi hangs head down out of a crack with a lamp and looks round."""
    P.air("pit52", 1.6)
    rk = K.pbr("f_rck", (.24, .135, .058), .95, bump=1.6, bscale=2.4, col2=(.13, .068, .030), cscale=1.1)
    n, m = 90, 60
    X, Z_ = np.meshgrid(np.linspace(-6, 6, n), np.linspace(-3.5, 4.5, m))
    Y = 8.4 + .20 * np.sin(1.3 * X + 2 * Z_) + .14 * np.sin(3.3 * Z_ - 1.1 * X)
    K.mesh("rck", np.stack([X, Y, Z_], -1).reshape(-1, 3), OK.grid(n, m), rk, None)
    dk = K.pbr("f_crk", (.020, .014, .008), 1.)
    PTH = [[(-3.6, -2.6), (-2.9, -1.4), (-2.4, -.2), (-1.5, .8), (-1.1, 2.0), (-.6, 3.4)], [(-.4, -3.0), (-.1, -1.6), (.35, -.4), (.2, .8), (-.2, 1.9), (-.4, 3.4)], [(3.2, -2.8), (2.9, -1.5), (2.0, -.5), (1.6, .6), (.8, 1.8), (.3, 3.4)], [(2.9, -1.5), (3.5, -.3), (3.4, 1.0), (3.9, 2.4), (3.8, 3.2), (3.7, 4.2)]]
    for P_ in PTH:
        o = K.tube("crk", [(x, 8.02, z_) for x, z_ in P_], .23, dk, None, [1.2, .9, 1.1, .85, 1.0, 1.2])
        o.scale.y, o.location.y = .25, 8.02 * .75
    gm = K.pbr("f_gas", (.30, .44, .10), .2, emit=(.42, .62, .10), es=.30, coat=.6)
    r = random.Random(8)
    BB = [(ball(gm, None, (0, 0, -30), .05), PTH[i % 4], r.random(), r.uniform(.05, .11), r.uniform(.7, 1.2), r.uniform(-1, 1)) for i in range(84)]
    b = burghi()
    LI = K.light("POINT", (0, 0, 0), 120, (1, .78, .42), .1)
    LN = ball(glow("f_blb", (1, .78, .42), 1.8), None, (0, 0, 0), .07)
    FL = Flames([(x, 7.2, 3.3 + .1 * math.sin(3 * x), .55) for x in np.linspace(-5, 5, 26)], 17)
    K.light("POINT", (0, 6.2, 3.6), 220, (1, .48, .14), .6)
    K.light("POINT", (0, 5.0, -1.4), 90, (.85, 1, .45), .8)
    keylight(.9, (0, 1.9, 1.4))

    def anim(t, lt, u):
        FL.put(t)
        for o, P_, p, s, v, c in BB:
            e = (.20 * v * t + p) % 1
            q = e * 5
            i = min(4, int(q))
            x, z_ = (lerp(P_[i][k], P_[i + 1][k], q - i) for k in (0, 1))
            o.location = (x + .09 * c + .03 * math.sin(6 * t + 9 * p), 7.70 - .05 * abs(c), z_)
            o.scale = (s * (1 + .10 * math.sin(8 * t + 9 * p)),) * 3
        d = ease(seg(u, .25, .50))
        sw = .14 * math.sin(2.6 * t)
        b.location, b.rotation_euler = (-1.0 + .5 * sw, 6.7, lerp(4.6, 2.30, d)), (0, PI + sw, -.2)
        from cast import act
        act(t, T.amp(t, "B"), look=(-.6 * math.sin(2 * t), .2), wide=1.5, brow=1.1, tilt=.15 * math.sin(2 * t), arms=(2.3, 1.7), blink=lt - 2.0)
        LN.location = (-1.48 + .6 * sw, 6.5, lerp(3.6, 1.22, d))
        LI.location = Vector(LN.location) + Vector((0, -.3, 0))
        k = ease(u)
        cam((lerp(.6, -.25, k), lerp(.8, 1.2, k), lerp(2.9, .75, k)), (lerp(.3, -.15, k), 8, lerp(2.9, .70, k)), lerp(23, 25, k), roll=lerp(.07, -.05, u))
        return {}
    return anim


def s_queue(S, T):
    """Deep down: a spiral stair in the rock, and on it a queue without an end: bubbles of gas with faces and little numbers in their hands; each waits, each goes one step up; new ones come through a door at the bottom, always."""
    P.air("pit52", 1.9)
    rk = K.pbr("f_rck", (.24, .135, .058), .95, bump=1.6, bscale=2.4, col2=(.13, .068, .030), cscale=1.1)
    hb(rk, None, (0, 9.8, 1.5), (8, .2, 4.5), bevel=0)
    st = K.pbr("f_stp", (.34, .20, .085), .9, bump=.9, bscale=9)
    N = 30

    def way(s):
        """Place on the stair, s = 0 below .. 1 above: a big zig-zag that gets smaller upwards."""
        q = s * 3
        i = min(2, int(q))
        f = q - i
        x = lerp(-3.1, 3.1, f) if i % 2 == 0 else lerp(3.1, -3.1, f)
        return Vector((x * (1 - .06 * i), 6.2 + .95 * i, -.35 + 1.28 * (i + f)))
    for i in range(3 * N):
        p = way((i + .5) / (3 * N))
        hb(st, None, (p.x, p.y, p.z - .16), (.125, .36, .15), bevel=.012)
    DR = K.empty("dor", (-3.75, 6.2, -.35))
    cyl(INK(), DR, (0, .32, .48), .42, .04, (PI / 2, 0, 0), n=50)
    ring(BRAS(), DR, (0, .28, .48), .43, .05, (PI / 2, 0, 0))
    gm = [K.pbr("f_gb%d" % i, c, .15, emit=c, es=.22, coat=1.) for i, c in enumerate(((.30, .44, .10), (.44, .44, .09), (.18, .38, .14)))]
    G_ = []
    for i in range(40):
        E = K.empty("gas", (0, 0, 0))
        s = .20 + .035 * math.sin(5 * i)
        ball(gm[i % 3], E, (0, 0, s), s)
        e = Eyes(E, (0, -s * .88, s * 1.15), .72, .075)
        hb((IVOR(), MUST())[i % 2], E, (s * .8, -s * .65, s * .75), (.055, .006, .040), (0, .2, 0), bevel=.004)
        G_.append((E, e, i))
    for x, z_ in ((-2.2, 1.6), (2.0, 3.0), (0, .6)):
        K.light("POINT", (x, 5.0, z_), 110, (1, .78, .44), .3)
    b = burghi()
    keylight(1.2, (0, 1.9, 1.7))

    def anim(t, lt, u):
        sp = .55 * t
        for E, e, i in G_:
            s = ((i + sp) / 40) % 1
            fr = (i + sp) * 90 / 40 % 1
            p = way(s)
            E.location = (p.x, p.y - .02, p.z - .01 + .10 * abs(math.sin(PI * fr)))
            k = 1 - .10 * abs(math.cos(PI * fr))
            E.scale = (1 / math.sqrt(k), 1 / math.sqrt(k), k)
            d = 1 if int(s * 3) % 2 == 0 else -1
            e.put((.6 * d, .25), 1.1, t + .7 * i, .2 * math.sin(i))
        dolly(ease(u), (-.9, .10, .85), (.55, .35, 2.25), (-.55, 7, .75), (.25, 7, 1.95), lerp(22, 23, u), (-.06, .06))
        bu(T, t, lt, b, 2.85, 4.9, -.6, z=.0, look=(-.5, .6), wide=1.5, brow=1.1, tilt=.05 * math.sin(3 * t), arms=(1.6, 2.2), blink=lt - 2.0)
        return {}
    return anim


def s_open(S, T):
    """The hole with a sign of lamps over it; the great fire sits at the edge with a napkin and a fork; sun and moon chase each other over the sky like balls of a juggler; the plate is never empty; Burghi in the queue with a tray."""
    P.air("nite52", 1.9)
    stars(180, 43, (24, 44))
    dunes(-.02, 44, (1.2, 34), (-18, 18), .16, SANDN())
    BZ = Blaze(1.9)
    NP = K.mesh("nap", [(-.26, 0, .06), (.26, 0, .06), (.16, -.05, -.20), (0, -.07, -.32), (-.16, -.05, -.20)], [(0, 1, 2, 3, 4)], IVOR(), None, smooth=False)
    ring(IVOR(), NP, (0, .10, .06), .27, .022).scale.y = .4
    TB = K.empty("tab", (0, 0, 0))
    hb(O.WOOD(1), TB, (0, 0, .50), (.95, .34, .035), bevel=.01)
    for x in (-.80, .80):
        hb(O.WOOD(1), TB, (x, 0, .24), (.04, .24, .24), bevel=.01)
    V.lathe("plt", [(0, 0), (.20, .0), (.31, .05), (.30, .06), (.19, .02), (0, .02)], IVOR(), TB, n=60).location = (0, 0, .535)
    gm = K.pbr("f_gas", (.30, .44, .10), .2, emit=(.42, .62, .10), es=.30, coat=.6)
    BB = [ball(gm, None, (0, 0, -30), .1) for _ in range(9)]
    FK = K.empty("frk", (0, 0, 0))
    cyl(STEEL(), FK, (0, 0, .10), .016, .40, n=14)
    for i in range(3):
        cyl(STEEL(), FK, (-.045 + .045 * i, 0, .38), .010, .18, n=12)
    hb(STEEL(), FK, (0, 0, .29), (.055, .010, .018), bevel=.004)
    SG = K.empty("sgn", (-2.55, 8.6, 2.62))
    hb(LEATHER(), SG, (0, .06, 0), (1.55, .05, .46), bevel=.08)
    for q in (-1, 1):
        cyl(LEATHER(), SG, (q * 1.3, .06, -1.75), .045, 2.7, n=20)
    BU = [ball(glow("f_blb", (1, .78, .42), 1.8), SG, (1.45 * math.cos(a) / max(abs(math.cos(a)), abs(math.sin(a)) * 1.0), 0, .37 * math.sin(a) / max(abs(math.cos(a)), abs(math.sin(a)))), .034) for a in np.linspace(0, 2 * PI, 33)[:-1]]
    V.digits("مطعم مفتوح", glow("f_neo", (1, .60, .14), 1.7), .52, .02, .004, SG, (0, -.01, -.17))
    SU = ball(glow("f_sun", (1, .64, .16), 1.5), None, (0, 0, 0), 1.0)
    MN = ball(glow("f_mon", (.86, .80, .55), .95), None, (0, 0, 0), .8)
    LS = K.light("SUN", (0, 0, 9), 0, (1, .80, .50), .05, (0, 6, 0))
    b = burghi()
    TY = K.empty("try", (0, 0, 0))
    hb(BRAS(), TY, (0, 0, 0), (.26, .18, .014), bevel=.01)
    cyl(IVOR(), TY, (.05, 0, .07), .06, .12, n=30)
    keylight(1.15, (0, 1.9, 1.9))

    def anim(t, lt, u):
        a = 2.6 * t
        SU.location = (13 * math.cos(a), 30, 1.0 + 11 * math.sin(a))
        MN.location = (13 * math.cos(a + PI), 30, 1.0 + 11 * math.sin(a + PI))
        LS.data.energy = 2.2 * max(0, math.sin(a))
        c = (1.4 * t) % 1
        up = math.sin(PI * c)
        x0 = 1.1
        TB.location = (x0, 5.45, 0)
        BZ.put((x0, 6.6, .0), t, 1 + .03 * math.sin(8 * t), (-.1, -.5), 1.1, lt - 2.0, .3, 0, .22, .30 * up, ((.42, -.62, .42), (-.34, -.62, lerp(.36, .52, up))), 1., mood=.3)
        NP.location = (x0, 5.42, .92)
        FK.location, FK.rotation_euler = (x0 - .64, 5.35, lerp(.62, .98, up)), (0, lerp(1.0, .55, up), 0)
        for i, o in enumerate(BB):
            q = ((1.4 * t) + i) % 9 / 9
            o.location = (lerp(-2.6, x0, q), 5.35, .68 + .06 * math.sin(5 * t + i)) if q < .97 else (x0 - .3, 5.3, .95)
            o.scale = (.095 * (1 - .3 * (q > .9)),) * 3
        for i, o in enumerate(BU):
            o.scale = (.040 if (i + int(6 * t)) % 3 else .022,) * 3
        bu(T, t, lt, b, -1.85, 5.9, .45, z=.02 + .05 * abs(math.sin(7 * t)), look=(.7, .3), wide=1.4, brow=1.0, tilt=.07 * math.sin(4 * t), arms=(1.85, 1.6), blink=lt - 1.7)
        TY.location, TY.rotation_euler = (-1.30, 5.55, 1.13 + .02 * math.sin(7 * t)), (0, .04 * math.sin(4 * t), .3)
        dolly(ease(u), (.25, .45, 1.25), (-.25, .05, 1.55), (.15, 6, 1.45), (.05, 6, 1.65), lerp(24, 22, u), (.05, -.05))
        return {}
    return anim


def s_shower(S, T):
    """Ziad with the hose, full jet: the great fire enjoys it: a shower cap, a long brush for the back, a yellow duck on his shoulder; he hums; Ziad lets the hose sink and looks straight at us."""
    P.air("nite52", 1.9)
    stars(160, 45, (24, 44))
    dunes(0, 46, (1.2, 30), (-16, 16), .06, SCORCH())
    BZ = Blaze(2.1)
    CP = K.empty("shc", (0, 0, 0))
    V.lathe("shc", [(.345, 0), (.42, .05), (.40, .20), (.27, .34), (.10, .40), (0, .405)], K.pbr("f_shc", (.70, .52, .12), .35, coat=.5), CP, n=90, wave=.05, k=16)
    ring(MUST(), CP, (0, 0, .015), .36, .03)
    BR = K.empty("brs", (0, 0, 0))
    cyl(O.WOOD(2), BR, (0, 0, .35), .024, .95, n=20)
    hb(O.WOOD(1), BR, (0, 0, .90), (.09, .045, .17), bevel=.02)
    for i in range(18):
        cyl(IVOR(), BR, (-.05 + .05 * (i % 3), -.09, .78 + .045 * (i // 3)), .010, .10, (PI / 2, 0, 0), n=8)
    DK = K.empty("duk", (0, 0, 0))
    ball(BRAS(), DK, (0, 0, .09), (.17, .12, .11))
    ball(BRAS(), DK, (-.12, 0, .24), .080)
    ball(LAVA(), DK, (-.215, 0, .225), (.05, .035, .015))
    ball(INK(), DK, (-.155, -.068, .26), .014)
    z = B0.ziad()
    NZ = K.empty("noz", (0, 0, 0))
    cyl(BRAS(), NZ, (.10, 0, 0), .045, .34, (0, PI / 2, 0), n=30)
    HS = K.tube("hos", [(0, 0, 0)] * 9, .045, OLIV(), None)
    wm = K.pbr("f_wat", (.10, .33, .24), .06, alpha=.8, coat=1.)
    r = random.Random(3)
    WD = [(ball(wm, None, (0, 0, -30), .03), i / 110, r.gauss(0, 1), r.gauss(0, 1)) for i in range(110)]
    sm = K.pbr("f_stm", (.62, .54, .38), 1., bump=.5, bscale=3, sss=.2)
    SM = [(ball(sm, None, (0, 0, -30), .1), i / 14, (i * .618) % 1) for i in range(14)]
    FLL = K.light("POINT", (1.4, 4.8, .9), 130, (1, .5, .15), .4)
    keylight(1.2, (0, 1.9, 1.9))

    def anim(t, lt, u):
        off = ease(seg(u, .56, .68))
        s = math.sin(5 * t)
        x0 = 1.45
        FLL.data.energy = 130 * (1 + .15 * math.sin(12 * t))
        BZ.put((x0, 6.4, 0), t, 1 + .02 * s, (.0, .5), .9, .05, -.6, .18 * abs(math.sin(4 * t)), .55, 0, ((.50, -.40, .62 + .06 * s), (-.60, -.20, .30)), 1.05, .05 * s, mood=1.)
        CP.location, CP.rotation_euler, CP.scale = (x0 + .10 * s, 6.28, 1.92), (0, .06 * s, 0), (1.35,) * 3
        BR.location, BR.rotation_euler = (x0 + 1.05, 5.52, 1.10 + .13 * s), (0, -.75, 0)
        DK.location, DK.rotation_euler = (x0 - .82, 5.9, 1.05 + .03 * s), (0, .10 * s, 0)
        z.location = (-1.65, 5.4, .02)
        zi(T, t, z, (.42, -.40, lerp(1.10, .92, off), lerp(-.3, .6, off), .2), (lerp(.10, -.30, off), lerp(-.42, -.19, off), lerp(1.04, .98, off), lerp(-.2, 1.05, off), .2), 1, yaw=.50 * (1 - off), pitch=.0, tilt=.06 * off, lean=.03, brows=lerp(1.1, .4, off), blink=lt - 2.9)
        n = Vector((-1.20, 4.97, lerp(1.10, .90, off)))
        NZ.location, NZ.rotation_euler = n, (0, lerp(-.25, 1.0, off), .25)
        A.pts(HS, [Vector((-5.5 + .5 * i, 5.2 + .15 * math.sin(i), .06)).lerp(n, (i / 8) ** 2.4) for i in range(9)])
        jet = 1 - off
        for o, f, a, c in WD:
            e = (1.7 * t + f) % 1
            p = n + Vector((.28, .05, .08)) + Vector((2.0 * e, .95 * e, 1.15 * e - .75 * e * e)) + Vector((a, c, a * c)) * (.02 + .10 * e * e)
            if off > .5:
                p = n + Vector((.18, .0, -.22 - .6 * e)) + Vector((.02 * a, .02 * c, 0))
            o.location = p if off < .02 or (off > .5 and f < .07) else (0, 0, -30)
            o.scale = (.045 * (.6 + .7 * e),) * 3
        for o, f, c in SM:
            e = (.7 * t + f) % 1
            o.location = (x0 - .5 + .9 * (c - .5), 5.55, 1.1 + 1.7 * e) if jet > .5 else (0, 0, -30)
            o.scale = (.05 + .16 * math.sin(PI * e),) * 3
        dolly(ease(u), (.45, .35, 1.40), (-.55, .95, 1.50), (.10, 6, 1.20), (-.25, 6, 1.28), lerp(23, 26, u), (.05, -.04))
        return {}
    return anim
