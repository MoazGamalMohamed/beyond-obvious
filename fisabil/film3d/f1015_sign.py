"""FILM 10, scene 15: the sea is back, and so is the sign. The fish has paid with a bubble; a question for the viewers; and a forest that is one tree.

Lines: 0 B this is my sea! Blue, salty, and in its place! | 1 Z and who gave it back? | 2 B of course... the management of the hotel! | (a wave lays the old sign on the doorstep) | 3 B my sign! Five million years... and still crooked! | 4 Z and the fish? | 5 B she has paid her bill. With a bubble!
6 Z and you, if you stood on the bottom, what would you take with you? | 7 B tell us in the comments! And follow us, rooms are limited! | 8 Z and in the next film... a whole forest. But it is one tree! | 9 B one?! Ziad, you can't count! | 10 Z count it with me... forty-seven thousand trunks
"""
import math
import random

try:
    import bpy
    import cast as C
    import hotel as H_
    import kit as K
    import nerves as W
    import norse as N
    import numpy as np
    import space3 as S3
    import tambora as TB
    import villa as V
    from f402_crowd import place
    from f1007_door import wavefolk
    from f1011_oldfish import fishonly
    from f1008_thirst import WTR, WOOD, FOA, seabox
    from f1012_flood import drops
    from mathutils import Vector
    from m001_knock import HANG, UP, cam, hands, live
    seg, ease, lerp = K.seg, K.ease, K.lerp
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
FULL = ("s_wave",)
SOURCES = [(10, 10, "USU: Sizing Up Pando")]


def shots(T):
    w = T.w
    return [dict(t0=0, f=live(s_back)), dict(t0=w(1) - .3, f=live(s_who)), dict(t0=w(2) - .3, f=live(s_manage)), dict(t0=T.we(2) + .35, f=live(s_wave)), dict(t0=w(3) - .3, f=live(s_mine)), dict(t0=w(4) - .3, f=live(s_fish)), dict(t0=w(5) - .3, f=live(s_paid)),
            dict(t0=w(6) - .3, f=live(s_you)), dict(t0=w(7) - .3, f=live(s_rooms)), dict(t0=w(8) - .3, f=live(s_forest)), dict(t0=w(9) - .3, f=live(s_count)), dict(t0=w(10) - .3, f=live(s_one))]


def shore(sunx=8., night=False, amp=.45, y=1.0):
    """The front of the hotel in the evening: a stone doorstep, lamps on a string, the sea in front of the feet (towards +y)."""
    H_.air("night" if night else "dusk", tgt=(0, 0, 1.1), sunx=sunx, y=70, z=-6, stars=night)
    WS = N.Sea((.01, .22, .26), 30, y, 60, 180, 160, amp)
    WS.o.location.z = -.28
    for i in range(16):
        for j in range(4):
            q = random.Random(i * 9 + j)
            K.prim("cube", "st", K.pbr("dst%d" % ((i + 2 * j) % 3), ((.72, .56, .34), (.80, .66, .42), (.62, .46, .28))[(i + 2 * j) % 3], .9, bump=.8, bscale=8), None, loc=(-6.0 + .80 * i + .4 * (j % 2), y - .45 - .62 * j, -.10 + .015 * q.random()), scale=(.385, .295, .10), size=2, bevel=.03)
    for x in (-3.6, 3.6):
        K.prim("cylinder", "ps", K.pbr("trq", H_.TURQ, .5), None, loc=(x, y - .35, 1.4), radius=.05, depth=2.8, vertices=24)
    L = []
    for i in range(13):
        q = i / 12
        p = (lerp(-3.6, 3.6, q), y - .35, 2.75 - .62 * (1 - (2 * q - 1) ** 2))
        L.append(p)
        K.prim("uv_sphere", "lb", K.pbr("lb%d" % (i % 3), ((1, .70, .25), (1, .45, .10), (.35, 1, .75))[i % 3], .4, emit=((1, .62, .20), (1, .32, .05), (.20, .95, .65))[i % 3], es=5.), None, loc=(p[0], p[1], p[2] - .09), radius=.055, segments=18, ring_count=12)
    K.tube("st", L, .010, K.pbr("blk", (.02, .02, .02), .8))
    return WS


def s_back(S, T):
    """This is my sea! He stands on the doorstep and tries to hug the whole sea; behind him the guests in the water: the camel in a ring, the elephant as a fountain, the crabs on the mattress."""
    WS = shore(-9)
    b = H_.burghi()
    CM = H_.Camel((0, 0, 0), .4, .9)
    EL = H_.Elephant((0, 0, 0), -.4, 1.0)
    RG = K.empty("rg", (0, 0, 0))
    for i in range(10):
        a0 = i * PI / 5
        K.tube("rg", [(.62 * math.cos(a0 + q * PI / 20), .62 * math.sin(a0 + q * PI / 20), 0) for q in range(5)], .17, K.pbr("rng%d" % (i % 2), ((.86, .30, .02), H_.CREAM)[i % 2], .35, coat=.6), RG)
    CR = H_.crabs(3, (0, 0, 0), 1.2, towels=False)
    BO = H_.rowboat((0, 0, 0), (0, 0, 0), .8, (.80, .50, .08))
    JT = drops(60, 7, .035)

    def anim(t, lt, u):
        WS.move(t)
        s = T.amp(t, "B")
        k = ease(seg(lt, .1, .5))
        w = math.sin(lt * 7)
        place(b, -.35, .15, .0 + .05 * abs(w) * k, lerp(-2.4, .20, k) + .12 * math.sin(lt * 3))
        C.act(t, s, look=(.3 * math.sin(lt * 2), .15), wide=.4, brow=.9, tilt=.10 * math.sin(lt * 3), nod=-.05, arms=(1.65 + .25 * w * k, 1.65 - .25 * w * k), blink=lt - 1.4)
        r = lambda p: .05 * math.sin(t * 1.7 + p)
        CM.E.location, CM.E.rotation_euler = (-2.6, 4.0, -1.25 + r(1)), (r(2), r(3), .5)
        CM.pose(t, look=(.3, .1), blink=lt - 1.0, mouth=.4)
        RG.location, RG.rotation_euler = (-2.6, 4.0, -.12 + r(1)), (r(2), r(3), t * .1)
        EL.E.location, EL.E.rotation_euler = (2.5, 4.8, -1.15 + r(4)), (r(5) * .5, r(6) * .5, -.5)
        EL.pose(t, look=(-.2, .2), wide=.2, flap=.6, blink=lt - 1.9, trunk=((0, -.36, -.08), (0, -.95, -.05), (0, -1.0, .5), (0, -.85, .95)))
        for o, a, x, y, rr in JT:
            f = (lt * .9 + a) % 1
            o.location = (2.5 - .45 + .9 * x * f, 4.8 - .85 + .8 * y * f, 1.75 + 1.7 * f - 2.8 * f * f)
            o.scale = (rr * math.sin(PI * min(1, f * 1.2 + .05)) + .001,) * 3
        BO.location, BO.rotation_euler = (.75, 4.4, -.32 + r(7)), (r(8), r(9), .2)
        for i, (E, mv, p) in enumerate(CR):
            mv(lt * 1.4 + i, 1.)
            E.location = (.35 + .38 * i, 4.4, .02 + r(7) + .03 * abs(math.sin(lt * 7 + i)))
        cam((lerp(-1.7, .8, ease(u)), lerp(-3.4, -4.0, u), lerp(1.2, 1.75, u)), (lerp(-.3, .05, u), 1.0, lerp(1.12, 1.18, u)), 22, roll=lerp(-.07, .05, u))
        return {}
    return anim


def s_who(S, T):
    """And who gave it back? Ziad on the doorstep, one eyebrow up, thumb to the west: there behind him the ocean itself has put its head round the corner, waves shyly, puts a finger to its lips."""
    WS = shore(11)
    z = H_.ziad((-.62, .10, 0), .30)
    E, EY, MO, HD = wavefolk(None, 1.0)

    def anim(t, lt, u):
        WS.move(t)
        k = ease(seg(lt, .0, .45))
        E.location, E.rotation_euler = (1.55, 3.0, lerp(-1.9, -.25, k) + .06 * math.sin(lt * 2.6)), (0, .05 * math.sin(lt * 2.2), -.28)
        H_.Z5.look(EY, -.35, -.1, .25, lt - .8, .2)
        MO.scale = (.16, .05, .03)
        for A, q in HD:
            A.rotation_euler = (1.1 + .1 * math.sin(lt * 9), 0, .4 * math.sin(lt * 9)) if q > 0 else (.5, 0, .35)
        hands(z, HANG, ((.50, -.10, 1.32, .6, .5), (-.30, -.24, 1.06, .2, .6)), ease(seg(lt, .05, .35)))
        K.face(z, brows=.8, lids=.10, jaw=T.amp(t, "Z"), yaw=.10, blink=lt - 1.1)
        S3.wear(z)
        cam((lerp(-1.0, .3, u), lerp(-3.0, -3.3, u), lerp(1.3, 1.5, u)), (lerp(.1, .30, u), 1.0, lerp(1.38, 1.42, u)), 23, roll=lerp(.06, -.04, u))
        return {}
    return anim


def s_manage(S, T):
    """Of course... the management! He pins a golden medal as big as a plate on himself, breathes on it, polishes it; behind him the sea rises one step and empties a bucket's worth on his cap."""
    WS = shore(-10)
    b = H_.burghi()
    MD = K.empty("md", (.10, -.40, .10), bpy.data.objects["b_body"])
    K.prim("cylinder", "md", H_.GOLD(), MD, rot=(PI / 2, 0, 0), radius=.135, depth=.022, vertices=60, bevel=.006)
    st = [(.088 * (1 if i % 2 == 0 else .45) * math.sin(i * PI / 6), -.014, .088 * (1 if i % 2 == 0 else .45) * math.cos(i * PI / 6)) for i in range(12)]
    K.mesh("md", st, [tuple(range(12))[::-1]], K.pbr("prt", H_.RED, .55), MD, smooth=False).modifiers.new("t", "SOLIDIFY").thickness = .012
    for q in (-1, 1):
        K.prim("cube", "md", K.pbr("rib", (.02, .30, .26), .8), MD, loc=(q * .05, .01, .16), rot=(0, q * .3, 0), scale=(.035, .005, .09), size=2)
    SP = drops(110, 31, .035)
    d = T.we(2) - T.w(2) + .65

    def anim(t, lt, u):
        WS.move(t)
        s = T.amp(t, "B")
        h = d * .74
        v = lt - h
        p = .5 + .5 * math.sin(lt * 13)
        place(b, 0, .10, 0, .10 * math.sin(lt * 2))
        C.act(t, s, look=(.1, -.3 if v < 0 else .7), wide=.2 + .8 * (v > 0), brow=.9 if v < 0 else -.8, yaw=.12, nod=-.07 if v < 0 else .10, arms=(1.55 + .15 * p, 1.2) if v < 0 else (1.9, 1.9), blink=lt - .9, shake=.6 * (0 < v < .5))
        MD.rotation_euler = (0, .25 * math.sin(lt * 9) * math.exp(-1.2 * lt), 0)
        for o, a, x, y, r in SP:
            f = v * 1.5 - .35 * a
            if f > -.3 and f < .9:
                g = f + .3
                o.location = (.45 * x * (1 + g), .10 + .4 * y * (1 + g), 2.9 - 2.6 * g * g + .3 * a)
                if o.location.z < 1.62 and abs(x) < .8:
                    o.location = (x * (.45 + 1.2 * (g - .6)), .1 + y * (.4 + .9 * (g - .6)), 1.70 + .5 * (g - .55) - 3. * (g - .55) ** 2)
            else:
                o.location = (0, 0, -30)
            o.scale = (r, r, r * 1.6)
        cam((lerp(1.3, -.4, ease(u)), lerp(-3.0, -2.7, u), lerp(1.1, 1.5, u)), (0, .3, lerp(1.20, 1.28, u)), 24, roll=lerp(-.07, .06, u))
        return {}
    return anim


def s_wave(S, T):
    """A small wave comes up the doorstep with something on its back, a brown board with a crust of white; lays it down as gently as a waiter lays a plate, and goes back on tiptoe."""
    WS = shore(9, y=1.3)
    SG = H_.viewsign(True, 1.35)
    n, m = 110, 60
    X, Y = np.meshgrid(np.linspace(-4.2, 4.2, n), np.linspace(-2.2, 3.4, m))
    WV = K.mesh("wv", [(0, 0, 0)] * (n * m), [(j * n + i, j * n + i + 1, (j + 1) * n + i + 1, (j + 1) * n + i) for j in range(m - 1) for i in range(n - 1)], K.pbr("wvw", (.01, .34, .38), .06, coat=1., alpha=.86, emit=(0, .24, .26), es=.35, bump=.4, bscale=4.), None)
    q = random.Random(9)
    FO = [(K.prim("ico_sphere", "fo", FOA(), None, subdivisions=2), q.uniform(-1.9, 1.9), q.uniform(-.10, .14), q.uniform(.007, .026), q.random()) for _ in range(620)]
    d = T.w(3) - .3 - T.we(2) - .35

    def anim(t, lt, u):
        WS.move(t)
        k = lt / d
        fr = lerp(1.6, -1.25, ease(seg(k, .0, .46))) if k < .46 else lerp(-1.25, 1.7, ease(seg(k, .52, .98)))      # how far the water comes
        ed = lambda x: fr + .30 * np.sin(x * 1.1 + .5) + .10 * np.sin(x * 3.3 + t * 2) + .20 * np.abs(x) ** 1.4 * .4
        E = ed(X)
        s = Y - E
        Z = .015 + .30 * (1 - np.exp(-np.maximum(0, s) / .28)) * (1 - .55 * np.clip((Y - .6) / 2.4, 0, 1)) + .025 * np.sin(X * 5 + t * 6) * (s > .2) - .5 * (s < 0) * np.minimum(1, -s * 6)
        Z = np.where(k < .5, Z, Z * lerp(1, .5, seg(k, .5, .8)))
        WV.data.vertices.foreach_set("co", np.stack([X, Y, Z], -1).astype(np.float32).ravel())
        WV.data.update()
        for o, x, dy, r, a in FO:
            y = float(ed(np.array(x))) + dy + .10
            o.location, o.scale = (x, y, .05 + .15 * seg(dy, -.1, .14) + .02 * math.sin(t * 9 + a * 9)), (r * 1.3, r, r * (.8 + .3 * math.sin(t * 7 + a * 20)))
        ride = min(1, seg(k, 0, .46))
        y = max(-.62, fr + .75) if k < .5 else -.62
        fl = 1 - ease(seg(k, .40, .52))
        SG.location = (.10 + .10 * math.sin(lt * 3) * fl, y, lerp(.10, .42 + .04 * math.sin(lt * 5), fl))
        SG.rotation_euler = (lerp(-PI / 2 + .12, -.95, fl) + .10 * math.sin(lt * 4) * fl, .12 + .10 * math.sin(lt * 3.4) * fl, lerp(.16, -.05, fl))
        cam((lerp(-1.5, .6, ease(u)), lerp(-3.5, -2.9, u), lerp(1.0, 1.75, u)), (lerp(.0, .10, u), lerp(.4, -.35, ease(u)), lerp(.55, .22, u)), 23, roll=lerp(.07, -.05, u))
        return {}
    return anim


def s_mine(S, T):
    """My sign! He hugs it, hangs it on its two chains at the door: straight... it tips at once to the left. He tips his head to the left as well, and the camera too: now it is right."""
    WS = shore(-11, y=2.2)
    pl = K.pbr("dsw", (.90, .62, .10), .85, bump=.4, bscale=9)
    for x in (-1.75, 1.75):
        K.prim("cube", "dr", pl, None, loc=(x, .85, 1.45), scale=(.16, .16, 1.45), size=2, bevel=.03)
    K.prim("cube", "dr", pl, None, loc=(0, .85, 2.80), scale=(1.95, .18, .16), size=2, bevel=.03)
    for x in (-1.75, 1.75):
        K.prim("ico_sphere", "dr", K.pbr("plf0", (.10, .30, .04), .7), None, loc=(x, .60, .30), scale=(.34, .30, .34), subdivisions=3)
    SG = H_.viewsign(True, 1.20)
    CHN = [K.tube("ch", [(q * .55, .85, 2.66), (q * .55, .85, 2.3), (q * .55, .85, 1.98)], .013, H_.GOLD(), None) for q in (-1, 1)]
    b = H_.burghi()
    d = T.we(3) - T.w(3) + .3

    def anim(t, lt, u):
        WS.move(t)
        s = T.amp(t, "B")
        k = ease(seg(lt, d * .20, d * .34))
        v = lt - d * .52
        tip = .30 * (1 - math.exp(-6 * v) * math.cos(v * 13)) if v > 0 else 0
        kt = ease(seg(lt, d * .66, d * .80))
        place(b, lerp(-.25, -.72, k), lerp(.05, -.05, k), .05 * abs(math.sin(lt * 9)) * (1 - k), lerp(0, .55, k))
        C.act(t, s, look=(lerp(0, .7, k), lerp(-.3, .5, k)), wide=.4, brow=lerp(.9, .2, k), yaw=.10 * k, tilt=-.42 * kt, arms=(lerp(1.30, 1.2, k), lerp(1.30, 2.3 - .6 * kt, k)), blink=lt - d * .6)
        for c in CHN:
            c.scale = (1,) * 3 if k > .55 else (.001,) * 3
        x, y, zz = lerp(-.25, .0, k), lerp(-.48, .85, k), lerp(.80, 1.80, k) + .25 * math.sin(PI * k)
        SG.location = (x + .02 * tip, y, zz)
        SG.rotation_euler = (0, tip + .05 * math.sin(lt * 8) * (1 - k), 0)
        cam((lerp(-1.3, .5, ease(u)), lerp(-3.6, -3.7, u), lerp(1.2, 1.55, u)), (lerp(-.2, -.05, u), .3, lerp(1.35, 1.52, u)), 22, roll=lerp(-.04, -.24, kt) if kt else -.04)
        return {}
    return anim


def s_fish(S, T):
    """And the fish? Ziad kneels at the edge with a lantern; in front of him the old fish puts its head out of the water, thinks, grins."""
    WS = shore(12, True, y=.9, amp=.3)
    F = fishonly((0, 0, 0), 0, 1.6)
    z = H_.ziad((-1.05, .25, 0), 1.0)
    LN = K.empty("ln", (0, 0, 0))
    K.prim("cylinder", "ln", K.pbr("lng", (1, .75, .3), .1, alpha=.6, emit=(1, .60, .18), es=3.), LN, loc=(0, 0, -.17), radius=.065, depth=.15, vertices=30)
    for q in (-.26, -.08):
        K.prim("cylinder", "ln", H_.GOLD(), LN, loc=(0, 0, q), radius=.080, depth=.025, vertices=30, bevel=.006)
    K.tube("ln", [(-.07, 0, -.08), (0, 0, .02), (.07, 0, -.08)], .008, H_.GOLD(), LN)
    LL = K.light("POINT", (0, 0, 0), 26, (1, .68, .30), .06)

    def anim(t, lt, u):
        WS.move(t)
        k = ease(seg(lt, .05, .55))
        F.R.location, F.R.rotation_euler = (.55, 1.9, lerp(-1.2, -.42, k) + .05 * math.sin(lt * 3)), (-.12, .05 * math.sin(lt * 2.4), -.35)
        F.pose(t, look=(-.4, .2), wide=.2, blink=lt - .8, yaw=.1 * math.sin(lt * 2))
        hands(z, HANG, ((.38, -.46, 1.28, .3, .3), (-.36, -.20, 1.02, .1, .7)), 1)
        K.face(z, brows=.5, jaw=T.amp(t, "Z"), yaw=.20, pitch=.12, blink=lt - .9)
        S3.wear(z)
        bpy.context.view_layer.update()
        h = K.hand_pos(z, 1) if hasattr(K, "hand_pos") else z.matrix_world @ Vector((.38, -.46, 1.28))
        LN.location, LN.rotation_euler = (h.x, h.y, h.z - .02), (0, .15 * math.sin(lt * 4), 0)
        LL.location = (h.x, h.y - .1, h.z - .2)
        cam((lerp(1.5, .4, ease(u)), lerp(-2.7, -3.0, u), lerp(1.0, 1.4, u)), (lerp(-.15, -.25, u), .9, lerp(1.0, 1.04, u)), 23, roll=lerp(-.06, .05, u))
        return {}
    return anim


def s_paid(S, T):
    """She has paid her bill. With a bubble! At the old till: the bubble floats in, shines, lands on the plate; he bites at it like at a gold coin, plop; the drawer jumps out: full of bubbles."""
    WS = shore(-8, True, y=2.0)
    K.prim("cube", "ct", WOOD(), None, loc=(.2, .0, .42), scale=(1.25, .36, .42), size=2, bevel=.03)
    K.prim("cube", "ct", H_.GOLD(), None, loc=(.2, -.03, .865), scale=(1.32, .43, .022), size=2, bevel=.01)
    TL = K.empty("tl", (.72, .02, .89))
    rd = K.pbr("tlr", (.62, .08, .015), .28, coat=.8)
    K.prim("cube", "tl", rd, TL, loc=(0, 0, .12), scale=(.34, .28, .12), size=2, bevel=.03)
    K.prim("cube", "tl", rd, TL, loc=(0, .10, .36), rot=(-.45, 0, 0), scale=(.30, .16, .16), size=2, bevel=.03)
    for i in range(12):
        K.prim("cylinder", "tl", K.pbr("cre", H_.CREAM, .6), TL, loc=(-.18 + .12 * (i % 4), -.12 + .07 * (i // 4), .335 + .055 * (i // 4)), rot=(.55, 0, 0), radius=.034, depth=.03, vertices=24, bevel=.005)
    K.prim("cube", "tl", H_.GOLD(), TL, loc=(0, .16, .57), scale=(.32, .06, .10), size=2, bevel=.02)
    V.digits("٥", K.pbr("tln", (.03, .06, .06), .6), .26, .01, .003, TL, (0, .09, .51))
    DW = K.empty("dw", (0, 0, .09), TL)
    K.prim("cube", "tl", H_.GOLD(), DW, loc=(0, -.29, 0), scale=(.31, .02, .075), size=2, bevel=.012)
    K.prim("uv_sphere", "tl", rd, DW, loc=(0, -.325, 0), radius=.024, segments=16, ring_count=10)
    K.prim("cube", "tl", WOOD(), DW, loc=(0, -.05, -.065), scale=(.29, .24, .008), size=2)
    bm = K.pbr("bbl", (.75, .98, .90), .02, coat=1., alpha=.22, emit=(.35, .9, .75), es=.04)
    q = random.Random(12)
    BB = [(K.prim("uv_sphere", "bb", bm, None, segments=36, ring_count=24, radius=1), q.uniform(-.25, .25), q.uniform(.03, .075), q.random(), q.uniform(-1, 1)) for _ in range(26)]
    BG = K.prim("uv_sphere", "bb", bm, None, segments=60, ring_count=40, radius=.16)
    b = H_.burghi()
    d = T.we(5) - T.w(5) + .3
    h1 = d * .66

    def anim(t, lt, u):
        WS.move(t)
        s = T.amp(t, "B")
        k = seg(lt, 0, h1)
        v = lt - h1
        place(b, -.45, .62, .16, .28 + .06 * math.sin(lt * 4))
        C.act(t, s, look=(lerp(-.6, .5, k), lerp(.4, -.1, k)), wide=.3 + .7 * (v > 0), brow=.9, yaw=lerp(-.25, .25, k), arms=(1.3, lerp(1.2, 1.9, ease(k)) - .4 * seg(v, 0, .12)), blink=lt - .7)
        p = Vector((lerp(-1.7, .72, ease(k)), lerp(-.5, -.15, k), lerp(1.95, 1.50, k) + .14 * math.sin(k * 9)))
        BG.location = p if v < 0 else (0, 0, -30)
        BG.scale = (1 + .05 * math.sin(lt * 11), 1, 1 - .05 * math.sin(lt * 11))
        o_ = .42 * (1 - math.exp(-9 * v) * math.cos(v * 22)) if v > 0 else 0
        DW.location.y = -o_
        TL.rotation_euler.y = .05 * math.sin(v * 40) * math.exp(-6 * v) if v > 0 else 0
        for o, x, r, a, y in BB:
            f = v - .05 - .35 * a
            if f > 0:
                o.location = (.72 + x + 1.1 * y * f + .04 * math.sin(f * 7 + a * 9), -.28 - .12 * a - .15 * f, 1.0 + (.75 + .3 * y) * f)
                o.scale = (r * min(1, f * 6 + .1),) * 3
            else:
                o.location = (.72 + x * .9, .02 - o_ + .1 * y, .95)
                o.scale = (r * .8,) * 3 if v > 0 else (.001,) * 3
        cam((lerp(-1.4, .6, ease(u)), lerp(-3.1, -2.7, u), lerp(1.5, 1.6, u)), (lerp(.0, .25, u), .1, lerp(1.28, 1.30, u)), 24, roll=lerp(.07, -.05, u))
        return {}
    return anim


def s_you(S, T):
    """And you, if you stood on the bottom, what would you take with you? Ziad on the white floor under a deep evening sky full of stars, an open suitcase in front of him; round him in slow circles float the things one could take: a teapot, a lamp, a boat, a kite, a key, a cactus. He asks into the camera and holds out his hand."""
    H_.air("night", 1., tgt=(0, 0, 1.2), sunx=14, y=66, z=-10, stars=True, disc=False)
    H_.salt(scale=1.5)
    H_.walls(50, 9, 81, 150)
    from f1014_again import teapot
    z = H_.ziad((0, .1, 0), 0)
    CS = K.empty("cs", (0, -.95, .02))
    lt_ = K.pbr("scs", (.62, .16, .03), .5, coat=.3, bump=.4, bscale=30)
    K.prim("cube", "cs", lt_, CS, loc=(0, 0, .11), scale=(.42, .28, .11), size=2, bevel=.03)
    K.prim("cube", "cs", K.pbr("scl", (.90, .66, .22), .9), CS, loc=(0, 0, .215), scale=(.38, .24, .012), size=2)
    K.prim("cube", "cs", lt_, CS, loc=(0, .38, .42), rot=(-.35, 0, 0), scale=(.42, .05, .26), size=2, bevel=.03)
    K.light("POINT", (0, -.95, .50), 2.5, (1, .70, .30), .1)
    TH = [teapot()]
    LA = K.empty("la", (0, 0, 0))
    K.prim("cylinder", "la", K.pbr("lng", (1, .75, .3), .1, alpha=.6, emit=(1, .60, .18), es=3.), LA, radius=.11, depth=.24, vertices=30)
    for q in (-.14, .14):
        K.prim("cylinder", "la", H_.GOLD(), LA, loc=(0, 0, q), radius=.13, depth=.035, vertices=30, bevel=.006)
    K.tube("la", [(-.10, 0, .14), (0, 0, .30), (.10, 0, .14)], .012, H_.GOLD(), LA)
    TH.append(LA)
    TH.append(H_.rowboat((0, 0, 0), (0, 0, 0), .34, (.02, .28, .28)))
    KT = K.empty("kt", (0, 0, 0))
    for i, (a, b_, c) in enumerate((((0, 0, .34), (.24, 0, .06), (0, 0, .06)), ((.24, 0, .06), (0, 0, -.38), (0, 0, .06)), ((0, 0, -.38), (-.24, 0, .06), (0, 0, .06)), ((-.24, 0, .06), (0, 0, .34), (0, 0, .06)))):
        K.mesh("kt", [a, b_, c], [(0, 1, 2)], K.pbr("ktm%d" % (i % 2), ((.90, .40, .03), (.96, .74, .18))[i % 2], .8, sss=.2), KT, smooth=False).modifiers.new("t", "SOLIDIFY").thickness = .008
    K.tube("kt", [(0, 0, -.38), (.10, 0, -.52), (-.06, 0, -.66), (.08, 0, -.82)], .010, K.pbr("cre", H_.CREAM, .6), KT)
    TH.append(KT)
    TH.append(H_.key(None, 2.0))
    CA = K.empty("ca", (0, 0, 0))
    V.lathe("ca", [(0, -.22), (.10, -.22), (.13, -.02), (.15, -.02), (.14, .01), (0, .0)], K.pbr("pot", (.70, .24, .06), .8), CA, n=40)
    V.lathe("ca", [(.07, 0), (.10, .08), (.10, .22), (.06, .31), (0, .33)], K.pbr("cac", (.10, .34, .08), .7, bump=.5, bscale=30), CA, n=48, wave=.08, k=12)
    TH.append(CA)
    G = H_.gull((1.5, .3, 0), 1.0, -.6)

    def anim(t, lt, u):
        for i, E in enumerate(TH):
            a = i * 2 * PI / 6 + lt * .42
            E.location = (1.75 * math.cos(a), .75 + .85 * math.sin(a), 1.75 + .32 * math.sin(lt * 1.3 + i * 1.7) + .25 * (i % 2))
            E.rotation_euler = (.25 * math.sin(lt * 1.1 + i), .25 * math.cos(lt * 1.3 + i * 2), .5 * math.sin(lt * .8 + i))
        H_.gull_walk(G, t, 2., .7 * math.sin(lt * 1.6))
        k = ease(seg(lt, .3, .8))
        o = .06 * math.sin(lt * 2.2)
        hands(z, HANG, ((.36, -.50, 1.16 + o, .5, .7), (-.42, -.26, 1.04, .2, .7)), k)
        K.face(z, brows=.6, jaw=T.amp(t, "Z"), yaw=.08 * math.sin(lt * 1.3), pitch=.02, blink=lt - 1.6)
        S3.wear(z)
        cam((lerp(-1.2, .7, ease(u)), lerp(-4.3, -3.5, u), lerp(1.2, 1.55, u)), (0, .2, lerp(1.30, 1.38, u)), 23, roll=lerp(-.06, .05, u))
        return {}
    return anim


def s_rooms(S, T):
    """Tell us in the comments! And follow us, rooms are limited! The key board behind the desk: hook by hook the keys fly off by themselves to unseen guests, until one is left; he throws himself in front of it with spread arms."""
    H_.air("dusk", tgt=(0, 0, 1.2), sunx=-20, y=60, z=-6, disc=False)
    K.prim("cube", "wl", K.pbr("wll", (.02, .30, .26), .85, bump=.3, bscale=6), None, loc=(0, 1.3, 1.8), scale=(5.5, .05, 2.6), size=2)
    for i in range(23):
        K.prim("cube", "wl", K.pbr("wls", (.90, .62, .12), .8), None, loc=(-5.0 + .455 * i, 1.24, 2.6), scale=(.05, .012, 1.8), size=2)
    K.prim("cube", "wl", WOOD(), None, loc=(0, 1.22, .55), scale=(5.5, .05, .55), size=2, bevel=.02)
    K.prim("cube", "fl", WOOD(), None, loc=(0, -1, -.03), scale=(6, 3, .03), size=2)
    K.prim("cube", "bd", WOOD(), None, loc=(.35, 1.12, 1.85), scale=(1.35, .05, .72), size=2, bevel=.03)
    K.prim("cube", "bd", K.pbr("cre", H_.CREAM, .6), None, loc=(.35, 1.07, 1.85), scale=(1.27, .02, .64), size=2, bevel=.02)
    KY = []
    for j in range(3):
        for i in range(6):
            x, zz = -.70 + .42 * i, 2.36 - .44 * j
            K.tube("hk", [(x, 1.04, zz), (x, .96, zz), (x, .94, zz + .03)], .010, H_.GOLD())
            E = H_.key(None, 1.35)
            KY.append((E, x, zz, (i * 7 + j * 5) % 17))
    H_.desk((-1.45, .1, 0), .8, .86)
    H_.bell(None, (-1.15, 0, .90), 1.4)
    K.light("AREA", (0, -1.6, 3.2), 70, (1, .78, .45), 1.6, (.2, 1, 1.4)).visible_glossy = False
    b = H_.burghi()
    d = T.we(7) - T.w(7) + .3

    def anim(t, lt, u):
        s = T.amp(t, "B")
        ln = 0
        for i, (E, x, zz, o) in enumerate(KY):
            last = i == 9
            a = d * .16 + d * .50 * o / 17
            f = max(0, lt - a) * (not last)
            sg = 1 if (i * 3) % 2 else -1
            E.location = (x + sg * 3.2 * f * f + .1 * math.sin(f * 9), .93 - 1.6 * f, zz + .7 * f - .3 * f * f)
            E.rotation_euler = (.10 * math.sin(lt * 5 + i), .18 * math.sin(lt * 6 + i) + 5 * f, 3 * f)
        k = ease(seg(lt, d * .68, d * .80))
        lx = KY[9][1]
        place(b, lerp(-.95, lx, k), lerp(-.10, .42, k), .30 * math.sin(PI * k) + .10 * k, lerp(.15, 0, k))
        w = math.sin(lt * 10)
        C.act(t, s, look=(lerp(.5 * math.sin(lt * 4), 0, k), lerp(.3, 0, k)), wide=.4 + .6 * k, brow=lerp(.8, -.6, k), yaw=lerp(.3 * math.sin(lt * 4), 0, k), arms=(lerp(1.3 + .3 * w, 1.75, k), lerp(1.9 + .3 * w, 1.75, k)), blink=lt - 1.2, shake=.3 * k)
        cam((lerp(-1.6, .5, ease(u)), lerp(-3.4, -3.1, u), lerp(1.3, 1.7, u)), (lerp(-.35, .15, u), .7, lerp(1.45, 1.55, u)), 22, roll=lerp(-.08, .06, u))
        return {}
    return anim


def aspens(P, leaves=True, seed=1, k=1.):
    """Trembling aspens: cream trunks with black eyes and crowns of gold. P = [(x, y, z, height)]."""
    q = random.Random(seed)
    v, f, vl, fl, ve, fe = [], [], [], [], [], []
    for x, y, z_, h in P:
        r0, bx, by, m = .055 * h ** .7, q.uniform(-.12, .12), q.uniform(-.12, .12), 9
        n0 = len(v)
        for i in range(8):
            g = i / 7
            for j in range(m):
                a = 2 * PI * j / m
                r = r0 * (1.25 if i == 0 else 1 - .72 * g)
                v.append((x + bx * g * g * h * .4 + r * math.cos(a), y + by * g * g * h * .4 + r * math.sin(a), z_ - .1 + g * h))
        f += [(n0 + i * m + j, n0 + i * m + (j + 1) % m, n0 + (i + 1) * m + (j + 1) % m, n0 + (i + 1) * m + j) for i in range(7) for j in range(m)]
        for _ in range(int(5 * k)):                                                         # black eyes on the bark
            g, a = q.uniform(.08, .6), q.uniform(-2.6, -.5)
            r = r0 * (1 - .72 * g) + .003
            c = Vector((x + bx * g * g * h * .4, y + by * g * g * h * .4, z_ - .1 + g * h))
            w, t_ = q.uniform(.35, .75), q.uniform(.006, .016) * h ** .5
            n1 = len(ve)
            for s in (-1, -.5, 0, .5, 1):
                for e in (-1, 1):
                    ve.append((c.x + r * math.cos(a + s * w), c.y + r * math.sin(a + s * w), c.z + e * t_ * (1 - s * s * .8)))
            fe += [(n1 + 2 * i, n1 + 2 * i + 2, n1 + 2 * i + 3, n1 + 2 * i + 1) for i in range(4)]
        if leaves:
            for _ in range(int(150 * k)):
                g = q.uniform(.50, 1.08)
                R = h * .20 * math.sin(PI * min(1, (g - .42) / .72)) * q.random() ** .4
                a, s = q.uniform(0, 2 * PI), q.uniform(.028, .055) * h ** .5 / k ** .4
                c = (x + bx * g * g * h * .4 + R * math.cos(a), y + by * g * g * h * .4 + R * math.sin(a), z_ - .1 + g * h)
                u1, u2 = Vector((q.gauss(0, 1), q.gauss(0, 1), q.gauss(0, 1))).normalized(), Vector((q.gauss(0, 1), q.gauss(0, 1), q.gauss(0, 1)))
                u2 = (u2 - u2.dot(u1) * u1).normalized()
                n2 = len(vl)
                vl += [tuple(Vector(c) + s * (math.cos(b) * u1 + math.sin(b) * u2 * .8)) for b in (0, 1.05, 2.1, 3.14, 4.2, 5.24)]
                fl.append(tuple(range(n2, n2 + 6)))
    K.mesh("asp", v, f, K.pbr("asb", (.86, .82, .68), .8, bump=.5, bscale=18, col2=(.66, .62, .46), cscale=6), None)
    K.mesh("ase", ve, fe, K.pbr("asy", (.05, .04, .03), .9), None)
    if leaves:
        o = K.mesh("asl", vl, fl, K.pbr("asg", (.95, .56, .03), .55, sss=.3, emit=(1, .46, .01), es=.16, col2=(.98, .74, .10), cscale=5), None, smooth=False)
        return o
    return None


def wood(seed=1, n=240, x=17, y0=1.0, y1=34, h=(5, 8), clear=None, k=1.):
    q = random.Random(seed)
    P = []
    while len(P) < n:
        a, b = q.uniform(-x, x), lerp(y0, y1, q.random() ** 1.3)
        if clear and clear(a, b):
            continue
        if all((a - c) ** 2 + (b - d) ** 2 > .5 for c, d, *_ in P):
            P.append((a, b, 0, q.uniform(*h)))
    return aspens(P, True, seed, k)


def falling(n=70, seed=4, box=((-5, 5), (-2, 9), (0, 5))):
    q = random.Random(seed)
    m = K.pbr("asg", (.95, .56, .03), .55, sss=.3, emit=(1, .46, .01), es=.16, col2=(.98, .74, .10), cscale=5)
    L = [(K.mesh("lf", [(.06 * math.cos(b), .05 * math.sin(b), .008 * math.cos(3 * b)) for b in (0, 1.05, 2.1, 3.14, 4.2, 5.24)], [tuple(range(6))], m, None, smooth=False), q.uniform(*box[0]), q.uniform(*box[1]), q.random(), q.uniform(1, 3)) for _ in range(n)]

    def mv(t):
        for o, x, y, a, w in L:
            f = (t * .13 + a) % 1
            o.location = (x + .4 * math.sin(t * w + a * 9), y + .2 * math.cos(t * w), lerp(box[2][1], box[2][0], f))
            o.rotation_euler = (t * w, t * w * .7 + a * 6, a * 9)
    return mv


def s_forest(S, T):
    """In the next film: a whole forest. A golden wood of cream trunks with black eyes, leaves like coins; then the camera dives through the ground: below, in warm light, every trunk hangs on one and the same root. But it is one tree!"""
    K.world((.10, .09, .05), 1)
    H_.gradient((0, 40, 2), (170, 60), [(0, (.98, .72, .34)), (.35, (.62, .72, .52)), (1, (.10, .42, .46))], 1.)
    K.light("SUN", (0, 0, 9), 3.2, (1, .78, .42), .03, None).rotation_euler = (-.75, .75, 0)
    K.light("AREA", (-3, -4, 4), 260, (1, .82, .5), 3, (0, 1, 1.5)).visible_glossy = False
    fr = .15                                                                                # the cut through the earth
    q = random.Random(7)
    P = [(x + q.uniform(-.2, .2), fr + .65 + .5 * (i % 3), 0, q.uniform(4.6, 6.4)) for i, x in enumerate(np.linspace(-6.5, 6.5, 13))]
    aspens(P, True, 3, 1.6)
    wood(5, 170, 16, 3.0, 30, (5, 8), None, .8)
    K.terrain("gr", K.pbr("grd", (.62, .36, .05), .95, bump=1., bscale=6., col2=(.34, .30, .05), cscale=.6), (90, 40), 160, lambda x, y: .10 * K.fbm(x * .5, y * .5, 2, 4)).location = (0, 20 + fr, 0)
    nx, nz = 220, 60
    v = [(lerp(-12, 12, i / (nx - 1)), fr + .20 * K.fbm(lerp(-12, 12, i / (nx - 1)) * .9, lerp(0, -5, j / (nz - 1)) * 1.2, 1, 4), .05 - 5.2 * j / (nz - 1)) for j in range(nz) for i in range(nx)]
    o = K.mesh("ea", v, [(j * nx + i, j * nx + i + 1, (j + 1) * nx + i + 1, (j + 1) * nx + i)[::-1] for j in range(nz - 1) for i in range(nx - 1)], TB.painted("eam", .95, .8, 5.), None)
    TB.paint(o, lambda c, nn: TB.mix((.34, .30, .05), TB.mix((.30, .13, .04), (.13, .05, .02), seg(-c.z + .5 * K.fbm(c.x * .6, c.z, 3, 4), .6, 3.2)), seg(-c.z, .02, .16)))
    rt = [K.pbr("rtm%d" % i, (.95, .42, .06), .5, emit=(1, .38, .04), es=e) for i, e in enumerate((.42, .28))]
    yf = fr - .10
    K.tube("rt", [(x, yf - .05 * math.sin(x * 2), -1.55 + .32 * math.sin(x * .9) + .12 * math.sin(x * 2.7)) for x in np.linspace(-11.5, 11.5, 40)], .13, rt[0], None)
    Z = lambda x: -1.55 + .32 * math.sin(x * .9) + .12 * math.sin(x * 2.7)
    for x, y, *_ in P:
        K.tube("rt", [(x, yf + .10, .04), (x + .10, yf, -.45), (x - .14, yf - .02, -1.0), (x + .06, yf, Z(x))], .075, rt[0], None, [1.2, .9, .9, 1.2])
    for i in range(46):
        x = q.uniform(-10, 10)
        s, l = q.choice((-1, 1)), q.uniform(.5, 1.5)
        K.tube("rt", [(x, yf, Z(x)), (x + s * .3 * l, yf - .03, Z(x) - .25 * l), (x + s * .5 * l, yf, Z(x) - .7 * l), (x + s * .9 * l, yf + .02, Z(x) - l)], .035, rt[1], None, [1.2, .8, .5, .15])
    mv = falling(60, 4, ((-5, 5), (-1.6, 3), (.1, 5)))
    z = H_.ziad((-.9, fr + .35, .0), .4)
    d = T.we(8) - T.w(8) + .3
    PU = W.Dots(90, (1, .80, .40), 6., "pul")
    PP = [(q.random(), q.choice((-1, 1)), q.uniform(-.05, .05)) for _ in range(90)]

    def anim(t, lt, u):
        mv(t)
        k = ease(seg(lt, d * .46, d * .80))
        PU.set([(lerp(-9, 9, ((a + s * lt * .08) % 1)), yf - .16, Z(lerp(-9, 9, ((a + s * lt * .08) % 1))) + e) for a, s, e in PP], [.022 * k + .0001] * 90)
        hands(z, HANG, ((.44, -.24, 1.40, .5, .5), (-.34, -.22, 1.02, .1, .7)), ease(seg(lt, .2, .7)))
        K.face(z, brows=.5, jaw=T.amp(t, "Z"), yaw=.10, pitch=lerp(-.10, .15, k), blink=lt - 1.4)
        S3.wear(z)
        cam((lerp(-1.8, .5, u), lerp(-4.0, -6.4, k), lerp(1.2, -.1, k)), (lerp(-.3, .1, u), fr, lerp(1.75, -.10, k)), lerp(20, 21, k), roll=lerp(-.07, .06, u))
        return {}
    return anim


def s_count(S, T):
    """One?! Ziad, you can't count! He runs from trunk to trunk with chalk, slaps a little number plate on each, has a stack of plates up to his chin; the plates run down the wood behind him."""
    K.world((.10, .09, .05), 1)
    H_.gradient((0, 42, 2), (170, 60), [(0, (.98, .66, .28)), (.4, (.66, .66, .40)), (1, (.14, .40, .40))], 1.)
    K.light("SUN", (0, 0, 9), 2.8, (1, .76, .40), .03, None).rotation_euler = (-.6, -.75, 0)
    K.light("AREA", (2.6, -4, 3.4), 220, (1, .84, .55), 2.4, (0, .6, 1.2)).visible_glossy = False
    K.terrain("gr", K.pbr("grd", (.62, .36, .05), .95, bump=1., bscale=6., col2=(.34, .30, .05), cscale=.6), (90, 60), 160, lambda x, y: .10 * K.fbm(x * .5, y * .5, 2, 4) - .05).location = (0, 22, 0)
    q = random.Random(3)
    P = [(-2.1, 1.0, 0, 6.2), (-.95, 1.25, 0, 5.6), (.30, 1.05, 0, 6.4), (1.45, 1.3, 0, 5.8), (2.5, 1.0, 0, 6.3), (-3.3, 2.2, 0, 6), (-1.5, 2.9, 0, 6), (.95, 2.7, 0, 6.2), (3.4, 2.6, 0, 6), (2.1, 3.9, 0, 6), (-.4, 4.1, 0, 6.4), (-2.7, 4.6, 0, 6)]
    aspens(P, True, 6, 1.5)
    wood(8, 170, 16, 5.6, 34, (5, 8), None, .8)
    mv = falling(50, 9, ((-4, 4), (-1.8, 3), (.1, 5)))
    PT = []
    for i, (x, y, z_, h) in enumerate(P[:5]):
        E = K.empty("pt", (x, y - .23, 1.18))
        K.prim("cylinder", "pt", K.pbr("cre", H_.CREAM, .6), E, rot=(PI / 2, 0, 0), radius=.17, depth=.02, vertices=50, bevel=.005)
        V.digits("١٢٣٤٥"[i], K.pbr("ptn", (.05, .05, .04), .6), .40, .008, .003, E, (0, -.012, -.12))
        PT.append(E)
    b = H_.burghi()
    d = T.we(9) - T.w(9) + .3

    def anim(t, lt, u):
        mv(t)
        s = T.amp(t, "B")
        g = min(4.99, lt / d * 5.4)
        i = int(g)
        f = g - i
        x0, x1 = P[i][0] + .52, P[min(4, i + 1)][0] + .52
        x = lerp(x0, x1, ease(seg(f, .45, 1.)))
        place(b, x, .55, .08 * abs(math.sin(lt * 12)) * (f > .45), lerp(-2.6, .1, ease(seg(f, .3, .5)) * (1 - ease(seg(f, .85, 1.)) * (i < 4))) if i < 4 else lerp(-2.6, .1, ease(seg(f, .2, .4))))
        C.act(t, s, look=(.3, .1), wide=.6, brow=-.8 if f > .4 else .3, yaw=.15 * math.sin(lt * 5), arms=(lerp(2.2, 1.4, seg(f, .15, .3)), 1.5 + .3 * math.sin(lt * 9)), blink=lt - 1.1)
        for k, E in enumerate(PT):
            on = seg(g, k + .12, k + .20)
            E.scale = (lerp(.001, 1, on) * (1 + .35 * math.sin(PI * seg(g, k + .12, k + .45))),) * 3
            E.rotation_euler.y = .25 * math.sin((g - k) * 14) * math.exp(-2.5 * max(0, g - k))
        cam((lerp(-2.4, 1.5, u), lerp(-3.0, -3.5, u), lerp(1.2, 1.7, u)), (lerp(-1.3, 1.1, u), .8, lerp(1.30, 1.45, u)), 22, roll=lerp(-.08, .07, u))
        return {}
    return anim


def s_one(S, T):
    """Count with me... forty-seven thousand trunks. The camera lifts out of the wood, higher and higher: a golden forest over hill and valley; under the ground glows one net of roots, and all of it together has the outline of a single leaf. The last thing that moves: every leaf trembles."""
    K.world((.10, .09, .05), 1)
    H_.gradient((0, 120, -10), (420, 130), [(0, (.98, .62, .26)), (.3, (.72, .66, .42)), (1, (.06, .30, .36))], 1.)
    K.light("SUN", (0, 0, 9), 4.0, (1, .74, .40), .03, None).rotation_euler = (-.70, .80, 0)
    q = random.Random(2)
    hz = lambda x, y: 2.2 * K.fbm(x * .035, y * .035, 4, 4) + .004 * max(0, y - 30) ** 1.4

    def inside(x, y):                                                                      # a leaf as big as a valley
        v = (y - 6) / 44
        if not 0 < v < 1:
            return -1
        w = 21 * (math.sin(PI * v ** .72) ** .75)
        return w - abs(x - 3 * math.sin(v * 3))
    g = K.terrain("gr", TB.painted("grn", .95, .9, 1.2), (170, 130), 320, lambda x, y: hz(x, y + 45))
    g.location.y = 45
    TB.paint(g, lambda c, nn: TB.mix((.16, .24, .05), (.40, .30, .07), seg(K.fbm(c.x * .08, c.y * .08, 9, 4), -.2, .25)))
    P = []
    while len(P) < 3600:
        x, y = q.uniform(-22, 22), 6 + 44 * q.random()
        v_ = (y - 6) / 44
        mx = 3 * math.sin(v_ * 3)
        rib = abs(x - mx) < .75 - .4 * v_
        for i in range(12):                                                               # paths over the veins, so that the net below shines through
            v = .06 + .072 * i
            f = abs(x - 3 * math.sin(v * 3)) / 20
            rib = rib or abs(y - (6 + 44 * v + 7.5 * f ** 1.2)) < .55
        if inside(x, y) > .3 and not rib:
            P.append((x, y, hz(x, y), q.uniform(1.5, 2.3)))
    vt, ft, vl, fl = [], [], [], []
    ico = [(0, 0, 1), (.89, 0, .45), (.28, .85, .45), (-.72, .53, .45), (-.72, -.53, .45), (.28, -.85, .45), (.72, .53, -.45), (-.28, .85, -.45), (-.89, 0, -.45), (-.28, -.85, -.45), (.72, -.53, -.45), (0, 0, -1)]
    fc = [(0, 1, 2), (0, 2, 3), (0, 3, 4), (0, 4, 5), (0, 5, 1), (1, 6, 2), (2, 7, 3), (3, 8, 4), (4, 9, 5), (5, 10, 1), (6, 7, 2), (7, 8, 3), (8, 9, 4), (9, 10, 5), (10, 6, 1), (11, 7, 6), (11, 8, 7), (11, 9, 8), (11, 10, 9), (11, 6, 10)]
    ph = []
    for x, y, z_, h in P:
        n = len(vt)
        r = .035
        for zz in (z_ - .1, z_ + h * .7):
            vt += [(x + r * math.cos(a), y + r * math.sin(a), zz) for a in (0, 2.1, 4.2)]
        ft += [(n, n + 1, n + 4, n + 3), (n + 1, n + 2, n + 5, n + 4), (n + 2, n, n + 3, n + 5)]
        for k in range(3):
            n = len(vl)
            s = q.uniform(.30, .44)
            cx, cy, cz = x + q.gauss(0, .16), y + q.gauss(0, .16), z_ + h * (.62 + .17 * k)
            vl += [(cx + s * a * (1 - .15 * k), cy + s * b * (1 - .15 * k), cz + s * c * 1.1) for a, b, c in ico]
            fl += [tuple(i + n for i in f) for f in fc]
            ph += [x * .5 + y * .3 + k] * 12
    K.mesh("tr", vt, ft, K.pbr("asb", (.86, .82, .68), .8), None, smooth=False)
    LV = K.mesh("lv", vl, fl, TB.painted("lvm", .6, 1.2, 3.), None, smooth=False)
    TB.paint(LV, lambda c, nn: TB.mix((.96, .46, .02), (.98, .74, .08), seg(K.fbm(c.x * .3, c.y * .3, 6, 3) + .4 * nn.z, -.2, .5)))
    B0, PH = np.array(vl), np.array(ph)
    rt = K.pbr("rtl", (1, .62, .20), .5, emit=(1, .46, .06), es=2.2)
    md = [(3 * math.sin(v * 3), 6 + 44 * v) for v in np.linspace(-.06, .97, 26)]
    vn = [K.tube("vn", [(x, y, hz(x, y) + .10) for x, y in md], .34, rt, None, [lerp(1.3, .3, i / 25) for i in range(26)])]
    for i in range(12):
        v = .06 + .072 * i
        x0, y0 = 3 * math.sin(v * 3), 6 + 44 * v
        for s in (-1, 1):
            pts = []
            for j in range(12):
                f = j / 11
                x, y = x0 + s * f * 20, y0 + 7.5 * f ** 1.2
                if j and inside(x, y) < .2:
                    break
                pts.append((x, y, hz(x, y) + .10))
            if len(pts) > 3:
                vn.append(K.tube("vn", pts, .22, rt, None, [lerp(1.2, .3, j / (len(pts) - 1)) for j in range(len(pts))]))
    z = H_.ziad((-.5, 3.4, hz(-.5, 3.4)), .2)
    b = H_.burghi()
    d = T.D - T.w(10) + .3 if hasattr(T, "D") else T.we(10) - T.w(10) + 1.3

    def anim(t, lt, u):
        A = B0.copy()
        A[:, 0] += .05 * np.sin(PH * 3 + t * 9)
        A[:, 2] += .035 * np.sin(PH * 5 + t * 11)
        LV.data.vertices.foreach_set("co", A.astype(np.float32).ravel())
        LV.data.update()
        rt.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"].default_value = 2.6 * ease(seg(u, .45, .8)) + .2 + .3 * math.sin(lt * 4) * seg(u, .6, .9)
        place(b, .55, 3.5, hz(.55, 3.5), 2.9)
        C.act(t, .1, look=(0, .3), wide=.8, arms=(2.0, 2.0), blink=lt - .6)
        hands(z, HANG, ((.42, -.30, 1.35, .5, .5), (-.34, -.22, 1.02, .1, .7)), 1)
        K.face(z, brows=.5, jaw=T.amp(t, "Z"), yaw=.2, blink=lt - 1.0)
        S3.wear(z)
        k = ease(seg(u, .06, .94))
        cam((lerp(-1.5, 3.0, k), lerp(-.6, -13.0, k), lerp(1.9, 33.0, k)), (lerp(.1, 1.2, k), lerp(5.0, 25.0, k), lerp(1.9, 0, k)), lerp(20, 23, k), roll=lerp(-.05, .06, u))
        return {}
    return anim
