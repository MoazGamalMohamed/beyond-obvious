"""FILM 10, scene 6: the crystal hall, the sea room by room, and the hotel's bill. The guests want their money back; somebody shut a door.

Lines: 0 B wow! is this the royal suite?! | 1 Z this rock formed in a dried sea, just like what they found under the floor | 2 B and I sleep here? on needles as long as a bus? | 3 Z the drill came up with salt from everywhere, from east to west; the whole sea was a hotel without water
4 B and this is what remains! | 5 Z how much? | 6 B the water: missing; the fish: angry; the stairs: many; the salt: plenty | 7 Z and the reviews? | 8 B one star! and it is a sea star
9 Z a whole sea does not leave without a reason, Burghi. Somebody closed the door | 10 B and who has the key? | 11 Z come and we ask the scene of the crime
"""
import math
import random

try:
    import bpy
    import cast as C
    import hotel as H_
    import kit as K
    import nerves as W
    import numpy as np
    import space3 as S3
    import tambora as TB
    import villa as V
    from f402_crowd import place
    from f1005_ship import crew, pillar
    from mathutils import Vector
    from m001_knock import HANG, UP, cam, hands, live
    seg, ease, lerp = K.seg, K.ease, K.lerp
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
FULL = ()
SOURCES = [(1, 1, "Natl. Museum of Natural History"), (3, 3, "Hsü, Ryan & Cita 1973")]


def shots(T):
    w = T.w
    return [dict(t0=0, f=live(s_suite)), dict(t0=w(1) - .3, f=live(s_flower)), dict(t0=w(2) - .3, f=live(s_needles)), dict(t0=w(3) - .3, f=live(s_cores)), dict(t0=w(4) - .3, f=live(s_remains)), dict(t0=w(5) - .3, f=live(s_howmuch)),
            dict(t0=w(6) - .3, f=live(s_list)), dict(t0=w(7) - .3, f=live(s_reviews)), dict(t0=w(8) - .3, f=live(s_star)), dict(t0=w(9) - .3, f=live(s_reason)), dict(t0=w(10) - .3, f=live(s_key)), dict(t0=w(11) - .3, f=live(s_go))]


def cave(seed=1, wide=6., n=22, clear=1.7):
    """A hall of giant clear-golden beams, crossing at all angles; light from inside. clear = free radius in the middle."""
    K.world((.05, .045, .03), 1)
    rk = K.pbr("cvr", (.40, .20, .08), .95, bump=1., bscale=4., col2=(.24, .11, .04), cscale=1.4)
    N_, M_ = 100, 50
    v = []
    for j in range(M_):
        for i in range(N_):
            a, y = PI * i / (N_ - 1), lerp(-7, 9, j / (M_ - 1))
            r = (wide + .9 * K.fbm(math.cos(a) * 2 + seed, y * .4, math.sin(a) * 2, 4)) * (1 if y < 6 else max(.02, 1 - ((y - 6) / 3.) ** 2) ** .5)
            v.append((r * 1.2 * math.cos(a), y, r * .85 * math.sin(a) - .05))
    K.mesh("cv", v, [(j * N_ + i, j * N_ + i + 1, (j + 1) * N_ + i + 1, (j + 1) * N_ + i) for j in range(M_ - 1) for i in range(N_ - 1)], rk)
    K.terrain("cf", rk, (18, 18), 90, lambda x, y: .10 * K.fbm(x * .8, y * .8, seed, 4) - .05).location.y = 1
    q = random.Random(seed)
    gA, gB = H_.gypsum((1, .74, .34), .34, .46), H_.gypsum((1, .56, .14), .42, .54)
    k = 0
    for i in range(400):
        if k >= n:
            break
        x, y = q.uniform(-wide, wide), q.uniform(-.8, 6.5)
        if math.hypot(x, (y - .2)) < clear or (y < 1.2 and abs(x) < clear + .4):
            continue
        k += 1
        h = q.uniform(2.4, 6.0)
        H_.crystal((x, y, -.15), h, q.uniform(.12, .30), (q.uniform(-.95, .95), q.uniform(-.7, .5)), q.random() * 3, (gA, gB)[k % 2])
    for i in range(70):
        x, y = q.uniform(-wide, wide), q.uniform(-1.6, 5)
        if math.hypot(x, y) < clear * .8:
            continue
        H_.crystal((x, y, -.03), q.uniform(.25, .9), q.uniform(.03, .07), (q.uniform(-.8, .8), q.uniform(-.8, .8)), q.random() * 3, (gA, gB)[i % 2])
    K.light("POINT", (-2.4, 3.2, 1.2), 260, (1, .62, .24), .5)
    K.light("POINT", (2.8, 4.0, 2.6), 260, (.35, .95, .80), .5)
    K.light("AREA", (-2.2, -4.4, 4.), 260, (1, .86, .62), 1.8, (0, 0, 1)).visible_glossy = False


def s_suite(S, T):
    """The royal suite: he comes down on a bed that hangs from four ropes between beams of crystal as thick as trees, and turns round with open arms; light runs through the needles."""
    cave(1, 6.2, 24, 1.8)
    b = H_.burghi()
    from f1001_gone import bed
    B, BL = bed((0, .1, 0), 0)
    RP = [K.tube("rp", [(x, .1 + y, .3), (x * .8, .1 + y * .8, 3.5), (x * .5, .1 + y * .5, 7)], .018, K.pbr("rpm", (.66, .46, .22), .9, bump=1., bscale=50), None) for x in (-.9, .9) for y in (-1., 1.)]
    LS = K.light("POINT", (0, 3, 2), 160, (1, .84, .5), .3)
    d = T.we(0) - T.w(0) + .3

    def anim(t, lt, u):
        z_ = lerp(2.6, .25, ease(seg(lt, 0, 1.2))) + .05 * math.sin(lt * 4) * math.exp(-1.2 * max(0, lt - 1.2)) * (lt > 1.2)
        B.location.z = z_
        for o in RP:
            o.location.z = z_
        a = .5 * math.sin(lt * 2.2)
        place(b, 0, -.2, z_ + .78, a)
        C.act(t, T.amp(t, "B"), look=(.6 * math.sin(lt * 2), .7), wide=1., brow=1., yaw=.5 * math.sin(lt * 1.7), nod=-.18, arms=(2.0 + .3 * math.sin(lt * 5), 2.0 - .3 * math.sin(lt * 5)), blink=lt - 1.7)
        LS.location = (3.2 * math.sin(lt * 1.3), 3., 2.2 + 1.2 * math.cos(lt * 1.1))
        cam((lerp(-2.6, .7, ease(u)), lerp(-5.2, -4.3, u), lerp(.8, 1.9, u)), (0, .3, lerp(2.4, 1.65, ease(seg(lt, 0, 1.4)))), 22, roll=lerp(-.10, .05, u))
        return {}
    return anim


def s_flower(S, T):
    """It formed in a dried sea, just like what they found under the floor. Ziad holds the ship's core against the wall of the cave: the same plait of stone, line on line; lit from behind, both glow."""
    cave(3, 5.6, 16, 2.0)
    z = H_.ziad((-.60, .30, 0), .55)
    n = 90
    WL = K.terrain("wl", TB.painted("wlm", .5, .4, 16.), (7.0, 4.6), 170, lambda x, y: .03 * math.sin(y * 24 + 2.0 * math.sin(x * 5)) + .05 * K.fbm(x * 2, y * 2, 3, 4))
    stripe = lambda a, b_, s: seg(math.sin(a * 24 + 2. * math.sin(b_ * 5) + 2 * K.fbm(a * 3, b_ * 3, s, 3)), .35, .9)
    TB.paint(WL, lambda c, nn: TB.mix((.80, .52, .24), (.26, .13, .05), stripe(c.y, c.x, 1)))
    WL.location, WL.rotation_euler = (1.6, 1.25, 1.5), (PI / 2, 0, -.12)
    P = pillar(1.0, .115)
    LN = [K.tube("ln", [(0, 0, 0), (.25, 0, 0), (.5, 0, 0)], .010, K.pbr("lnm", (1, .72, .25), .4, emit=(1, .58, .14), es=4.), None) for _ in range(4)]
    K.light("SPOT", (1.6, -1.8, 2.6), 170, (1, .84, .55), .1, (.7, .9, 1.2), angle=50, blend=.6)
    d = T.we(1) - T.w(1) + .3

    def anim(t, lt, u):
        k = ease(seg(lt, .4, 1.3))
        hands(z, HANG, ((.40, -.40, lerp(1.0, 1.24, k), .1, .3), (-.30, -.24, 1.02, .1, .7)), ease(seg(lt, 0, .3)))
        K.face(z, brows=.5, lids=.1, jaw=T.amp(t, "Z"), yaw=.25 + .1 * math.sin(lt * 1.3), pitch=.05, blink=lt - 1.9)
        S3.wear(z)
        bpy.context.view_layer.update()
        P.location = z.matrix_world @ Vector((.40, -.50, lerp(1.02, 1.26, k)))
        P.rotation_euler = (lt * .3, lerp(.9, PI / 2, k), 0)
        for i, o in enumerate(LN):
            f = ease(seg(lt, d * .45 + .16 * i, d * .45 + .16 * i + .35))
            o.location, o.scale = (P.location.x + .16, P.location.y + .10, 1.0 + .15 * i), (max(.001, f) * 1.5, 1, 1)
            o.rotation_euler = (0, 0, .9)
        cam((lerp(-1.3, .5, ease(u)), lerp(-2.9, -2.1, u), lerp(1.0, 1.35, u)), (lerp(.0, .25, u), .4, lerp(1.22, 1.26, u)), 26, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_needles(S, T):
    """And I sleep here? On needles as long as a bus? A bus stands beside one crystal beam, bumper to bumper the same length; he pokes the bed of points with one finger, and his pillow bursts."""
    cave(5, 7.0, 14, 2.6)
    big = H_.crystal((-3.4, 1.9, .62), 6.6, .34, (0, 0), 0, H_.gypsum((1, .80, .46), .14, .70))
    big.rotation_euler = (0, PI / 2 - .04, 0)
    BS = K.empty("bus", (-.2, 3.2, 0))
    K.prim("cube", "bs", K.pbr("bsm", (.92, .52, .04), .3, coat=.9), BS, loc=(0, 0, .98), scale=(3.2, .62, .72), size=2, bevel=.10)
    K.prim("cube", "bs", K.pbr("bsr", (.70, .12, .03), .35, coat=.8), BS, loc=(0, 0, .55), scale=(3.23, .64, .10), size=2, bevel=.02)
    for i in range(8):
        K.prim("cube", "bs", K.pbr("bsw", (.10, .24, .24), .05, coat=1., emit=(1, .70, .34), es=.5), BS, loc=(-2.7 + .77 * i, -.625, 1.22), scale=(.31, .012, .26), size=2, bevel=.02)
    WH = [K.prim("cylinder", "bs", K.pbr("bst", (.03, .03, .03), .8), BS, loc=(x, -.55, .28), rot=(PI / 2, 0, 0), radius=.30, depth=.20, vertices=40, bevel=.03) for x in (-2.1, 2.0)]
    gy = H_.gypsum((.98, .74, .34), .12, .85)
    q = random.Random(4)
    for i in range(60):                                                                    # the bed of points
        H_.crystal((lerp(.05, 1.45, (i % 10) / 9) + q.uniform(-.05, .05), -.55 + .16 * (i // 10) + q.uniform(-.04, .04), 0), q.uniform(.42, .60), .038, (q.uniform(-.12, .12), q.uniform(-.12, .12)), q.random(), gy)
    b = H_.burghi()
    PL = K.prim("cube", "pw", K.pbr("plw", (.95, .90, .78), .9, bump=.4, bscale=30), None, size=2, bevel=.09)
    FT, A = grains = (W.Dots(120, (1, .96, .86), .6, "ft"), [(q.uniform(0, 6.28), q.uniform(.4, 1.6), q.uniform(.6, 2.2), q.random()) for _ in range(120)])
    d = T.we(2) - T.w(2) + .3
    h0 = d * .42

    def anim(t, lt, u):
        for o in WH:
            o.rotation_euler.y = -4 * lt * (1 - seg(lt, .6, .9))
        BS.location.x = lerp(5.5, -.1, 1 - (1 - seg(lt, 0, .9)) ** 3)
        f = seg(lt, h0 - .35, h0)
        PL.location = (.75, -.2, lerp(1.5, .62, f * f)) if lt < h0 else (0, 0, -20)
        PL.scale, PL.rotation_euler = (.30, .20, .10), (.2, .3 * lt, .3)
        v = max(0, lt - h0)
        FT.set([(.75 + r * math.cos(a) * (1 - math.exp(-2.4 * v)) + .05 * math.sin(v * 5 + p * 9), -.2 + .7 * r * math.sin(a) * (1 - math.exp(-2.4 * v)), .7 + h * (1 - math.exp(-2.6 * v)) * .7 - .28 * v) for a, r, h, p in A], [(.012 + .016 * p) * (v > 0) + .0001 for *_, p in A])
        w = math.sin(lt * 9)
        place(b, -.62, -.25, .10 * abs(w) * (v > 0) * math.exp(-1.5 * v), .45)
        C.act(t, T.amp(t, "B"), look=(.7, -.6 + 1.0 * seg(lt, h0 + .3, h0 + .5)), wide=.9, brow=-.8, nod=.1, arms=(1.1, 1.5 + .2 * w), blink=lt - 1.3)
        cam((lerp(-1.9, .7, ease(u)), lerp(-4.2, -4.8, u), lerp(1.0, 1.7, u)), (lerp(.05, .15, u), .6, lerp(.98, 1.05, u)), 24, roll=lerp(-.07, .06, u))
        return {}
    return anim


def s_cores(S, T):
    """Salt from everywhere, from east to west: the empty basin like a relief on the floor of the night; pipes come down out of the dark one after another, and at every one a white pillar rises and lights up; the lights join into one sea."""
    H_.air("night", tgt=(0, 2, 0), y=40, z=-6, stars=True)
    N_ = 150
    def dep(x, y):
        a = 1 - ((x / 6.2) ** 2 + ((y - 1.2 * math.sin(x * .7) * .4) / 2.3) ** 2)
        return -1.0 * max(0, min(1, a * 2.2)) ** .7 + .16 * K.fbm(x * .8, y * .8, 2, 4) * (1 if a < 0 else .4) + .35 * max(0, -a) ** .6
    G = K.terrain("bs", TB.painted("bsm2", .9, .5, 5.), (22, 13), N_, dep)
    TB.paint(G, lambda c, n: TB.mix((.96, .90, .74), (.80, .62, .36), seg(c.z, -1.0, -.7)) if c.z < -.45 else TB.mix((.62, .32, .12), (.36, .28, .10), seg(c.z, -.3, .4)))
    PT = [(-4.6, .1), (-3.3, .5), (-2.0, -.4), (-.7, .4), (.6, -.3), (1.9, .5), (3.2, -.1), (4.6, .4)]
    AC = []
    for i, (x, y) in enumerate(PT):
        z0 = -.98
        PP = K.tube("pi", [(x, y, 0), (x, y, 3), (x, y, 9)], .035, K.pbr("ppm", (.66, .66, .60), .3, .6), None)
        CO = K.empty("co", (x, y, z0))
        P = pillar(1.1, .15)
        P.parent, P.rotation_euler, P.location = CO, (0, PI / 2, 0), (0, 0, .55)
        RG = K.prim("cylinder", "rg", K.pbr("glw", (1, .72, .30), .6, alpha=.30, emit=(1, .60, .18), es=1.6), None, loc=(x, y, z0 + .05), radius=1, depth=.015, vertices=70)
        LT = K.light("POINT", (x, y - .5, .2), 0, (1, .70, .32), .2)
        AC.append((PP, CO, RG, LT, i))
    K.light("AREA", (-4, -6, 6), 700, (1, .82, .55), 4, (0, 0, -.5)).visible_glossy = False
    K.light("AREA", (6, 4, 5), 300, (.35, .9, .85), 4, (0, 0, -.5)).visible_glossy = False
    d = T.we(3) - T.w(3) + .3

    def anim(t, lt, u):
        for PP, CO, RG, LT, i in AC:
            v = lt - d * (.05 + .062 * i)
            PP.location.z = lerp(7, -.95, ease(min(1, max(0, v / .45)))) + 7.5 * ease(min(1, max(0, (v - .7) / .6)))
            k = max(.001, 1 - math.exp(-5 * (v - .65)) * math.cos(9 * (v - .65))) if v > .65 else .001
            CO.scale = (1, 1, k)
            s = .001 + 1.25 * ease(min(1, max(0, (v - .8) / 1.4))) * (1 + .03 * math.sin(lt * 3 + i))
            RG.scale = (s * 1.05, s * .62, 1)
            LT.data.energy = 40 * min(1, max(0, (v - .65) * 3))
        k = ease(u)
        cam((lerp(-6.4, 1.2, k), lerp(-6.6, -8.4, k), lerp(2.4, 5.4, k)), (lerp(-3.0, .1, k), .0, lerp(-.25, -.35, k)), 25, roll=lerp(-.08, .04, u))
        return {}
    return anim


def lobby(k=0):
    """The hotel's front desk, put up in the salt. A different side of it each time."""
    H_.air(("copper", "day", "dusk")[k % 3], tgt=(0, 0, 1), sunx=(-9, 12, -11)[k % 3], y=60, z=-6)
    H_.salt(scale=1.5)
    H_.walls(46, 7, 20 + k, 130)


def s_remains(S, T):
    """And this is what remains! A cloth whips away: the bill, longer than he is; it rolls across the desk, down, over the salt, past the crab, out of the picture."""
    lobby(0)
    H_.desk((0, .55, 0))
    b = H_.burghi()
    n = 90
    PA = K.mesh("pa", [(0, 0, 0)] * (2 * n), [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(n - 1)], K.pbr("bpp", (.96, .90, .74), .8, bump=.2, bscale=40), None)
    PA.modifiers.new("t", "SOLIDIFY").thickness = .006
    LN = K.mesh("pl", [(0, 0, 0)] * (4 * 40), [(4 * i, 4 * i + 1, 4 * i + 2, 4 * i + 3) for i in range(40)], K.pbr("bpl", (.25, .12, .05), .8), None, smooth=False)
    RO = K.prim("cylinder", "ro", K.pbr("bpp", (.96, .90, .74), .8, bump=.2, bscale=40), None, rot=(0, PI / 2, 0), radius=1, depth=.46, vertices=60)
    CR = H_.crabs(2, (-.75, -1.1, 0), 1.2, towels=False)
    d = T.we(4) - T.w(4) + .6
    def path(s):                                                                           # s = length along the paper
        if s < .55:
            return (0, .55 - s, 1.02)
        s -= .55
        if s < .80:
            return (0, -.02 - .10 * math.sin(s / .8 * 1.6), 1.02 - s)
        s -= .80
        if s < .3:
            a = s / .3 * PI / 2
            return (0, -.12 - .19 * (1 - math.cos(a)) - .02, .22 - .19 * math.sin(a))
        s -= .3
        return (.12 * math.sin(s * .9), -.33 - s, .03 + .012 * math.sin(s * 5))

    def anim(t, lt, u):
        L = .25 + 5.2 * (1 - (1 - seg(lt, .15, d)) ** 1.6)
        co, cl = [], []
        for i in range(n):
            x, y, z_ = path(L * i / (n - 1))
            co += (x - .22, y, z_, x + .22, y, z_)
        for i in range(40):
            s = .10 + .14 * i
            if s + .03 < L:
                x, y, z_ = path(s)
                x1, y1, z1 = path(s + .025)
                w = .16 - .07 * (i * 7 % 5) / 4
                up = .008
                cl += (x - .17, y - up, z_ + up, x - .17 + 2 * w, y - up, z_ + up, x - .17 + 2 * w, y1 - up, z1 + up, x - .17, y1 - up, z1 + up)
            else:
                cl += (0, 0, -9) * 4
        PA.data.vertices.foreach_set("co", co)
        PA.data.update()
        LN.data.vertices.foreach_set("co", cl)
        LN.data.update()
        x, y, z_ = path(L)
        r = .05 + .10 * (1 - seg(lt, 0, d))
        RO.location, RO.scale = (x, y - r * .3, z_ + r), (r, r, 1)
        RO.rotation_euler.x = -L * 6
        for i, (E, mv, h) in enumerate(CR):
            mv(lt + i, .3)
            E.location.z = .35 * math.sin(PI * seg(lt, d * .42 + .1 * i, d * .42 + .1 * i + .4))
        place(b, .62, .95, .05, -.35)
        w = math.sin(lt * 6)
        C.act(t, T.amp(t, "B"), look=(-.5, -.5), wide=.4, brow=.9, yaw=-.1, nod=.05, arms=(2.0 + .2 * w, 1.3), blink=lt - .8)
        cam((lerp(-2.2, -.5, ease(u)), lerp(-3.4, -4.4, u), lerp(1.9, 1.1, u)), (lerp(.1, .05, u), lerp(.3, -.2, u), lerp(1.05, .95, u)), 25, roll=lerp(.08, -.05, u))
        return {}
    return anim


def s_howmuch(S, T):
    """How much? Ziad's face over the paper, hat pushed back, one eyebrow in the hat."""
    lobby(1)
    z = H_.ziad((0, 0, 0), 0)
    BL, st = H_.bill(None, 6, 1.75)

    def anim(t, lt, u):
        hands(z, HANG, ((.15, -.42, 1.33, .1, .1), (-.15, -.42, 1.33, .1, .1)), 1)
        k = ease(seg(lt, .3, .8))
        K.face(z, brows=lerp(0, 1., k), lids=-.2 * k, jaw=T.amp(t, "Z"), yaw=.08 * math.sin(lt * 5) * (1 - k), pitch=lerp(.28, -.02, k), blink=lt - .25)
        S3.wear(z)
        BL.location, BL.rotation_euler = (0, -.47, 1.47 - .10 * k), (-.12, 0, .02 * math.sin(lt * 9))
        st(t, 1.)
        cam((lerp(.65, .15, ease(u)), lerp(-2.0, -1.65, u), lerp(1.45, 1.62, u)), (0, 0, lerp(1.42, 1.48, u)), 32, roll=lerp(-.08, .03, u))
        return {}
    return anim


def s_list(S, T):
    """Water: missing. Fish: angry. Stairs: many. Salt: plenty. Four trays under silver bells on the desk; he lifts one after the other: a dry glass, the fish, a tiny staircase, a heap of salt that comes down on him."""
    lobby(2)
    K.prim("cube", "dk", K.pbr("dkw2", (.36, .13, .04), .4, coat=.5, bump=.4, bscale=6), None, loc=(0, -.10, .40), scale=(1.75, .34, .40), size=2, bevel=.03)
    K.prim("cube", "dk", H_.GOLD(), None, loc=(0, -.10, .815), scale=(1.80, .38, .015), size=2, bevel=.01)
    X = (-1.26, -.42, .42, 1.26)
    DM = []
    for i, x in enumerate(X):
        K.prim("cylinder", "dp", K.pbr("dps", (.70, .68, .60), .2, .9), None, loc=(x, -.15, .845), radius=.30, depth=.02, vertices=60)
        E = K.empty("dm", (x, -.15, .855))
        V.lathe("dm", [(.285, 0), (.28, .05), (.24, .19), (.14, .28), (.0, .30)], K.pbr("dms", (.78, .74, .62), .18, .95), E, n=60)
        K.prim("uv_sphere", "dm", H_.GOLD(), E, loc=(0, 0, .335), radius=.035, segments=20, ring_count=12)
        DM.append(E)
    GL = K.empty("gl", (X[0], -.15, .855))
    V.lathe("gl", [(0, .01), (.075, .01), (.095, .26), (.105, .26), (.085, 0), (0, 0)], K.pbr("gls", (.80, .95, .92), .02, coat=1., alpha=.22), GL, n=50)
    DR = K.prim("uv_sphere", "gl", K.pbr("wtx2", (.02, .50, .50), .05, coat=1., emit=(0, .4, .4), es=.5), GL, loc=(0, 0, .03), scale=(.03, .03, .018), segments=20, ring_count=12)
    F = H_.Fish((X[1], -.15, .80), 0, .62, cart=False, case=False)
    SR = K.empty("sr", (X[2], -.15, .855))
    for i in range(9):
        K.prim("cube", "sr", K.pbr("srs%d" % (i % 2), ((.80, .46, .16), (.55, .24, .07))[i % 2], .8), SR, loc=(.16 * math.cos(i * .75), .16 * math.sin(i * .75), .02 + .035 * i), rot=(0, 0, i * .75), scale=(.075, .045, .018 + .0175 * i), size=2, bevel=.006)
    SL = K.prim("cone", "sl", K.pbr("smn", (.95, .92, .84), .9, bump=1., bscale=30), None, loc=(X[3], -.15, .855), radius1=.25, radius2=.02, depth=.30, vertices=60)
    D, A = W.Dots(110, (1, .97, .88), .5, "grn"), [(random.Random(i).uniform(0, 6.28), random.Random(i + 200).uniform(.1, .7), random.Random(i + 400).uniform(1.6, 3.2)) for i in range(110)]
    b = H_.burghi()
    K.light("SPOT", (0, -4, 4.6), 700, (1, .86, .58), .2, (0, 0, 1.), angle=50, blend=.6)
    d = T.we(6) - T.w(6)
    TT = [.3 + d * f for f in (.06, .32, .55, .78)]

    def anim(t, lt, u):
        i = max(0, sum(lt > a - .12 for a in TT) - 1)
        v = [max(0, lt - a) for a in TT]
        for k, E in enumerate(DM):
            f = ease(min(1, v[k] / .28))
            E.location = (X[k] + .10 * f, -.15 + .42 * f, .855 + .85 * f - .5 * ease(min(1, max(0, v[k] - .5) / .4)) * f)
            E.rotation_euler = (-.5 * f, 0, 0)
            E.scale = (1 - .999 * ease(min(1, max(0, v[k] - .45) / .4)),) * 3
        DR.scale = (.03, .03, .018 + .01 * math.sin(lt * 9))
        F.pose(t, look=(0, .3), wide=.6, sad=1., yaw=.3 * math.sin(lt * 13), up=.02 * abs(math.sin(lt * 11)))
        SR.rotation_euler.z = lt * 1.3
        SL.scale = (1, 1, 1 + .8 * ease(min(1, v[3] / .5)))
        D.set([(X[3] + r * math.cos(a) * min(1, v[3] * 1.6), -.15 + .5 * r * math.sin(a) * min(1, v[3] * 1.6), max(.87, 1.0 + h * v[3] - 4.9 * v[3] ** 2)) for a, r, h in A], [.013 * (v[3] > 0) + .0001] * 110)
        x0 = X[max(0, i - 1)] if i else X[0]
        x = lerp(x0, X[i], ease(min(1, max(0, (lt - TT[i] + .12) / .25)))) if i else X[0]
        place(b, x, .55, .15 + .05 * abs(math.sin(lt * 9)), 0)
        C.act(t, T.amp(t, "B"), look=(0, -.5), wide=.5, brow=(.2, -.9, .3, 1.)[i], nod=.16, arms=(lerp(1.1, 1.8, math.exp(-3 * v[i])), lerp(1.1, 2.7, math.exp(-1.2 * v[i]))), blink=lt - 2.)
        cam((lerp(-1.4, .6, u) + .35 * x, lerp(-3.3, -4.0, u), lerp(1.35, 1.7, u)), (.72 * x, 0, lerp(1.18, 1.16, u)), 26, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_reviews(S, T):
    """And the reviews? The guests stand in a row before the desk: the camel with folded ears, the crab family with its cases, the gull; all look at us, nobody smiles. Ziad looks along the row."""
    lobby(1)
    z = H_.ziad((-1.55, .1, 0), .75)
    CM = H_.Camel((.15, .9, 0), .1, .95)
    CR = H_.crabs(3, (.15, -.35, 0), 1.7)
    GL, GH, GG = H_.gull((1.65, .0, 0), 2.0, -.35)
    H_.suitcase((1.95, .5, 0), -.3)

    def anim(t, lt, u):
        hands(z, HANG, ((.44, -.34, 1.10, .5, .5), (-.32, -.24, 1.04, .1, .7)), ease(seg(lt, .1, .5)))
        K.face(z, brows=.5, lids=.1, jaw=T.amp(t, "Z"), yaw=.1 + .25 * u, pitch=.05, blink=lt - .7)
        S3.wear(z)
        CM.pose(t, look=(0, .0), yaw=0, nod=.05, mouth=.5 + .5 * math.sin(lt * 5), lid=.6)
        for i, (E, mv, h) in enumerate(CR):
            mv(lt * .4 + i, .15)
            E.location.z = .03 * abs(math.sin(lt * 14)) * (int(lt * 2 + i) % 3 == 0)
        GH.rotation_euler.z = .35 * round(math.sin(lt * 3))
        cam((lerp(2.0, -.3, ease(u)), lerp(-4.0, -3.7, u), lerp(1.0, 1.35, u)), (lerp(.35, .0, u), .2, lerp(1.0, 1.05, u)), 25, roll=lerp(.07, -.04, u))
        return {}
    return anim


def s_star(S, T):
    """One star! And it is a sea star. It walks on two legs up to the hotel's sign, climbs up and hangs itself on the first of five empty nails."""
    lobby(0)
    BD = K.empty("bd", (.25, .55, 0))
    wd = K.pbr("dkw2", (.36, .13, .04), .4, coat=.5, bump=.4, bscale=6)
    K.prim("cube", "bd", wd, BD, loc=(0, 0, 1.35), scale=(1.42, .05, .36), size=2, bevel=.03)
    K.prim("cube", "bd", K.pbr("bdg", (.015, .16, .15), .6), BD, loc=(0, -.05, 1.35), scale=(1.34, .012, .28), size=2, bevel=.01)
    for x in (-1.2, 1.2):
        K.tube("bd", [(x, .02, 0), (x, .02, .7), (x, .02, 1.1)], .05, wd, BD)
    X = [1.04 - .52 * i for i in range(5)]
    def star(m, r=.20, th=.05, dome=True):
        n = 80
        v = [(0, -th if dome else 0, 0)]
        for j in range(1, 6):
            for i in range(n):
                a = 2 * PI * i / n
                q = r * (.50 + .50 * (.5 + .5 * math.cos(5 * a)) ** 1.5) * j / 5
                v.append((q * math.sin(a), -th * (1 - (j / 5) ** 2) if dome else 0, q * math.cos(a)))
        return v, [(0, 1 + i, 1 + (i + 1) % n) for i in range(n)] + [(1 + j * n + i, 1 + (j + 1) * n + i, 1 + (j + 1) * n + (i + 1) % n, 1 + j * n + (i + 1) % n) for j in range(4) for i in range(n)]
    v, f = star(None)
    for x in X:                                                                            # five outlines
        K.tube("so", [(.21 * (.50 + .50 * (.5 + .5 * math.cos(5 * a)) ** 1.5) * math.sin(a), 0, .21 * (.50 + .50 * (.5 + .5 * math.cos(5 * a)) ** 1.5) * math.cos(a)) for a in np.linspace(0, 2 * PI, 61)], .008, H_.GOLD(), BD).location = (x, -.07, 1.35)
    SS = K.empty("ss", (0, 0, 0))
    o = K.mesh("ss", v, f, K.pbr("ssm", (.95, .34, .03), .55, bump=.8, bscale=30, coat=.3, sss=.2), SS)
    o.modifiers.new("t", "SOLIDIFY").thickness = .03
    for a in range(5):
        for k in range(5):
            q = .035 * (k + .6)
            K.prim("uv_sphere", "sd", K.pbr("ssd", (1, .78, .40), .5), SS, loc=(q * math.sin(a * 2 * PI / 5), -.048 * (1 - (q / .2) ** 2) - .012, q * math.cos(a * 2 * PI / 5)), radius=.010, segments=12, ring_count=8)
    EY = H_.Z5.eyes(SS, .030, .040, -.055, .035)
    b = H_.burghi()
    d = T.we(8) - T.w(8) + .3
    K.light("SPOT", (0, -3.6, 3.6), 420, (1, .86, .58), .15, (.4, .4, 1.3), angle=46, blend=.6)

    def anim(t, lt, u):
        k = seg(lt, .1, d * .72)
        x = lerp(-1.6, .25 + X[0], min(1, k * 1.7))
        z_ = .20 + 1.15 * ease(seg(k, .58, .95))
        sw = math.sin(lt * 15) * (k < 1)
        SS.location = (x, lerp(.10, .55 - .13, seg(k, .55, .7)), z_ + .03 * abs(sw))
        pop = max(0, lt - d * .74)
        SS.rotation_euler = (0, .28 * sw * (k < .95), 0)
        SS.scale = (1.0 + .35 * math.exp(-6 * pop) * math.sin(16 * pop) * (pop > 0),) * 3
        H_.Z5.look(EY, .5 * (k < .6), .2, .030, lt - d * .85, .4)
        place(b, lerp(-1.35, -1.55, u), .15, 0, .45)
        C.act(t, T.amp(t, "B"), look=(.8, lerp(-.5, .2, k)), wide=.5, brow=.7, yaw=.15, arms=(1.2, lerp(1.2, 2.1, k)), nod=lerp(.15, -.05, k), blink=lt - 1.6)
        cam((lerp(-1.7, .5, ease(u)), lerp(-3.6, -3.4, u), lerp(.6, 1.35, u)), (lerp(-.5, .1, u), .3, lerp(.95, 1.18, u)), 25, roll=lerp(-.07, .05, u))
        return {}
    return anim


def bigdoor(par=None):
    """A door in the open desert: frame, two leaves (closed), a keyhole as big as a head."""
    E = K.empty("dor", (0, 0, 0), par)
    fr, lf = K.pbr("drf", (.86, .56, .16), .35, .7), K.pbr("drl", (.012, .19, .18), .45, coat=.5, bump=.3, bscale=7)
    for x in (-1.62, 1.62):
        K.prim("cube", "dr", fr, E, loc=(x, 0, 2.1), scale=(.16, .22, 2.1), size=2, bevel=.03)
    K.prim("cube", "dr", fr, E, loc=(0, 0, 4.32), scale=(1.95, .28, .17), size=2, bevel=.03)
    LV = []
    for q in (-1, 1):
        A = K.empty("dl", (q * 1.46, 0, 0), E)
        K.prim("cube", "dr", lf, A, loc=(-q * .73, 0, 2.07), scale=(.725, .08, 2.07), size=2, bevel=.02)
        for z_, h in ((1.05, .72), (3.0, .85)):
            K.prim("cube", "dr", fr, A, loc=(-q * .73, -.085, z_), scale=(.52, .015, h), size=2, bevel=.01)
            K.prim("cube", "dr", lf, A, loc=(-q * .73, -.095, z_), scale=(.47, .018, h - .05), size=2, bevel=.01)
        LV.append((A, q))
    K.prim("cylinder", "dr", H_.GOLD(), E, loc=(0, -.12, 2.0), rot=(PI / 2, 0, 0), scale=(1, 1, 1), radius=.27, depth=.06, vertices=60, bevel=.01)
    bk = K.pbr("drk", (.004, .004, .004), .9)
    K.prim("cylinder", "dr", bk, E, loc=(0, -.155, 2.06), rot=(PI / 2, 0, 0), radius=.085, depth=.01, vertices=40)
    K.mesh("dr", [(-.035, -.16, 2.03), (.035, -.16, 2.03), (.075, -.16, 1.82), (-.075, -.16, 1.82)], [(3, 2, 1, 0)], bk, E, smooth=False)
    return E, LV


def s_reason(S, T):
    """A whole sea does not leave without a reason: footprints of waves lead over the salt to a tall door that stands alone in the evening; it is shut; behind it one hears the sea."""
    H_.air("dusk", tgt=(0, 0, 1.6), sunx=7, y=60, z=-6)
    H_.salt(scale=1.5)
    H_.walls(46, 5, 27, 130)
    E, LV = bigdoor()
    E.location = (1.1, 4.4, 0)
    z = H_.ziad((-.75, .25, 0), .5)
    b = H_.burghi()
    PD = []
    q = random.Random(3)
    for i in range(16):                                                                    # wet footprints
        y = -2.2 + .42 * i
        for k in range(1):
            o = K.prim("cylinder", "ft", K.pbr("wet", (.02, .30, .30), .04, coat=1., alpha=.8), None, loc=(.45 + .35 * math.sin(y * .5) + .14 * (-1) ** i, y, .012), rot=(0, 0, .2), scale=(.075, .15, 1), radius=1, depth=.008, vertices=40)
            PD.append((o, i))
    K.light("POINT", (1.1, 5.2, .4), 120, (.2, 1, .85), .5)
    SP = [(K.prim("uv_sphere", "sp", K.pbr("wtx2", (.02, .50, .50), .05, coat=1., emit=(0, .4, .4), es=.5), None, radius=1, segments=16, ring_count=10), random.Random(i).uniform(-1.2, 1.2), random.Random(i + 30).random()) for i in range(16)]
    d = T.we(9) - T.w(9) + .3

    def anim(t, lt, u):
        for o, i in PD:
            s = ease(seg(lt, .2 + .11 * i, .45 + .11 * i))
            o.scale = (.075 * s + .0005, .15 * s + .0005, 1)
        for o, x, a in SP:                                                                 # drops from under the door
            f = (lt * .9 + a) % 1
            o.location, o.scale = (1.1 + x, 4.25 - .5 * f, .05 + .9 * f - 1.1 * f * f), (.022,) * 3
        k = ease(seg(lt, d * .45, d * .65))
        hands(z, HANG, ((.42, -.44, lerp(1.0, 1.34, k), .2, .2), (-.34, -.20, 1.02, .1, .7)), 1)
        K.face(z, brows=.2, lids=.15, jaw=T.amp(t, "Z"), yaw=lerp(-.25, .35, k), pitch=.02, blink=lt - 1.6)
        S3.wear(z)
        sh = .02 * math.sin(lt * 37) * (1 if int(lt * 1.3) % 2 else 0)
        for A, q_ in LV:
            A.rotation_euler.z = 0
        E.rotation_euler.y = sh * .08
        place(b, .25, .35, 0, lerp(.2, 2.6, k))
        C.act(t, 0, look=(.3, .3), wide=.8, brow=.6, yaw=0, arms=(1.0, 1.0), blink=lt - 2.2)
        cam((lerp(-2.0, .1, ease(u)), lerp(-4.0, -3.2, u), lerp(.65, 1.25, u)), (lerp(-.1, .35, u), 1.2, lerp(1.35, 1.65, u)), 25, roll=lerp(-.06, .04, u))
        return {}
    return anim


def s_key(S, T):
    """And who has the key? He opens his red jacket of keys: a ring as big as a wheel with forty keys, tries to choose; every one is too small for a keyhole like that, which looks down on him like an eye."""
    H_.air("dusk", tgt=(0, 0, 1.6), sunx=-9, y=60, z=-6)
    H_.salt(scale=1.5)
    H_.walls(46, 5, 29, 130)
    E, LV = bigdoor()
    E.location = (.2, 1.0, -.55)
    b = H_.burghi()
    RG = K.empty("rg", (0, 0, 0))
    K.prim("torus", "rg", H_.GOLD(), RG, rot=(PI / 2, 0, 0), major_radius=.30, minor_radius=.014, major_segments=90)
    KY = []
    mt = (H_.GOLD(), K.pbr("kys", (.68, .66, .58), .25, .9), K.pbr("kyr", (.70, .14, .03), .3, coat=.6), K.pbr("kyt", H_.TURQ, .3, coat=.6))
    for i in range(26):
        A = K.empty("ky", (0, 0, 0), RG)
        m = mt[i % 4]
        s = .8 + .5 * ((i * 7) % 5) / 4
        K.prim("torus", "ky", m, A, loc=(0, 0, -.045 * s), rot=(PI / 2, 0, 0), major_radius=.034 * s, minor_radius=.009, major_segments=30)
        K.tube("ky", [(0, 0, -.075 * s), (0, 0, -.14 * s), (0, 0, -.21 * s)], .010, m, A)
        for z_ in (-.17, -.20):
            K.prim("cube", "ky", m, A, loc=(.022, 0, z_ * s), scale=(.020, .006, .009), size=2)
        KY.append((A, 2 * PI * i / 26))
    EG = K.prim("uv_sphere", "eg", K.pbr("egl", (.2, 1, .85), .4, emit=(.2, 1, .8), es=5.), None, segments=20, ring_count=12, radius=.03)

    def anim(t, lt, u):
        s = T.amp(t, "B")
        w = math.sin(lt * 10)
        place(b, -.15, -.15, 0, .12 * math.sin(lt * 2))
        C.act(t, s, look=(.3 * math.sin(lt * 7), lerp(-.6, .9, ease(seg(lt, .7, 1.1)))), wide=.8, brow=-.4, nod=lerp(.1, -.2, ease(seg(lt, .7, 1.1))), arms=(1.5, 1.5), blink=lt - 1.2)
        bpy.context.view_layer.update()
        p, q = bpy.data.objects["b_hand.-1"].matrix_world.translation, bpy.data.objects["b_hand.1"].matrix_world.translation
        RG.location = ((p.x + q.x) / 2, min(p.y, q.y) - .05, p.z - .10)
        RG.rotation_euler = (.1, .12 * w, 0)
        for A, a in KY:
            b_ = a + lt * 1.4
            A.location = (.30 * math.cos(b_), 0, .30 * math.sin(b_))
            A.rotation_euler = (0, .3 * math.sin(lt * 12 + a * 5) - .12 * w, a)
        EG.location = (.2 + .035 * math.sin(lt * 5), .86, 1.50 + .02 * math.sin(lt * 3))
        cam((lerp(-1.2, .4, ease(u)), lerp(-2.9, -3.4, u), lerp(1.45, .75, u)), (lerp(-.05, .05, u), 0, lerp(1.0, 1.35, u)), 26, roll=lerp(.08, -.06, u))
        return {}
    return anim


def s_go(S, T):
    """Come, we ask the scene of the crime. They run into the setting sun: long shadows, he pulls the hotel's desk behind him on a string, bell ringing, the fish on top."""
    H_.air("dusk", tgt=(0, 0, 1), sunx=0, y=70, z=-3, disc=False)
    H_.salt(scale=1.5)
    H_.walls(60, 4.0, 31, 150)
    K.prim("uv_sphere", "sn", K.pbr("snm2", (1, .62, .20), .5, emit=(1, .50, .10), es=4.), None, loc=(0, 58, 6.5), scale=(8, .5, 8), segments=90, ring_count=50)
    K.light("SUN", (0, 30, 9), 3.2, (1, .60, .26), .03, None).rotation_euler = (-1.25, 0, PI)
    z = H_.ziad((0, 0, 0), PI)
    b = H_.burghi()
    F = H_.Fish((0, 0, 0), 0, .9)
    RP = K.mesh("rpp", [(0, 0, 0)] * 24, [(3 * i + k, 3 * i + (k + 1) % 3, 3 * i + 3 + (k + 1) % 3, 3 * i + 3 + k) for i in range(7) for k in range(3)], K.pbr("rpm", (.66, .46, .22), .9), None)

    def anim(t, lt, u):
        y = lerp(.2, 6.5, u ** 1.1)
        ph = lt * 9
        z.location = (-.55, y + .5, .05 * abs(math.sin(ph)))
        z.rotation_euler = (.10, 0, PI + .05 * math.sin(ph))
        s = math.sin(ph)
        hands(z, HANG, ((.34, -.30 * s, 1.08 + .10 * s, .1, .8), (-.34, .30 * s, 1.08 - .10 * s, .1, .8)), 1)
        K.face(z, brows=.4, jaw=T.amp(t, "Z"), yaw=-.5 * (lt < 1.2), blink=lt - 1.)
        S3.wear(z)
        place(b, .55, y, .06 * abs(math.sin(ph * .8)), PI + .15 * math.sin(lt * 4))
        C.act(t, 0, look=(0, .2), wide=.6, brow=.7, arms=(1.2, 2.0 + .3 * s), blink=lt - 1.)
        F.R.location = (.45 + .12 * math.sin(lt * 4), y - 1.5, .06 * abs(math.sin(lt * 12)))
        F.pose(t, look=(0, .3), wide=.9, yaw=.2 * s, sad=.4)
        a, c = Vector((.55, y - .2, .95)), Vector(F.R.location) + Vector((0, .2, .35))
        co = []
        for i in range(8):
            f = i / 7
            p = a.lerp(c, f)
            p.z -= .10 * math.sin(PI * f)
            for k in range(3):
                co += (p.x + .010 * math.cos(k * 2.09), p.y, p.z + .010 * math.sin(k * 2.09))
        RP.data.vertices.foreach_set("co", co)
        RP.data.update()
        cam((lerp(-1.1, .5, ease(u)), lerp(-3.9, -3.1, u), lerp(.40, 1.5, u)), (lerp(.05, 0, u), y, lerp(1.0, 1.05, u)), 25, roll=lerp(-.05, .05, u))
        return {}
    return anim
