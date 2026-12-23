"""FILM 12, scene 12: evening in the desert. Somebody sleeps under their feet, and only one sound wakes him.

Lines: 0 B there is nobody here! Sand, and sand, and sand! | 1 Z he is asleep. Under your feet | 2 B since when? | 3 Z since months. He sleeps most of the year | 4 B and what does he eat all this time? | 5 Z one meal may last him a year |
6 B and I am hungry after an hour! | 7 B and who wakes him? Does he have an alarm clock? | 8 Z the sound of the rain. He feels it from under the earth | 9 B then I shall rain myself! | (he drums on the desert with ten umbrellas) | 10 B he did not believe me! | 11 Z no need for tricks. And look at the horizon
"""
import math
import random

try:
    import bpy
    import cast as C
    import grove as G
    import kit as K
    import nerves as W
    import numpy as np
    import rain as R
    import sea5 as Z5
    import space3 as S3
    import tambora as TB
    import villa as V
    from f402_crowd import place
    from mathutils import Vector
    from m001_knock import HANG, UP, cam, hands, live
    seg, ease, lerp = K.seg, K.ease, K.lerp
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
FULL = ("s_drum",)
SOURCES = [(3, 3, "National Park Service"), (5, 5, "Arizona-Sonora Desert Museum"), (8, 8, "Arizona-Sonora Desert Museum")]


def shots(T):
    w = T.w
    return [dict(t0=0, f=live(s_nobody)), dict(t0=w(1) - .3, f=live(s_asleep)), dict(t0=w(2) - .3, f=live(s_since)), dict(t0=w(3) - .3, f=live(s_months)), dict(t0=w(4) - .3, f=live(s_eat)), dict(t0=w(5) - .3, f=live(s_meal)),
            dict(t0=w(6) - .3, f=live(s_hungry)), dict(t0=w(7) - .3, f=live(s_clock)), dict(t0=w(8) - .3, f=live(s_sound)), dict(t0=w(9) - .3, f=live(s_iwill)), dict(t0=T.we(9) + .1, f=live(s_drum)),
            dict(t0=w(10) - .3, f=live(s_notfooled)), dict(t0=w(11) - .3, f=live(s_horizon))]


def cut_(c=(0, -1.15), r=(.52, .40), look="evening", sunx=1., k=1., seed=1):
    """The desert cut open: sky and dunes above, the burrow below."""
    R.light(look, sunx)
    R.sand(look, seed, (110, 60), 29.4, n=170)
    B = R.Burrow(c, r, look, seed=seed)
    a = K.light("AREA", (c[0] - 1.1, -3.0, c[1] + .8), 40 * k, (1, .70, .36), .9, (c[0], -.4, c[1]))
    b = K.light("AREA", (c[0] + 1.6, -2.6, c[1] - .2), 14 * k, (.25, .85, .75), .8, (c[0], -.4, c[1]))
    a.visible_glossy = b.visible_glossy = False
    return B


def s_nobody(S, T):
    """There is nobody here! Sand, and sand, and sand! The sun stands low, the shadows are as long as streets; he turns on his wheel, a claw over his visor, and at each "sand" looks the other way."""
    R.light("evening", 1, 90)
    R.sand("evening", 1, (150, 130), 45, n=330)
    R.Stall((-3.4, 5.0, 0), .35, 18)
    R.cactus((3.4, 3.0, 0), 1.1)
    b = R.burghi()
    n = len(T.lines[0]["words"])
    d = T.we(0) - T.w(0) + .5

    def anim(t, lt, u):
        s = T.amp(t, "B")
        q = lt / d
        yw = .9 * math.sin(2 * PI * (q * 1.4 - .1))
        place(b, 0, -.2, .02 * abs(math.sin(lt * 5)), yw)
        C.act(t, s, look=(.7 * math.sin(2 * PI * q * 1.4), .1), wide=.5, brow=lerp(.4, -.5, q), tilt=.08 * yw, arms=(1.2, 2.75), blink=lt - 1.4)
        k = ease(u)
        cam((lerp(1.4, -1.6, k), lerp(-2.9, -4.6, k), lerp(1.0, 2.3, k)), (lerp(.1, 0, k), lerp(0, 1.2, k), lerp(1.25, 1.0, k)), 21, roll=lerp(.06, -.05, u))
        return {}
    return anim


def s_asleep(S, T):
    """He is asleep. Under your feet. Ziad and Burghi stand on top; we slide down through the sand right under the wheel: the small round room."""
    B = cut_((.35, -1.30), seed=2)
    TD = R.Toad((.35, B.y - .10, B.floor), .92)
    b, z = R.burghi(), R.ziad((-.62, -.15, 0), .5)

    def anim(t, lt, u):
        TD.pose(t * .5, lids=1., squash=.10 + .05 * math.sin(lt * 2.2))
        hands(z, HANG, ((.42, -.34, .92, .5, .2), (-.38, -.12, 1.0, .2, .5)), ease(seg(lt, .5, .9)))
        K.face(z, brows=.5, jaw=T.amp(t, "Z"), yaw=.25, pitch=.10, blink=lt - .9)
        S3.wear(z)
        place(b, .35, -.10, 0, -.35)
        C.act(t, 0, look=(-.4, lerp(.1, -.9, ease(seg(lt, .8, 1.1)))), wide=.8, brow=-.6, nod=.12 * ease(seg(lt, .8, 1.1)), arms=(1.3, 1.5), blink=lt - 1.2)
        k = ease(seg(u, .15, .80))
        cam((lerp(-.9, .5, ease(u)), lerp(-4.6, -3.7, k), lerp(1.5, -.4, k)), (lerp(-.1, .15, k), 0, lerp(1.0, -.42, k)), 21, roll=lerp(-.05, .03, u))
        return {}
    return anim


def s_since(S, T):
    """Since when? He has jumped up at once and hangs by both claws from the arm of a cactus, wheel in the air, so as not to tread on anybody."""
    R.light("evening", -1)
    R.sand("evening", 3)
    CA, ey = R.cactus((-.50, .25, 0), 1.25, 2, True)
    b = R.burghi()

    def anim(t, lt, u):
        s = T.amp(t, "B")
        w = .16 * math.sin(lt * 5)
        place(b, .16 + .5 * w, -.05, .62, -.1)
        b.rotation_euler.y = -w
        C.act(t, s, look=(.1, lerp(-.9, .1, ease(seg(lt, .3, .6)))), wide=.9, brow=-.5, tilt=.8 * w, arms=(2.95, 2.95), blink=lt - .8)
        Z5.look(ey, .8, .3, .075, lt - .5, .3)
        cam((lerp(.8, .1, ease(u)), lerp(-3.4, -3.0, u), lerp(.9, 1.2, u)), (0, 0, lerp(1.35, 1.45, u)), 22, roll=lerp(.05, -.05, u))
        return {}
    return anim


def s_months(S, T):
    """Since months. He sleeps most of the year. The time-lapse: above, sun after sun flies over, shadows sweep round the cactus, a flower opens and falls; below, not a thing changes, only the belly goes up and down."""
    K.world((.10, .10, .06), 1)
    G.H_.gradient((0, 60, -20), (330, 110), [(0, (.80, .44, .14)), (.19, (.90, .62, .26)), (.4, (.30, .50, .40)), (1, (.03, .22, .26))], 1.)
    R.sand("noon", 4, (110, 60), 29.4, n=170)
    B = R.Burrow((-.05, -1.12), (.56, .42), seed=4)
    TD = R.Toad((-.05, B.y - .12, B.floor), 1.0)
    CA, _ = R.cactus((1.15, .5, 0), .62, 3)
    K.light("AREA", (-1.2, -3.0, -.4), 42, (1, .70, .36), .9, (0, -.4, -1.1)).visible_glossy = False
    K.light("AREA", (1.6, -2.6, -1.3), 14, (.25, .85, .75), .8, (0, -.4, -1.1)).visible_glossy = False
    SU = K.light("SUN", (0, 0, 9), 3., (1, .80, .50), .03, None)
    SB = K.prim("uv_sphere", "sun", K.pbr("sunb", (1, .7, .2), .5, emit=(1, .60, .14), es=3.), None, scale=(1.5,) * 3, segments=40, ring_count=24)
    FL = K.empty("fl", (-.95, -.30, 0))
    K.tube("fl", [(0, 0, 0), (.02, 0, .16), (0, 0, .30)], .008, K.pbr("cag", (.05, .24, .07), .7), FL)
    PT = []
    for i in range(8):
        A = K.empty("pt", (0, 0, .30), FL)
        A.rotation_euler.z = i * PI / 4
        P_ = K.empty("pt", (0, 0, 0), A)
        K.prim("uv_sphere", "fl", K.pbr("ptl", (.95, .30, .02), .6, sss=.2), P_, loc=(0, -.055, 0), scale=(.028, .06, .008), segments=20, ring_count=12)
        PT.append(P_)
    K.prim("uv_sphere", "fl", R.GOLD(), FL, loc=(0, 0, .30), scale=(.024,) * 3, segments=20, ring_count=14)

    def anim(t, lt, u):
        TD.pose(t * .5, lids=1., squash=.10 + .06 * math.sin(lt * 2.4))
        p = (lt * .95) % 1
        a = lerp(-1.25, 1.25, p)
        SU.rotation_euler = (-.55, -a, 0)
        SU.data.energy = 3.4 * math.cos(a) ** .6
        SB.location = (30 * math.sin(a), 52, 2 + 13 * math.cos(a))
        g = seg(u, .08, .35)
        f = seg(u, .62, .85)
        FL.scale = (1, 1, max(.001, ease(g) * (1 - .55 * f)))
        FL.rotation_euler.y = 1.1 * ease(f)
        for P_ in PT:
            P_.rotation_euler.x = lerp(1.3, .15, ease(seg(u, .25, .45))) - 1.2 * f * 0 + (-.9 * f)
        cam((lerp(-1.1, .7, ease(u)), lerp(-4.5, -3.9, u), lerp(.30, -.25, u)), (0, 0, lerp(-.30, -.42, u)), 22, roll=lerp(-.05, .05, u))
        return {}
    return anim


def food(k):
    """k = 0 sandwich, 1 pot, 2 bananas, 3 cheese."""
    E = K.empty("fd%d" % k, (0, 0, 0))
    if k == 0:
        for i, (c, z, s) in enumerate((((.80, .50, .20), 0, .045), ((.12, .42, .05), .05, .012), ((.85, .10, .02), .075, .014), ((.95, .65, .10), .10, .012), ((.80, .50, .20), .15, .045))):
            K.prim("cube", "fd", K.pbr("fd0%d" % i, c, .8, sss=.1), E, loc=(0, 0, z), scale=(.15 + .01 * (i % 2), .12, s), size=2, bevel=.012)
    elif k == 1:
        V.lathe("fd", [(0, 0), (.15, 0), (.19, .08), (.18, .20), (.20, .22), (.0, .22)], K.pbr("pot", R.VERM, .3, coat=.7), E, n=60)
        V.lathe("fd", [(.20, .225), (.10, .27), (.02, .28), (.03, .32), (0, .33)], K.pbr("pot", R.VERM, .3, coat=.7), E, n=60)
    elif k == 2:
        for i in range(4):
            a = -.5 + .33 * i
            K.tube("fd", [(0, 0, .26), (.10 * math.sin(a) + .02, -.10, .18), (.14 * math.sin(a), -.13, .06), (.10 * math.sin(a), -.08, -.02)], .030, K.pbr("ban", (.98, .68, .06), .5, coat=.2), E, [.4, 1, 1.05, .4])
    else:
        V.lathe("fd", [(0, 0), (.17, 0), (.18, .02), (.18, .10), (.17, .12), (0, .12)], K.pbr("che", (.98, .66, .12), .5, sss=.3), E, n=60)
    return E


def s_eat(S, T):
    """And what does he eat all this time? A picnic cloth on the dune, and Burghi throws one thing after the other out of a basket behind him: sandwich, pot, bananas, cheese, all in the air."""
    R.light("evening", 1)
    R.sand("evening", 5)
    b = R.burghi()
    m, m2 = R.cloth(R.VERM), R.cloth(R.CREAM)
    for i in range(12):
        for j in range(8):
            K.prim("cube", "pc", m if (i + j) % 2 else m2, None, loc=(-1.1 + .2 * i, -.95 + .2 * j, .012 + .01 * math.sin(i * 1.3 + j)), scale=(.1, .1, .008), size=2)
    BK = K.empty("bsk", (0, -.55, .02))
    V.lathe("bsk", [(0, 0), (.24, 0), (.29, .26), (.31, .28), (.27, .28), (.22, .03), (0, .02)], K.pbr("bsw", (.62, .34, .08), .8, bump=.7, bscale=40), BK, n=60)
    K.tube("bsk", [(-.29, 0, .27), (-.20, 0, .52), (0, 0, .60), (.20, 0, .52), (.29, 0, .27)], .018, K.pbr("bsw", (.62, .34, .08), .8), BK)
    F = [food(i % 4) for i in range(7)]

    def anim(t, lt, u):
        s = T.amp(t, "B")
        place(b, 0, .10, 0, .05)
        sw = math.sin(lt * 12)
        C.act(t, s, look=(.1, -.7), wide=.4, brow=.2, nod=.18, tilt=.08 * sw, arms=(1.9 + .8 * sw, 1.9 - .8 * sw), blink=lt - 1.2)
        for i, f in enumerate(F):
            g = lt - .15 - .27 * i
            sd = 1 if i % 2 else -1
            f.location = (sd * (.1 + .75 * g), -.50 + .55 * g, .45 + 3.1 * g - 2.4 * g * g) if g > 0 else (0, -.55, .10)
            f.rotation_euler = (g * 3, g * 4 * sd, 0) if g > 0 else (0, 0, 0)
        cam((lerp(-1.1, .7, ease(u)), lerp(-3.9, -3.4, u), lerp(1.1, 1.3, u)), (0, 0, 1.10), 21, roll=lerp(-.06, .05, u))
        return {}
    return anim


def s_meal(S, T):
    """One meal may last him a year. A festive table under the earth: candle, plate, napkin round the neck, a mountain of termites; it goes down in one; the toad is twice as wide, pats itself, and is asleep already."""
    B = cut_((0, -1.30), (.95, .56), seed=5, k=1.1)
    TD = R.Toad((0, B.y - .02, B.floor + .10), 1.05)
    nk = R.cloth(R.CREAM)
    NP = K.empty("np", (0, -.215, .15), TD.B)
    K.mesh("np", [(-.10, 0, .03), (.10, 0, .03), (0, -.10, -.13)], [(0, 1, 2)], nk, NP, smooth=False).modifiers.new("t", "SOLIDIFY").thickness = .006
    TB_ = K.empty("tbl", (0, B.y - .52, B.floor))
    K.prim("cylinder", "tbl", R.mat("gwt", (.55, .28, .10), .45, coat=.4, bump=.3, bscale=6), TB_, loc=(0, 0, .06), radius=.34, depth=.03, vertices=70)
    V.lathe("tbl", [(0, .078), (.15, .078), (.20, .10), (.205, .105), (.15, .088), (0, .086)], K.pbr("cre", R.CREAM, .3, coat=.6), TB_, n=60)
    K.prim("cylinder", "tbl", K.pbr("cre", R.CREAM, .3, coat=.6), TB_, loc=(.27, 0, .15), radius=.014, depth=.15, vertices=20)
    fl = K.prim("uv_sphere", "tbl", K.pbr("fla", (1, .55, .10), .5, emit=(1, .48, .06), es=4.), TB_, loc=(.27, 0, .25), scale=(.013, .013, .032), segments=20, ring_count=16)
    K.light("POINT", (.27, -.03, .28), 3.5, (1, .62, .24), .03, None, TB_)
    q = random.Random(4)
    tm = K.pbr("trm", (.86, .56, .20), .4, coat=.5)
    p = K.prim("uv_sphere", "tr", tm, None, scale=(1, 1, 1), segments=16, ring_count=12)
    p.hide_render = True
    L = []
    for i in range(130):
        o = bpy.data.objects.new("trm", p.data)
        K.link(o)
        a, r = i * 2.4, .135 * (i / 130) ** .5
        h = .10 + .14 * (1 - r / .135) * q.uniform(.4, 1)
        L.append((o, Vector((r * math.cos(a), B.y - .52 + r * math.sin(a), B.floor + h)), q.uniform(0, 3), q.random()))
        o.scale = (.018, .009, .009)

    def anim(t, lt, u):
        k = seg(u, .22, .50)
        full = ease(seg(u, .26, .58))
        z_ = ease(seg(u, .74, .86))
        TD.pose(t, look=(0, lerp(-.6, .1, full)), wide=.8 * (1 - full), talk=(1 if .20 < u < .52 else 0) * (.6 + .4 * math.sin(lt * 30)), squash=-.03 + .0 * full, lids=lerp(0, 1, z_), arms=.55 * (seg(u, .1, .2) - seg(u, .52, .58)))
        TD.B.scale = (1 + .62 * full, 1 + .30 * full, 1 + .22 * full + .02 * math.sin(lt * 3))
        mo = Vector((0, TD.R.location.y - .30, TD.R.location.z + .19))
        for o, v, r, a in L:
            g = seg(k, .75 * a, .75 * a + .25)
            o.location = v.lerp(mo, g) + Vector((0, 0, .10 * math.sin(PI * g)))
            o.rotation_euler = (r, 0, r * 3 + 6 * g)
            o.scale = (.018, .009, .009) if g < 1 else (.0001,) * 3
        fl.scale.z = .032 * (1 + .15 * math.sin(t * 17))
        cam((lerp(.8, -.4, ease(u)), lerp(-3.4, -2.7, u), lerp(-.75, -1.05, u)), (0, 0, lerp(-1.24, -1.28, u)), 23, roll=lerp(.04, -.04, u))
        return {}
    return anim


def s_hungry(S, T):
    """And I am hungry after an hour! A sandwich as tall as he is himself; one bite and the middle is gone; crumbs everywhere, his bell swings."""
    R.light("evening", -1)
    R.sand("evening", 6)
    b = R.burghi()
    F = K.empty("bigs", (0, 0, 0))
    L = [((.80, .50, .20), .045), ((.12, .42, .05), .012), ((.85, .10, .02), .016), ((.95, .65, .10), .012), ((.62, .30, .10), .022), ((.12, .42, .05), .012), ((.80, .50, .20), .030), ((.95, .65, .10), .012), ((.85, .10, .02), .016), ((.80, .50, .20), .055)]
    z = 0
    ob = []
    for i, (c, h) in enumerate(L):
        z += h
        o = K.prim("cylinder", "bs", K.pbr("bs%d" % (int(c[0] * 100)), c, .8, sss=.1), F, loc=(0, 0, z), radius=.17 + .014 * (i % 3), depth=2 * h, vertices=50, bevel=.01)
        z += h
        ob.append(o)
    CR = W.Dots(140, (.85, .55, .24), .1, "cr")
    q = np.random.default_rng(6)
    N = q.normal(0, 1, (140, 3))
    r_ = q.uniform(.006, .018, 140)
    d = T.we(6) - T.w(6) + .5
    h = d * .55

    def anim(t, lt, u):
        s = T.amp(t, "B")
        g = lt - h
        place(b, -.22, .05, 0, .30)
        lean = math.sin(PI * seg(lt, h - .25, h + .2))
        C.act(t, s, look=(.4, .1), wide=.4 + .5 * lean, brow=.6, yaw=.12, nod=.12 * lean, tilt=.06 * math.sin(lt * 5), arms=(2.0, 2.0), blink=lt - .7)
        F.location, F.rotation_euler = (.46 - .20 * lean, -.42, .84), (0, .05 * math.sin(lt * 7), .3)
        for i, o in enumerate(ob):
            o.location.x = -.0 if g < 0 else 0
            o.scale = (1, 1, 1) if g < 0 or not 3 <= i <= 7 else (.45, .45, 1)
        gg = max(0, g)
        X = np.array((.32, -.50, 1.15)) + N * .30 * (1 - math.exp(-3 * gg)) + np.array((0, -.1 * gg, .5 * gg - 1.7 * gg * gg))
        CR.set(X, r_ * (g > 0))
        cam((lerp(-.8, .5, ease(u)), lerp(-3.0, -2.6, u), lerp(1.1, 1.3, u)), (.02, 0, 1.25), 22, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_clock(S, T):
    """And who wakes him? Does he have an alarm clock? He has dug one up, as big as a wheel; it rings, jumps, its two bells shake; he throws himself on top to keep it quiet."""
    R.light("evening", 1)
    R.sand("evening", 7)
    b = R.burghi()
    E = K.empty("clk", (0, 0, 0))
    K.prim("cylinder", "clk", K.pbr("prt2", R.TEAL, .35, coat=.7), E, loc=(0, 0, .40), rot=(PI / 2, 0, 0), radius=.36, depth=.22, vertices=90, bevel=.03)
    K.prim("cylinder", "clk", K.pbr("cre", R.CREAM, .4, coat=.4), E, loc=(0, -.112, .40), rot=(PI / 2, 0, 0), radius=.31, depth=.01, vertices=90)
    K.prim("torus", "clk", R.GOLD(), E, loc=(0, -.11, .40), rot=(PI / 2, 0, 0), major_radius=.33, minor_radius=.025, major_segments=90)
    for i in range(12):
        a = i * PI / 6
        K.prim("cube", "clk", R.INK(), E, loc=(.26 * math.sin(a), -.120, .40 + .26 * math.cos(a)), rot=(0, a, 0), scale=(.010, .004, .030 if i % 3 == 0 else .016), size=2)
    HN = []
    for l, w in ((.15, .013), (.22, .009)):
        A = K.empty("hn", (0, -.126, .40), E)
        K.prim("cube", "clk", R.INK(), A, loc=(0, 0, l / 2), scale=(w, .004, l / 2), size=2)
        HN.append(A)
    BL = []
    for s in (-1, 1):
        A = K.empty("bl", (s * .20, 0, .78), E)
        A.rotation_euler.y = s * .45
        V.lathe("clk", [(.15, 0), (.145, .05), (.10, .11), (.02, .14), (0, .14)], R.GOLD(), A, n=50)
        BL.append(A)
        K.tube("clk", [(s * .20, 0, .10), (s * .28, 0, -.02)], .025, R.GOLD(), E)
    HM = K.empty("hm", (0, 0, .76), E)
    K.tube("clk", [(0, 0, 0), (0, 0, .14)], .010, R.INK(), HM)
    K.prim("uv_sphere", "clk", R.INK(), HM, loc=(0, 0, .15), scale=(.03,) * 3, segments=20, ring_count=14)
    d = T.we(7) - T.w(7) + .5
    a_ = T.w(7, 2) - T.w(7) + .2
    DU = W.Dots(120, (.90, .56, .22), .1, "du")
    q = np.random.default_rng(2)
    N = q.normal(0, 1, (120, 3))

    def anim(t, lt, u):
        s = T.amp(t, "B")
        g = lt - a_
        r = 1. if g > .15 else 0.
        up = ease(seg(lt, a_ - .3, a_))
        j = .10 * abs(math.sin(lt * 14)) * r
        place(b, -.50, .10, .03 * r * abs(math.sin(lt * 14)), .45)
        C.act(t, s, look=(.7, -.2), wide=.3 + .7 * r, brow=lerp(.6, -.8, r), yaw=.15, tilt=.10 * math.sin(lt * 26) * r, arms=(lerp(1.4, 2.8, r), lerp(1.6, 2.4, up)), blink=lt - .8)
        E.location = (.40, -.35, lerp(-1.1, .02, up) + j)
        E.rotation_euler = (0, .09 * math.sin(lt * 37) * r, -.12)
        HM.rotation_euler.y = .55 * math.sin(lt * 60) * r
        HN[0].rotation_euler.y, HN[1].rotation_euler.y = 2.4 + lt * .3, lt * 4
        gg = max(0, lt - a_ + .3)
        DU.set(np.array((.40, -.35, .06)) + N * (.25, .22, .10) * (1 - math.exp(-3 * gg)) + np.array((0, 0, .35 * gg - .5 * gg * gg)), .016 * math.exp(-1.2 * gg) * (gg > 0))
        cam((lerp(-1.0, .5, ease(u)), lerp(-3.4, -3.0, u), lerp(1.2, 1.05, u)), (.05, 0, lerp(1.10, 1.0, u)), 22, roll=lerp(-.05, .06, u))
        return {}
    return anim


def s_sound(S, T):
    """The sound of the rain. He feels it from under the earth. Drops as big as fists hit the skin of the desert like a drum; from each a ring of light runs down through the layers; it reaches the room; one lid opens: gold."""
    B = cut_((0, -1.35), look="storm", seed=8, k=.8)
    TD = R.Toad((0, B.y - .12, B.floor), 1.0)
    DR = R.Drops(60, ((-3, 3), (-.7, 2.5), (0, 3.2)), (.30, .85, .78), .5, (.018, .034), 2.2, 7, "wtr")
    HT = [(-.9, .25), (.7, .75), (-.2, 1.2), (1.2, 1.65), (-.5, 2.1), (.3, 2.5), (-1.3, 2.9), (.1, 3.3)]
    ring = [K.empty("ri%d" % i, (0, 0, 0)) for i in range(16)]
    m = K.pbr("rgl", (1, .70, .28), .5, emit=(1, .58, .16), es=1.8, alpha=.75)
    for e in ring:
        n = 60
        K.tube("ri", [(math.cos(PI + PI * i / n), 0, math.sin(PI + PI * i / n)) for i in range(n + 1)], .007, m, e).visible_shadow = False
    SP = W.Dots(96, (.45, .92, .85), .5, "sps")
    q = np.random.default_rng(3)
    a, v = q.uniform(0, 6.28, 96), q.uniform(.5, 1.3, 96)

    def anim(t, lt, u):
        DR.set(t, 7.)
        w = 0.
        for i, e in enumerate(ring):
            x, t0 = HT[i // 2]
            g = lt - t0 - .16 * (i % 2)
            r = 1.15 * g
            on = 0 < g < 1.5
            e.location = (x, -.66, 0)
            e.scale = (max(1e-4, r) if on else 1e-4,) * 3
            if on:
                w = max(w, 1 - abs(r - 1.1) * 4)
        X, Rr = [], []
        for j in range(96):
            x, t0 = HT[j // 12]
            g = lt - t0
            X.append((x + .35 * g * math.cos(a[j]) * v[j], -.45 + .3 * g * math.sin(a[j]), max(0, 1.5 * v[j] * g - 4.2 * g * g)))
            Rr.append(.014 if 0 < g < .5 else 0)
        SP.set(np.array(X), np.array(Rr))
        o = ease(seg(u, .60, .70))
        TD.pose(t * .7, look=(0, .7 * o), lids=1 - .85 * o, wide=0, squash=.10 - .06 * o + .03 * w, tilt=.03 * math.sin(lt * 30) * max(0, w))
        TD.e[0][2].rotation_euler.x = 1.62 if u < .80 else lerp(1.62, .1, ease(seg(u, .80, .88)))
        k = ease(u)
        cam((lerp(-1.0, .15, k), lerp(-4.6, -2.7, k), lerp(.5, -.95, k)), (0, 0, lerp(-.35, -1.15, k)), 23, roll=lerp(-.06, .05, u))
        return {}
    return anim


def s_iwill(S, T):
    """Then I shall rain myself! He snaps ten umbrellas out of the barrel, one between each pair of claws, a drummer before his solo."""
    R.light("evening", 1)
    R.sand("evening", 9)
    b = R.burghi()
    U = [R.Um(i, .40, .80, name="dr%d" % i, o=0) for i in range(10)]
    R.barrel((-1.0, .4, 0), None, 3, 4)

    def anim(t, lt, u):
        s = T.amp(t, "B")
        place(b, 0, 0, .12 * abs(math.sin(lt * 7)), .06 * math.sin(lt * 7))
        C.act(t, s, look=(.05, .1), wide=.3, brow=1., tilt=.10 * math.sin(lt * 7), arms=(2.5 + .15 * math.sin(lt * 14), 2.5 - .15 * math.sin(lt * 14)), blink=lt - 1.2)
        k = ease(seg(lt, .2, .55))
        for i, x in enumerate(U):
            sd = -1 if i < 5 else 1
            j = i % 5
            R.hold(b, x.E, sd, (0, -.05, 0), (0, sd * (lerp(.1, .30 + .30 * j, k)), lt * 2))
        cam((lerp(.9, -.2, ease(u)), lerp(-3.7, -3.2, u), lerp(.8, 1.1, u)), (0, 0, 1.42), 21, roll=lerp(.06, -.05, u))
        return {}
    return anim


def s_drum(S, T):
    """The rain made by hand: ten umbrellas hop on their points over the desert skin, tap tap tap, he in the middle, whirling, beating with two of them; sand jumps up from every stroke."""
    R.light("evening", -1)
    h = R.sand("evening", 10)
    b = R.burghi()
    U = [R.Um(i, .40, .80, name="dr%d" % i, o=0) for i in range(10)]
    DU = W.Dots(240, (.90, .56, .22), .1, "du")
    q = np.random.default_rng(5)
    a_, v = q.uniform(0, 6.28, 240), q.uniform(.4, 1.2, 240)
    P = [(1.05 * math.cos(i * PI / 4 + .3), .75 * math.sin(i * PI / 4 + .3) - .1) for i in range(8)]

    def anim(t, lt, u):
        place(b, .10 * math.sin(lt * 5), 0, .16 * abs(math.sin(lt * 9.4)), lt * 2.4)
        C.act(t, 0, look=(.3 * math.sin(lt * 9), -.2), wide=.2, brow=.9, tilt=.16 * math.sin(lt * 9.4), nod=.08, arms=(1.7 + .9 * math.sin(lt * 18.8), 1.7 - .9 * math.sin(lt * 18.8)), blink=(lt % 1.4) - 1.)
        for i in (8, 9):
            R.hold(b, U[i].E, 1 if i == 8 else -1, (0, -.05, 0), (PI * .8, 0, 0))
        X, Rr = [], []
        for i, (x, y) in enumerate(P):
            ph = (lt * 3.0 + i * .375) % 1
            z = .42 * 4 * ph * (1 - ph)
            U[i].E.location = (x, y, .90 + z)
            U[i].E.rotation_euler = (PI + .10 * math.sin(lt * 5 + i), .12 * math.cos(lt * 4 + i), lt * 3)
            g = ph / 3.
            for j in range(30):
                k = i * 30 + j
                X.append((x + .8 * g * v[k] * math.cos(a_[k]), y + .8 * g * v[k] * math.sin(a_[k]), .03 + 1.6 * v[k] * g - 4.6 * g * g))
                Rr.append(.012 * (1 - ph) + .002)
        DU.set(np.array(X), np.array(Rr))
        cam((lerp(-1.9, 1.5, ease(u)), lerp(-3.9, -3.6, u), lerp(1.9, .75, ease(u))), (0, 0, lerp(.95, 1.10, u)), 21, roll=lerp(-.10, .10, u))
        return {}
    return anim


def s_notfooled(S, T):
    """He did not believe me! Below: one golden eye has opened, looks up at the ceiling where sand trickles, looks at us, shuts again; the toad pulls a leaf over itself. Above, upside down in the hole he has dug: Burghi's head."""
    B = cut_((0, -1.15), (.62, .46), seed=11)
    TD = R.Toad((-.10, B.y - .12, B.floor), 1.0)
    b = R.burghi()
    GR = W.Dots(60, (.90, .56, .22), .1, "gr")
    q = np.random.default_rng(6)
    p, x_ = q.uniform(0, 1, 60), q.normal(0, .06, 60)
    LF = K.empty("lf", (0, 0, 0))
    K.prim("uv_sphere", "lf", K.pbr("lea", (.62, .34, .05), .7, bump=.3, bscale=10), LF, scale=(.26, .20, .012), segments=50, ring_count=20)
    K.tube("lf", [(-.26, 0, .01), (0, 0, .016), (.34, 0, .02)], .008, R.mat("gwd", (.42, .20, .07), .5, coat=.4), LF)

    def anim(t, lt, u):
        s = T.amp(t, "B")
        o = seg(lt, .05, .2) - seg(u, .62, .72)
        TD.pose(t * .6, look=(lerp(.5, 0, ease(seg(u, .3, .4))), lerp(1., 0, ease(seg(u, .3, .4)))), lids=1., squash=.08 + .03 * math.sin(lt * 2.5))
        TD.e[1][2].rotation_euler.x = lerp(1.62, .25, ease(max(0, o)))
        k = ease(seg(u, .66, .86))
        LF.location, LF.rotation_euler = (lerp(.42, -.10, k), B.y - .22, B.floor + lerp(.10, .40, k) + .10 * math.sin(PI * k)), (.35 * k, lerp(-1.2, .05, k), 0)
        place(b, 1.12, -.10, -.42, -.55)
        C.act(t, s, look=(-.8, -.9), wide=.7, brow=-.6, nod=.18, tilt=-.10, arms=(2.4, 1.6), blink=lt - 1.)
        ph = (p + lt * .9) % 1
        GR.set(np.stack([.12 + x_, np.full(60, B.y - .15), B.floor + .72 * (1 - ph ** 1.5)], 1), np.where(p < 1 - .6 * u, .008, 0))
        cam((lerp(-.7, .4, ease(u)), lerp(-3.7, -3.2, u), lerp(-.30, -.45, u)), (.25, 0, lerp(-.45, -.55, u)), 22, roll=lerp(-.04, .04, u))
        return {}
    return anim


def s_horizon(S, T):
    """No need for tricks. And look at the horizon. Ziad turns his back to us; beyond the last dune a wall of cloud stands, black below, gold above, and inside it, without a sound, lightning."""
    R.light("evening", 1, 90)
    R.sand("evening", 1, (150, 130), 45, n=330)
    ST = R.Storm(60, 9, 95)
    z = R.ziad((-.35, 0, 0), .5)
    b = R.burghi()
    d = T.we(11) - T.w(11) + .5
    a_ = d * .45

    def anim(t, lt, u):
        k = ease(seg(lt, a_ - .2, a_ + .5))
        z.rotation_euler.z = lerp(.5, 2.75, k)
        hands(z, HANG, ((.40, -.30, 1.10, .3, .3), (lerp(-.40, -.44, k), -.44, lerp(1.0, 1.42, k), .2, .2)), 1.)
        K.face(z, brows=.5, jaw=T.amp(t, "Z"), yaw=.2 * (1 - k), blink=lt - .9)
        S3.wear(z)
        place(b, .62, -.05, 0, lerp(-.5, -2.7, k))
        C.act(t, 0, look=(-.4, .2), wide=.8, brow=.6, arms=(1.4, 1.4), blink=lt - 1.1)
        f = max(math.exp(-6 * max(0, lt - a_ - .7)) * (lt > a_ + .7), .8 * math.exp(-7 * max(0, lt - a_ - 1.0)) * (lt > a_ + 1.0), math.exp(-5 * max(0, lt - a_ - 1.8)) * (lt > a_ + 1.8))
        ST.set(t, lerp(-3, 0, u), f, 0 if lt < a_ + 1.5 else 2)
        c = ease(u)
        cam((lerp(.9, -.4, c), lerp(-3.0, -4.6, c), lerp(1.3, 1.9, c)), (.05, 2, lerp(1.30, 1.95, c)), lerp(23, 19, c), roll=lerp(.05, -.03, u))
        return {}
    return anim
