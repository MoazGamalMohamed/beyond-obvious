"""FILM 18, scene 13: the day of the windows (Chelyabinsk, 2013).

Lines: 0 B and does it come back? I mean another one? | 1 Z a smaller one came; in Russia, in 2013 | 2 B did anybody see it before it arrived? | 3 Z no; it came from the direction of the sun and hid in its light | 4 B a swindler! what did the people do? |
5 Z they saw a strong light and ran to the windows... | (light; silence; one two three; every window) | 6 B do not stand at the glass! | 7 Z yes; the sound arrives after the light; more than a thousand people were hurt | 8 B I write this in big letters: light (nur) in the sky? keep away from the window! |
9 Z this is the most important paper you wrote in your life
"""
import math
import random

try:
    import bpy
    import cast as C
    import clinic as M
    import taiga as A
    import club as Q
    import hotel as H_
    import kit as K
    import lake as L
    import nerves as W
    import numpy as np
    import radio as D
    import rain as R
    import space3 as S3
    import villa as V
    from club import bu, zi
    from mathutils import Matrix, Quaternion, Vector
    from m001_knock import HANG, cam, hands, live
    seg, ease, lerp = K.seg, K.ease, K.lerp
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
SOURCES = [(1, 1, "Planetary Society"), (3, 3, "Planetary Society"), (5, 5, "Planetary Society"), (7, 7, "Planetary Society")]


def shots(T):
    w, e = T.w, T.we
    return [dict(t0=0, f=live(s_pan)), dict(t0=w(1) - .3, f=live(s_town)), dict(t0=w(2) - .3, f=live(s_scopes)), dict(t0=w(3) - .3, f=live(s_hide)), dict(t0=w(4) - .3, f=live(s_wanted)), dict(t0=w(5) - .3, f=live(s_flash)),
            dict(t0=w(5) + .52 * (e(5) - w(5)), f=live(s_run)), dict(t0=e(5) + .05, f=live(s_glass)), dict(t0=w(6) - .3, f=live(s_down)), dict(t0=w(7) - .3, f=live(s_race)), dict(t0=w(7) + .58 * (e(7) - w(7)), f=live(s_plaster)),
            dict(t0=w(8) - .3, f=live(s_big)), dict(t0=w(9) - .3, f=live(s_frame))]


SNOW = lambda: R.mat("snw", (.62, .56, .40), .9, bump=.4, bscale=9, sss=.25)
WALL = ((.42, .20, .055), (.12, .26, .15), (.50, .33, .12), (.30, .085, .030), (.18, .22, .10))


def flat(v, w=3.0, fl=5, col=4, name="fb"):
    """A block of flats, built once per shot and then copied; front faces -y, origin at the foot of its front. All windows are one mesh "fbw..."."""
    nm = "%s%d%d" % (name, v, fl)
    a = bpy.data.objects.get(nm)
    E = K.empty(nm if a is None else "fbc", (0, 0, 0))
    if a is not None:
        for o in list(a.children):
            c = o.copy()
            bpy.context.collection.objects.link(c)
            c.parent = E
        return E
    E.name = nm
    h = .62 * fl + .35
    K.prim("cube", "fb", R.mat("fbm%d" % v, WALL[v % 5], .9, bump=.4, bscale=10, col2=tuple(.8 * c for c in WALL[v % 5]), cscale=1), E, loc=(0, .7, h / 2), scale=(w / 2, .7, h / 2), size=2, bevel=.02)
    K.prim("cube", "fb", SNOW(), E, loc=(0, .7, h + .06), scale=(w / 2 + .05, .76, .08), size=2, bevel=.06)
    P, F, S_, G = [], [], [], []
    dx = w / col
    for f in range(fl):
        for c in range(col):
            x, z = -w / 2 + dx * (c + .5), .30 + .62 * f + .28
            i = len(P)
            P += [(x - .17, -.012, z - .20), (x + .17, -.012, z - .20), (x + .17, -.012, z + .20), (x - .17, -.012, z + .20)]
            F.append((i, i + 1, i + 2, i + 3))
            for (sx, sz, px, pz) in ((.20, .022, 0, -.215), (.20, .022, 0, .215), (.020, .22, -.185, 0), (.020, .22, .185, 0), (.008, .20, 0, 0)):
                j = len(S_)
                S_ += [(x + px + a_ * sx, -.035 * (b_ > 0) + .02, z + pz + c_ * sz) for a_ in (-1, 1) for b_ in (-1, 1) for c_ in (-1, 1)]
                G += [tuple(j + k for k in q) for q in ((0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3))]
    K.mesh("fbw", P, F, R.mat("wgl", (.10, .15, .10), .05, coat=1., emit=(1, .52, .14), es=.35), E, smooth=False)
    K.mesh("fbs", S_, G, A.CREAM(), E, smooth=False)
    return E


def town(k=1., look="dawn", seed=3, rows=6):
    """A winter town: streets of flats in ochre, moss and rust, snow on the roofs, chimneys."""
    A.air(look, k)
    K.prim("cube", "sn", SNOW(), None, loc=(0, 40, -.06), scale=(90, 70, .05), size=2)
    q = random.Random(seed)
    for r in range(rows):
        y = 5.5 + 5.2 * r
        for c in range(-6 - r, 7 + r):
            if c == 0 and r < 3:
                continue
            e = flat(q.randrange(5), 3.0, q.choice((3, 4, 5, 6)))
            e.location = (3.5 * c + q.uniform(-.1, .1), y + q.uniform(-.2, .2), 0)
    for i in range(3):
        V.lathe("ch", [(.55, 0), (.34, 6.5), (.40, 6.6), (.40, 7.0), (.28, 7.0)], R.mat("fbm3", WALL[3], .9), None, n=40).location = (-13 + 12 * i, 38, 0)


def smoke(n=500, at=((-13, 38, 7.2), (-1, 38, 7.2), (11, 38, 7.2))):
    SM = W.Dots(n, (.55, .42, .24), .25, "smk")
    d = np.random.default_rng(3).random((n, 4))
    P = np.array(at)[(d[:, 0] * len(at)).astype(int)]

    def act(t, blow=0.):
        g = (d[:, 1] + t * .06) % 1
        SM.set(np.column_stack([P[:, 0] + 3.5 * g ** 1.3 + (d[:, 2] - .5) * 1.6 * g, P[:, 1] + (d[:, 3] - .5) * g, P[:, 2] + 4.6 * g]), .10 + .42 * g * (.5 + d[:, 3]) * (1 - g) + 1e-4)
    return act


def s_pan(S, T):
    """And does it come back? I mean another one? Burghi with a cooking pot over the hat, a sieve as a shield, looks between two houses at an empty sky; a snowflake falls on his nose: he ducks."""
    town(1., "dawn", 3, 4)
    b = A.burghi()
    H = bpy.data.objects["b_head"]
    PT = K.empty("pt", (0, .02, .60), H)
    V.lathe("pt", [(.30, -.12), (.315, -.12), (.31, .12), (.28, .18), (0, .19)], A.STEEL(), PT, n=80)
    for s in (-1, 1):
        K.tube("pt", [(s * .30, 0, .02), (s * .42, 0, .05), (s * .42, 0, -.06), (s * .30, 0, -.06)], .020, A.BLACK(), PT)
    SN = W.Dots(500, (.85, .78, .58), .5, "sn")
    d = np.random.default_rng(3).random((500, 4))
    FL = K.empty("fl", (0, 0, 0))
    for i in range(6):
        a = i * PI / 3
        K.tube("fl", [(0, 0, 0), (.035 * math.cos(a), 0, .035 * math.sin(a))], .004, A.CREAM(), FL)
    A.key(1.2, (0, 1.8, 1.4))

    def anim(t, lt, u):
        s = math.sin(lt * 5)
        z_ = (d[:, 2] - lt * .16) % 1
        SN.set(np.column_stack([-5 + 10 * d[:, 0] + .2 * np.sin(lt + 9 * d[:, 3]), .4 + 9 * d[:, 1], 5 * z_]), .008 + .014 * d[:, 3])
        dk = ease(seg(u, .74, .80))
        FL.location = (.02 + .05 * math.sin(lt * 3), 1.30, lerp(2.35, 1.42, seg(u, .10, .74))) if u < .75 else (0, -50, 0)
        FL.rotation_euler.y = lt * 1.6
        bu(T, t, lt, b, .0, 1.75, .12 * s * (1 - dk), z=.06 - .30 * dk, look=(.5 * math.sin(lt * 1.6), .7 - 1.3 * dk), wide=1.05, brow=-.8, nod=-.12 + .30 * dk, tilt=.06 * s, arms=(2.0 + .6 * dk, 2.0 + .6 * dk), blink=lt - 1.9 if u < .7 else (lt - lt * 1.))
        PT.location.z = .60 - .15 * dk
        cam((lerp(-1.0, .75, ease(u)), lerp(-1.2, -1.45, u), lerp(.95, 1.35, u)), (0, 1.8, lerp(1.35, 1.22, u)), 23, roll=lerp(-.08, .07, u))
        return {}
    return anim


def s_town(S, T):
    """A smaller one came; in Russia, in 2013. We sink over snowy roofs, smoke from the chimneys, a little red tram rings through the street, all windows warm."""
    town(1.15, "dawn", 5, 6)
    sm = smoke()
    TM = K.empty("tm", (0, 0, 0))
    K.prim("cube", "tm", R.mat("trr", (.42, .050, .012), .3, coat=.9), TM, loc=(0, 0, .62), scale=(1.25, .38, .42), size=2, bevel=.08)
    K.prim("cube", "tm", A.CREAM(), TM, loc=(0, 0, 1.08), scale=(1.2, .35, .06), size=2, bevel=.04)
    for i in range(5):
        K.prim("cube", "tm", R.mat("wgl", (.10, .15, .10), .05, coat=1., emit=(1, .52, .14), es=.35), TM, loc=(-.92 + .46 * i, -.385, .74), scale=(.18, .01, .16), size=2)
    for x in (-.7, .7):
        K.prim("cylinder", "tm", A.BLACK(), TM, loc=(x, -.30, .16), rot=(PI / 2, 0, 0), radius=.16, depth=.10, vertices=30)
    for y in (3.0, 3.5):
        K.prim("cube", "rl", A.STEEL(), None, loc=(0, y, .01), scale=(40, .03, .02), size=2)

    def anim(t, lt, u):
        sm(t)
        TM.location = (lerp(6.5, -4.5, u), 3.25, .02 + .01 * math.sin(lt * 20))
        cam((lerp(-3.4, 2.0, ease(u)), lerp(-9.5, -5.0, ease(u)), lerp(11.0, 3.4, ease(u))), (lerp(1.2, -.4, u), 8, lerp(2.4, 2.3, u)), 25, roll=lerp(-.10, .06, u))
        return {}
    return anim


def s_scopes(S, T):
    """Did anybody see it before it arrived? On a hill at night a row of astronomers at their telescopes, all looking to the left into the dark; behind them, to the right, the sky grows bright. Burghi taps one on the shoulder and points."""
    A.air("night", 1.6)
    A.ground((120, 120), 40, .3, 9, SNOW())
    MN = []
    for i in range(5):
        P = A.Man((-2.0 + 1.05 * i, 2.4 + .25 * i, .1), -.75, coat=((.44, .38, .20), (.08, .20, .12), (.44, .16, .03), (.16, .10, .045), (.40, .26, .06))[i], hat=("ear", "cap", "ear", "bowler", "ear")[i], beard=((.40, .36, .26), None, (.12, .05, .02), (.13, .055, .018), None)[i], s=.95)
        e = K.empty("sc", (-.42, -.42, 1.50), P.E)
        e.rotation_euler = (0, 0, .75)
        for r, x0, x1 in ((.050, .30, -.10), (.066, -.05, -.45), (.085, -.40, -.85)):
            K.tube("sc", [(x0, 0, -.05 - x0 * .55 + .16), ((x0 + x1) / 2, 0, -.05 - (x0 + x1) * .275 + .16), (x1, 0, -.05 - x1 * .55 + .16)], r, A.BRASS(), e)
        for a in (.4, 2.5, 4.6):
            K.tube("sc", [(-.15, 0, .12), (-.15 + .35 * math.cos(a), .35 * math.sin(a), -1.45)], .018, A.WOOD(), e)
        P.arm(-1, (-.30, -.34, 1.42))
        P.arm(1, (.02, -.42, 1.42))
        P.H.rotation_euler = (-.05, 0, .1)
        MN.append(P)
    b = A.burghi()
    GL = K.prim("uv_sphere", "gl", K.pbr("gll", (1, .7, .3), .5, emit=(1, .62, .20), es=3.), None, loc=(24, 60, 9), radius=1., segments=50, ring_count=30)
    l = K.light("SUN", (18, 26, 10), 0, (1, .66, .28), .05, (0, 3, 1))
    d = np.random.default_rng(3).random((600, 4))
    SR = W.Dots(600, (1, .92, .72), 1.6, "sr")
    SR.set(np.column_stack([-60 + 120 * d[:, 0], np.full(600, 100.), 6 + 60 * d[:, 1]]), .04 + .14 * d[:, 2] ** 4)
    A.key(.9, (.6, 2.2, 1.3))

    def anim(t, lt, u):
        s = math.sin(lt * 7)
        for i, P in enumerate(MN):
            P.look(-.6, .5, .15 if i != 3 else 1)
            P.E.rotation_euler.x = .02 * math.sin(lt * 2 + i)
        g = ease(seg(u, .25, .95))
        GL.location = (lerp(30, 17, g), 60, lerp(6, 15, g))
        GL.scale = (.3 + 1.4 * g,) * 3
        l.data.energy = 3.2 * g
        tp = seg(u, .30, .60)
        bu(T, t, lt, b, 2.55, 1.75, lerp(.5, -.2, ease(seg(u, .55, .75))), z=.14, look=(lerp(-.8, .9, ease(seg(u, .55, .75))), .3), wide=1., brow=-.3, tilt=.08 * s, arms=(1.5 + .35 * s * (0 < tp < 1), lerp(1.5, 2.6, ease(seg(u, .58, .75)))), blink=9)
        cam((lerp(-1.6, 1.9, ease(u)), lerp(-3.0, -2.4, u), lerp(1.2, 1.7, u)), (lerp(.1, .95, u), 3, lerp(1.5, 1.6, u)), 22, roll=lerp(.08, -.07, u))
        return {}
    return anim


def s_hide(S, T):
    """No; it came from the direction of the sun and hid in its light. An enormous sun with a sleepy lid; the stone with a hat and dark glasses tiptoes along its edge, stops when a watcher satellite turns, holds its breath, goes on."""
    K.world((.014, .018, .012), 1)
    SU = K.prim("uv_sphere", "su", R.mat("sunb", (1, .55, .10), .8, bump=1., bscale=1.6, col2=(1, .30, .02), cscale=.7, emit=(1, .36, .03), es=.55), None, loc=(0, 26, -9.5), radius=15, segments=200, ring_count=120)
    for i in range(3):
        K.prim("uv_sphere", "sh", K.pbr("cor%d" % i, (1, .7, .2), .9, emit=(1, .50, .10), es=.5, alpha=.10 - .025 * i), None, loc=(0, 26, -9.5), radius=15.5 + .7 * i, segments=120, ring_count=70)
    d = np.random.default_rng(3).random((900, 4))
    SR = W.Dots(500, (1, .92, .72), 1.6, "sr")
    SR.set(np.column_stack([-60 + 120 * d[:500, 0], np.full(500, 80.), -10 + 60 * d[:500, 1]]), .04 + .13 * d[:500, 2] ** 4)
    FL = W.Dots(900, (1, .52, .10), 1.8, "fl")
    RK = A.Rock((0, 9, 2.0), .62, 3, hat=True)
    for s in (-1, 1):
        o = K.prim("uv_sphere", "sg", R.mat("shd", (.012, .010, .008), .05, coat=1.), RK.E, loc=(s * .30, -1.02, .16), scale=(.25, .06, .20), segments=40, ring_count=24)
    K.tube("sg", [(-.10, -1.05, .20), (0, -1.08, .23), (.10, -1.05, .20)], .030, A.BRASS(), RK.E)
    K.light("AREA", (-2.5, 1.0, 6), 420, (1, .78, .42), 2, (0, 9, 2)).visible_glossy = False
    K.light("AREA", (4, 14, 4), 500, (1, .55, .15), 2, (0, 9, 2)).visible_glossy = False
    ST = K.empty("st", (3.2, 7.4, 3.6))
    K.prim("cube", "st", A.STEEL(), ST, scale=(.22, .22, .22), size=2, bevel=.03)
    V.lathe("st", [(0, 0), (.20, .04), (.30, .14), (.31, .14), (.21, .02), (0, -.03)], A.CREAM(), ST, n=50).rotation_euler = (PI / 2, 0, 0)
    ST.children[-1].location = (0, -.24, 0)
    for s in (-1, 1):
        K.prim("cube", "st", R.mat("pvl", (.03, .12, .09), .15, coat=1.), ST, loc=(s * .75, 0, 0), scale=(.42, .015, .20), size=2)

    def anim(t, lt, u):
        n = 5.
        st = u * n
        k = (math.floor(st) + ease(min(1, (st % 1) / .55)))
        x = lerp(-3.0, 2.0, k / n)
        hp = .28 * math.sin(PI * min(1, (st % 1) / .55))
        RK.E.location = (x, 9, 2.0 - .05 * x * x + hp)
        fz = (st % 1) > .55
        RK.E.rotation_euler = (0, .10 * math.sin(st * PI), .15)
        RK.act(lt, (.9 if int(st) % 2 else -.9, 0), .0 if not fz else .35, 0)
        a = d[:, 0] * PI
        h = (d[:, 1] + lt * .25) % 1
        r = 15.05 + 1.3 * np.sin(PI * h) * d[:, 2]
        q = a + .10 * h
        FL.set(np.column_stack([r * np.cos(q), np.full(900, 25.) - 1.5, -9.5 + r * np.sin(q)]), .02 + .05 * d[:, 3])
        ST.rotation_euler = (.2, .1 * math.sin(lt), 2.2 + 1.6 * math.sin(lt * 1.3))
        cam((lerp(-2.2, 1.8, ease(u)), lerp(-1.4, .6, u), lerp(1.4, 2.8, u)), (lerp(-1.0, .9, u), 9, lerp(2.6, 2.3, u)), 23, roll=lerp(.09, -.08, u))
        return {}
    return anim


def s_wanted(S, T):
    """A swindler! What did the people do? Burghi nails a wanted board with a likeness of the stone in dark glasses on a wall; he slams the hammer, then turns to us and leans in."""
    town(.95, "dawn", 7, 3)
    WL = K.prim("cube", "wl", R.mat("brk", (.33, .115, .045), .9, bump=.7, bscale=14, col2=(.20, .070, .030), cscale=3), None, loc=(-.55, 2.3, 1.2), scale=(1.5, .08, 1.6), size=2)
    K.prim("cube", "wl", SNOW(), None, loc=(-.55, 2.3, 2.86), scale=(1.56, .14, .07), size=2, bevel=.05)
    BD = K.empty("bd", (-.72, 2.18, 1.42))
    K.prim("cube", "bd", A.PAPER(), BD, scale=(.46, .010, .58), size=2)
    RK = A.Rock((0, -.02, .06), .27, 3, hat=True, par=BD)
    RK.E.scale = (.27, .06, .27)
    for s in (-1, 1):
        K.prim("uv_sphere", "sg", R.mat("shd", (.012, .010, .008), .05, coat=1.), RK.E, loc=(s * .30, -1.02, .16), scale=(.25, .06, .20), segments=40, ring_count=24)
    for i in range(3):
        K.prim("cube", "bd", A.INK(), BD, loc=(0, -.012, -.34 - .07 * i), scale=(.30 - .05 * i, .002, .010), size=2)
    b = A.burghi()
    HM = K.empty("hm", (0, 0, 0), bpy.data.objects["b_hand.1"])
    K.tube("hm", [(0, 0, -.05), (0, -.02, .34)], .016, A.WOOD(), HM)
    K.prim("cylinder", "hm", A.STEEL(), HM, loc=(0, -.02, .36), rot=(0, PI / 2, 0), radius=.05, depth=.20, vertices=30, bevel=.008)
    A.key(1.2, (0, 1.6, 1.4))

    def anim(t, lt, u):
        h = seg(u, .0, .42)
        k = abs(math.sin(h * 3 * PI)) if h < 1 else 0
        tn = ease(seg(u, .46, .60))
        BD.rotation_euler = (0, .05 * math.sin(lt * 26) * (0 < h < 1) * (1 - k) - .05, 0)
        bu(T, t, lt, b, lerp(.22, .35, tn), lerp(1.45, 1.15, tn), lerp(-.75, .05, tn), z=.12, look=(-.6 * (1 - tn), .2 * (1 - tn)), wide=.9 + .2 * tn, brow=lerp(1., -.3, tn), nod=.10 * tn, tilt=.06 * math.sin(lt * 5), arms=(lerp(1.7 + .9 * k, 1.5, tn), lerp(2.0, 2.2, tn)), blink=lt - 2.2)
        cam((lerp(1.1, -.55, ease(u)), lerp(-1.35, -1.1, u), lerp(1.5, 1.4, u)), (lerp(-.18, .05, u), 1.7, 1.36), 23, roll=lerp(.07, -.07, u))
        return {}
    return anim


def s_flash(S, T):
    """They saw a strong light... The street; a second sun rushes over the sky from right to left, all shadows sweep round like clock hands; three people with shopping bags stand still and hold up a hand."""
    town(.55, "dusk", 5, 5)
    MN = [A.Man((x, y, 0), r, coat=c, hat=h, beard=b_, s=.95, skirt=k) for x, y, r, c, h, b_, k in ((-1.15, 2.2, .3, (.44, .16, .03), "scarf", None, True), (.15, 1.7, -.1, (.08, .20, .12), "ear", (.13, .055, .018), False), (1.25, 2.6, -.4, (.44, .38, .20), "cap", (.40, .36, .26), False))]
    for P in MN[:2]:
        K.prim("cube", "bg", A.LEATH(), P.E, loc=(-.36, -.10, .50), scale=(.13, .07, .16), size=2, bevel=.03)
        P.arm(-1, (-.34, -.08, .72))
    FB = K.prim("uv_sphere", "fb2", K.pbr("fbl", (1, .85, .5), .5, emit=(1, .72, .34), es=6.), None, radius=1.3, segments=50, ring_count=30)
    TL = W.Dots(1500, (1, .56, .14), 2.2, "tl")
    d = np.random.default_rng(3).random((1500, 4))
    l = K.light("SUN", (10, 10, 12), 0, (1, .80, .46), .015)

    def anim(t, lt, u):
        k = seg(u, .08, .95)
        f = lambda s: (34 - 62 * s, 62, 30 - 17 * s)
        p = Vector(f(k))
        FB.location = p
        on = math.sin(PI * min(1, k)) ** .6 if k > 0 else 0
        FB.scale = (.4 + 1.0 * on,) * 3
        s = k - .34 * d[:, 0] * min(1, k * 3)
        TL.set(np.column_stack([34 - 62 * s + (d[:, 1] - .5) * 2.4 * d[:, 0], np.full(1500, 62.2), 30 - 17 * s + (d[:, 2] - .5) * 2.4 * d[:, 0]]), (.06 + .22 * d[:, 3]) * (1 - d[:, 0]) * (k > 0) + 1e-4)
        l.data.energy = 8.5 * on
        v = Vector((lerp(9, -10, k), lerp(9, 7, k), 7))
        l.rotation_euler = (-v).to_track_quat("-Z", "Y").to_euler()
        for i, P in enumerate(MN):
            q = ease(seg(u, .16 + .05 * i, .34 + .05 * i))
            P.look(lerp(.8, -.8, k), .9 * q, 1.25, .8 * q)
            P.E.rotation_euler.z = (.3, -.1, -.4)[i] + PI * .0 + lerp(.35, -.35, k) * q
            P.arm(1, (lerp(.32, .16, q), lerp(-.06, -.34, q), lerp(.78, 1.62, q)))
            P.H.rotation_euler = (-.28 * q, 0, lerp(.3, -.3, k) * q)
        cam((lerp(-1.6, 1.3, ease(u)), lerp(-3.6, -3.0, u), lerp(1.0, 1.4, u)), (lerp(.2, -.1, u), 4, lerp(2.0, 2.1, u)), 21, roll=lerp(-.08, .08, u))
        return {}
    return anim


def pane(E, x, z, w=.42, h=.52, d=.0):
    """An open window hole in a wall at (x, z): frame in cream; returns the glass (thin)."""
    for sx, sz, px, pz in ((w + .05, .035, 0, -h), (w + .05, .035, 0, h), (.035, h + .05, -w, 0), (.035, h + .05, w, 0)):
        K.prim("cube", "wf", A.CREAM(), E, loc=(x + px, -.03 + d, z + pz), scale=(sx, .05 if sx > sz else .046, sz), size=2, bevel=.012)
    K.prim("cube", "wf", SNOW(), E, loc=(x, -.10 + d, z - h + .05), scale=(w + .06, .06, .03), size=2, bevel=.025)


def front(nx=4, nz=3, dx=1.30, dz=1.55, y=3.0, col=0):
    """The front of a house with nx * nz real windows; behind each a small lit room. Returns centres."""
    E = K.empty("fr", (0, y, 0))
    m = R.mat("frb%d" % col, tuple(.8 * c for c in WALL[col]), .92, bump=.8, bscale=16, col2=tuple(.45 * c for c in WALL[col]), cscale=2.5)
    C = []
    x0 = -dx * (nx - 1) / 2
    for j in range(nz):
        for i in range(nx):
            C.append((x0 + dx * i, .95 + dz * j))
    W2, H2 = .42, .52
    xs = [x0 + dx * i for i in range(nx)]
    for i in range(nx + 1):
        a = xs[i - 1] + W2 if i else xs[0] - 1.6
        b = xs[i] - W2 if i < nx else xs[-1] + 1.6
        K.prim("cube", "fw", m, E, loc=((a + b) / 2, .06, .1 + dz * nz / 2), scale=((b - a) / 2, .08, dz * nz / 2 + .4), size=2)
    zs = [.95 + dz * j for j in range(nz)]
    for j in range(nz + 1):
        a = zs[j - 1] + H2 if j else -.4
        b = zs[j] - H2 if j < nz else zs[-1] + 1.6
        K.prim("cube", "fw", m, E, loc=(0, .065, (a + b) / 2), scale=(xs[-1] + W2, .08, (b - a) / 2), size=2)
    K.prim("cube", "rm", R.mat("rmw", (.45, .26, .08), .9, emit=(1, .55, .18), es=.10), E, loc=(0, 1.6, 3), scale=(8, .05, 6), size=2)
    for x, z in C:
        pane(E, x, z)
        K.light("POINT", (x, y + .85, z + .30), 7, (1, .62, .24), .1)
    return E, C


COATS = ((.44, .16, .03), (.08, .20, .12), (.44, .38, .20), (.40, .26, .06), (.30, .085, .030), (.16, .22, .08))


def crowd(C, y, seed=3):
    q = random.Random(seed)
    MN = []
    for i, (x, z) in enumerate(C):
        k = i % 3
        P = A.Man((x, y + .42, z - 1.42), 0, coat=COATS[i % 6], hat=(None, "scarf", None, "cap")[i % 4], beard=(None if i % 4 == 1 else ((.40, .36, .26), (.12, .05, .02), None)[i % 3]), glasses=i % 5 == 0, s=1.)
        for c, b_, _ in P.LG:                                                                  # the floors hide the legs
            c.hide_render = b_.hide_render = True
        MN.append(P)
    return MN


def s_run(S, T):
    """...and ran to the windows. A house front, twelve windows; one after the other people come running, faces and hands on the glass, a cat too, all look up into the light."""
    A.air("dawn", .8)
    E, C = front()
    MN = crowd(C, 3.0)
    GL = R.mat("gls", (.75, .9, .7), .02, coat=1., alpha=.10)
    for x, z in C:
        K.prim("cube", "gg", GL, E, loc=(x, -.01, z), scale=(.42, .006, .52), size=2)
    K.prim("cube", "sn", SNOW(), None, loc=(0, 0, -.06), scale=(30, 12, .05), size=2)
    l = K.light("SUN", (-8, -9, 9), 3, (1, .78, .42), .02, (0, 3, 2))
    CT = K.empty("ct", (C[5][0] + .16, 3.02, C[5][1] - .44))
    cm = R.mat("cat", (.34, .13, .03), .95, bump=1., bscale=40)
    K.prim("uv_sphere", "ct", cm, CT, loc=(0, 0, .11), scale=(.085, .075, .12), segments=30, ring_count=20)
    K.prim("uv_sphere", "ct", cm, CT, loc=(0, -.03, .27), scale=(.075, .066, .065), segments=30, ring_count=20)
    for s in (-1, 1):
        K.prim("cone", "ct", cm, CT, loc=(s * .045, -.02, .345), radius1=.026, radius2=.002, depth=.06, vertices=16)
        K.prim("uv_sphere", "ct", A.AMBER(1.), CT, loc=(s * .028, -.090, .280), scale=(.016, .008, .018), segments=16, ring_count=10)

    def anim(t, lt, u):
        l.data.energy = 1.3 + 2.4 * math.sin(PI * u)
        for i, P in enumerate(MN):
            a = .02 + .55 * ((i * 7) % 12) / 12
            k = seg(u, a, a + .20)
            e = 1 - (1 - k) ** 3
            s = 1 if i % 2 else -1
            P.z0 = C[i][1] - 1.42
            P.walk(lt * 14 + i, 1 - e)
            P.E.location.x, P.E.location.y = C[i][0] + s * .95 * (1 - e), 3.42 + .5 * (1 - e) - .10 * e
            P.E.rotation_euler = (.04 * math.sin(lt * 3 + i), 0, -s * 1.1 * (1 - e))
            for q in (-1, 1):
                P.arm(q, (q * lerp(.32, .27, e), lerp(-.1, -.30, e), lerp(.85, 1.52 + .10 * ((i + q) % 3), e)))
            P.look(-.7, .9, 1.3, .9 * e)
            P.H.rotation_euler = (-.20 * e, .10 * math.sin(lt * 4 + i), .15 * e)
        CT.rotation_euler = (0, .05 * math.sin(lt * 4), .2)
        CT.scale.z = 1 + .04 * math.sin(lt * 5)
        cam((lerp(-1.4, 1.1, ease(u)), lerp(-3.6, -2.4, u), lerp(1.5, 2.6, u)), (lerp(-.1, .15, u), 3, lerp(2.25, 2.35, u)), 22, roll=lerp(.08, -.07, u))
        return {}
    return anim


def s_glass(S, T):
    """Light. Silence. One; two; three. A pane so close that only two noses and the light stand in it; the cat pricks its ears and jumps away; then every window at once: glass like a silver flock of birds, slow."""
    A.air("dawn", .7)
    E, C = front(col=1)
    MN = crowd(C, 3.0, 5)
    K.prim("cube", "sn", SNOW(), None, loc=(0, 0, -.06), scale=(30, 12, .05), size=2)
    GL = R.mat("gls", (.75, .9, .7), .02, coat=1., alpha=.10)
    GG = [K.prim("cube", "gg", GL, E, loc=(x, -.01, z), scale=(.42, .006, .52), size=2) for x, z in C]
    n = 1500
    q = np.random.default_rng(4).random((n, 9))
    ci = (q[:, 0] * len(C)).astype(int)
    c0 = np.array([(C[i][0], 0., C[i][1]) for i in ci])
    c0[:, 0] += (q[:, 1] - .5) * .82
    c0[:, 2] += (q[:, 2] - .5) * 1.0
    sz = .020 + .060 * q[:, 3] ** 2
    a3 = 6.283 * q[:, 4:7]
    SH = K.mesh("shd", np.zeros((3 * n, 3)), [(3 * i, 3 * i + 1, 3 * i + 2) for i in range(n)], R.mat("shg2", (.82, .84, .60), .06, coat=1., emit=(1, .85, .5), es=.35), None, smooth=False)
    l = K.light("SUN", (-8, -9, 9), 7, (1, .78, .42), .02, (0, 3, 2))
    D3 = T.w(6) - .3 - T.we(5)

    def anim(t, lt, u):
        U = .60
        g = max(0, u - U) * D3
        l.data.energy = lerp(3.4, 1.4, ease(seg(u, .06, .5)))
        gl = g if g < .12 else .12 + (g - .12) * .45
        v = np.column_stack([(q[:, 1] - .5) * 2.2, -(1.6 + 3.2 * q[:, 7]), .5 + 1.5 * q[:, 2]])
        P = c0 + v * gl
        P[:, 1] += 3.0
        P[:, 2] -= 2.4 * gl * gl
        P[:, 2] = np.maximum(P[:, 2], .01)
        w = a3 + gl * 7 * (q[:, 5:8] - .5)
        A_ = np.column_stack([np.cos(w[:, 0]), np.sin(w[:, 0]) * np.sin(w[:, 1]), np.sin(w[:, 0]) * np.cos(w[:, 1])])
        B_ = np.column_stack([-np.sin(w[:, 0]) * np.cos(w[:, 2]), np.sin(w[:, 2]) * np.ones(n), np.cos(w[:, 0]) * np.cos(w[:, 2])])
        s = (sz * (g > 0))[:, None]
        A.put(SH, np.stack([P + A_ * s, P - A_ * s * .6 + B_ * s * .7, P - B_ * s], 1).reshape(-1, 3) + (0 if g > 0 else np.array([0, -60, 0])))
        for o in GG:
            o.hide_render = g > 0
        bk = 1 - math.exp(-g * 9)
        for i, P_ in enumerate(MN):
            P_.z0 = C[i][1] - 1.42 - .10 * bk
            P_.walk(0, 0)
            P_.E.location.x, P_.E.location.y = C[i][0], 3.32 + .50 * bk
            P_.E.rotation_euler = (-.35 * bk, .02 * math.sin(lt * 2 + i), 0)
            for k in (-1, 1):
                P_.arm(k, (k * lerp(.27, .14, bk), -.30, lerp(1.52, 1.58, bk)))
            P_.look(-.5, .8 * (1 - bk), 1.3 if g <= 0 else .12, .4 + .5 * bk)
            P_.H.rotation_euler = (-.15 + .3 * bk, .04 * math.sin(lt * 3 + i), 0)
        sh = .06 * math.exp(-g * 5) * math.sin(g * 70) * (g > 0)
        k = ease(seg(u, 0, U))
        b_ = ease(seg(u, U, .9))
        cam((lerp(lerp(.35, .62, k), -.8, b_) + sh, lerp(lerp(1.4, 1.75, k), -2.9, b_), lerp(lerp(2.45, 2.55, k), 2.3, b_) + sh), (lerp(.65, .1, b_), 3.2, lerp(2.55, 2.3, b_)), 24, roll=lerp(-.05, .08, u))
        return {}
    return anim


def s_down(S, T):
    """Do not stand at the glass! Inside a room: Burghi rolls through with a megaphone and with one arm pulls a man away from the window behind the sofa; the curtain blows in, glass rains where he stood."""
    K.world((.05, .045, .025), 1)
    H_.gradient((0, 120, -40), (460, 400), [(0, (.10, .13, .06)), (.12, (.70, .34, .07)), (.2, (.9, .55, .16)), (.4, (.2, .3, .18)), (1, (.02, .13, .12))], 1.)
    m = R.mat("wlp", (.30, .20, .06), .9, bump=.3, bscale=16, col2=(.24, .22, .08), cscale=6)
    K.prim("cube", "fl", A.WOOD(), None, loc=(0, 2, -.05), scale=(5, 4, .05), size=2)
    for a, b_, c, d_ in ((-3, 0, 0, 4), (1.5, 5, 0, 4), (0, 1.5, 0, .75), (0, 1.5, 2.35, 4)):
        K.prim("cube", "wl", m, None, loc=((a + b_) / 2, 4.0, (c + d_) / 2), scale=((b_ - a) / 2, .10, (d_ - c) / 2), size=2)
    fe = K.empty("we", (.75, 3.90, 1.55))
    for sx, sz, px, pz in ((.80, .05, 0, -.80), (.80, .05, 0, .80), (.05, .85, -.75, 0), (.05, .85, .75, 0)):
        K.prim("cube", "wf", A.CREAM(), fe, loc=(px, -.03, pz), scale=(sx, .08, sz), size=2, bevel=.015)
    SF = R.mat("sof", (.08, .18, .08), .9, bump=.5, bscale=30)
    for p, s in (((-1.35, 2.9, .30), (.85, .40, .22)), ((-1.35, 3.24, .62), (.85, .12, .42)), ((-2.15, 2.9, .48), (.12, .42, .28)), ((-.55, 2.9, .48), (.12, .42, .28))):
        K.prim("cube", "sf", SF, None, loc=p, scale=s, size=2, bevel=.09)
    P = A.Man((.75, 3.3, 0), 2.6, coat=(.40, .26, .06), hat=None, beard=(.12, .05, .02), s=.98)
    b = A.burghi()
    MG = K.empty("mg", (0, 0, 0), bpy.data.objects["b_hand.1"])
    V.lathe("mg", [(.035, 0), (.05, .10), (.13, .30), (.14, .30), (.06, .10), (.045, 0)], A.RUST(), MG, n=50).rotation_euler = (PI / 2, 0, 0)
    n = 700
    q = np.random.default_rng(4).random((n, 9))
    GSH = K.mesh("shd", np.zeros((3 * n, 3)), [(3 * i, 3 * i + 1, 3 * i + 2) for i in range(n)], R.mat("shg2", (.82, .84, .60), .06, coat=1., emit=(1, .85, .5), es=.35), None, smooth=False)
    CU = [M.sheet("cu", 24, 30, lambda a, b_: (0, 0, 0), R.mat("cur", (.46, .20, .035), .9, bump=.4, bscale=40), None) for _ in (0, 1)]
    X, Z = np.meshgrid(np.linspace(0, 1, 24), np.linspace(0, 1, 30))
    A.key(1.2, (-.2, 2.7, 1.3))
    K.light("AREA", (.75, 4.6, 2.2), 160, (1, .72, .34), 1.2, (0, 2, .8))

    def anim(t, lt, u):
        pl = ease(seg(u, .22, .48))
        g = max(0, u - .52) * 2.6
        x = lerp(.75, -.35, pl)
        P.E.location = (x, lerp(3.3, 2.75, pl), 0)
        P.E.rotation_euler = (0, -.5 * math.sin(PI * pl), lerp(2.6, .2, pl))
        P.look(-.5, .2, 1.3, .8)
        P.walk(lt * 16, .8 * (0 < pl < 1))
        P.arm(-1, (-.42, -.20, 1.25 + .1 * math.sin(lt * 9)))
        P.arm(1, (.40, -.10, 1.3 + .1 * math.sin(lt * 8)))
        s = math.sin(lt * 8)
        bu(T, t, lt, b, lerp(.25, -1.05, pl), lerp(2.55, 2.2, pl), lerp(.7, .25, pl), z=.12 + .04 * abs(s), look=(.5, .0), wide=1.1, brow=1., nod=-.05, tilt=-.10 * pl + .05 * s, arms=(2.45 + .1 * s, lerp(1.9, 1.6, pl)), blink=9)
        for i, c in enumerate(CU):
            s_ = -1 if i == 0 else 1
            bl = (.25 * math.sin(lt * 2) + 1.5 * (1 - math.exp(-g * 5)) * (.8 + .2 * math.sin(lt * 9))) * (1 - Z) ** 1.3
            xx = .75 + s_ * (.92 - .30 * X)
            A.put(c, np.column_stack([(xx + s_ * .1 * bl).ravel(), (3.80 - .05 * np.sin(X * 19) - .6 * np.abs(bl) * (.7 + .3 * np.sin(X * 6 + lt * 6))).ravel(), (.45 + 2.05 * Z + .28 * np.abs(bl)).ravel()]))
        v = np.column_stack([(q[:, 1] - .5) * 1.6, -(1. + 2.2 * q[:, 7]), .4 + 1.2 * q[:, 2]])
        Q_ = np.column_stack([.75 + 1.4 * (q[:, 1] - .5), np.full(n, 3.9), 1.55 + 1.5 * (q[:, 2] - .5)]) + v * g
        Q_[:, 2] = np.maximum(.01, Q_[:, 2] - 2.4 * g * g)
        w = 6.283 * q[:, 4:7] + g * 8 * (q[:, 5:8] - .5) * (Q_[:, 2:3] > .02)
        A_ = np.column_stack([np.cos(w[:, 0]), np.sin(w[:, 0]) * np.sin(w[:, 1]), np.sin(w[:, 0]) * np.cos(w[:, 1])])
        B_ = np.column_stack([-np.sin(w[:, 0]) * np.cos(w[:, 2]), np.sin(w[:, 2]), np.cos(w[:, 0]) * np.cos(w[:, 2])])
        z_ = ((.012 + .045 * q[:, 3] ** 2) * (g > 0))[:, None]
        A.put(GSH, np.stack([Q_ + A_ * z_, Q_ - A_ * z_ * .6 + B_ * z_ * .7, Q_ - B_ * z_], 1).reshape(-1, 3) + (0 if g > 0 else np.array([0, -60, 0])))
        cam((lerp(1.1, -1.0, ease(u)), lerp(-1.1, -.9, u), lerp(1.2, 1.6, u)), (lerp(.2, -.30, ease(u)), 3, lerp(1.25, 1.15, u)), 21, roll=lerp(-.08, .08, u))
        return {}
    return anim


def s_race(S, T):
    """The sound arrives after the light. Over the roofs a race: the light as a golden arrow is through the finish ribbon at once; the sound, a fat brass drum on short legs, comes panting long after, and only then the bang."""
    town(1.05, "dawn", 9, 5)
    HL = K.prim("cube", "tk", R.mat("trk", (.46, .15, .035), .9, bump=.4, bscale=20), None, loc=(0, 3.0, 3.3), scale=(9, .75, .05), size=2)
    for y in (2.27, 3.0, 3.73):
        K.prim("cube", "tk", A.CREAM(), None, loc=(0, y, 3.355), scale=(9, .02, .005), size=2)
    for x in (-6, -2, 2, 6):
        K.prim("cylinder", "tk", A.WOOD(), None, loc=(x, 3.0, 1.6), radius=.09, depth=3.3, vertices=24)
    for y in (2.1, 3.9):
        K.prim("cylinder", "tk", A.WOOD(), None, loc=(2.3, y, 4.1), radius=.04, depth=1.6, vertices=24)
    RB = [K.tube("rb", [(0, 0, 0)] * 5, .025, A.REDB(), None) for _ in (0, 1)]
    AR = W.Dots(900, (1, .66, .20), 2.4, "ar")
    d = np.random.default_rng(3).random((900, 4))
    DR = K.empty("dr", (0, 0, 0))
    V.lathe("dr", [(0, -.32), (.42, -.32), (.46, -.28), (.46, .28), (.42, .32), (0, .32)], A.RUST(), DR, n=70).rotation_euler = (0, PI / 2, 0)
    for s in (-1, 1):
        K.prim("cylinder", "dr", A.PAPER(), DR, loc=(s * .325, 0, 0), rot=(0, PI / 2, 0), radius=.41, depth=.01, vertices=60)
        K.prim("torus", "dr", A.BRASS(), DR, loc=(s * .30, 0, 0), rot=(0, PI / 2, 0), major_radius=.455, minor_radius=.028, major_segments=60)
    EY = []
    for s in (-1, 1):
        e = K.empty("de", (s * .12, -.43, .12), DR)
        K.prim("uv_sphere", "dr", A.CREAM(), e, scale=(.10, .06, .11), segments=30, ring_count=18)
        K.prim("uv_sphere", "dr", A.BLACK(), e, loc=(.03, -.055, 0), scale=(.035, .015, .045), segments=20, ring_count=12)
    MO = K.prim("uv_sphere", "dr", A.BLACK(), DR, loc=(0, -.45, -.12), scale=(.07, .02, .05), segments=20, ring_count=12)
    LG = [K.tube("lg", [(0, 0, 0)] * 3, .05, A.LEATH(), None) for _ in (0, 1)]
    FT = [K.prim("uv_sphere", "ft", A.BLACK(), None, scale=(.13, .08, .06), segments=24, ring_count=14) for _ in (0, 1)]
    RG = [K.prim("torus", "rg", K.pbr("swm", (1, .8, .5), .4, emit=(1, .70, .34), es=1.2), None, rot=(0, PI / 2, 0), major_radius=1, minor_radius=.016, major_segments=90) for _ in range(4)]

    def anim(t, lt, u):
        a = lerp(-7, 9, seg(u, .06, .16))
        e = d[:, 0]
        AR.set(np.column_stack([a - 3.5 * e, 3.36 + .30 * (d[:, 1] - .5) * (1 - e), 3.8 + .30 * (d[:, 2] - .5) * (1 - e)]), (.012 + .035 * d[:, 3]) * (1 - .6 * e) * (.06 < u < .30) + 1e-5)
        cut = seg(u, .12, .22)
        for i, c in enumerate(RB):
            y0, y1 = (2.1, 3.0) if i == 0 else (3.9, 3.0)
            A.pts(c, [Vector((2.3 + .9 * cut * (j / 4) ** 1.5 + .05 * math.sin(lt * 9 + j) * cut, lerp(y0, y1, j / 4 * (1 - .4 * cut)), 4.25 - .5 * cut * (j / 4) ** 2)) for j in range(5)])
        x = lerp(-3.6, 2.4, seg(u, .06, .82))
        ph = lt * 13
        hp = .07 * abs(math.sin(ph))
        go = u < .82
        DR.location = (x, 2.62, 4.05 + hp * go)
        DR.rotation_euler = (0, .10 * math.sin(ph), .35)
        MO.scale.z = .04 + .05 * abs(math.sin(lt * 9))
        for i, (c, f) in enumerate(zip(LG, FT)):
            p = ph + i * PI
            fx, fz = x + .26 * math.sin(p) * go + (.12 if i else -.12) * (not go), 3.41 + .16 * max(0, math.cos(p)) * go
            A.pts(c, [Vector((x + (.1 if i else -.1), 2.62, 3.72 + hp)), Vector((x + .1 + .12 * math.sin(p), 2.58, 3.60)), Vector((fx, 2.60, fz + .03))])
            f.location = (fx + .05, 2.58, fz)
        for i, o in enumerate(RG):
            r = seg(u, .82 + .03 * i, 1.0 + .03 * i) * 3
            o.location, o.scale = (2.7 + r * .5, 2.62, 4.05), (.45 + r, .45 + r, 1)
            o.hide_render = r <= 0
        cam((lerp(-2.6, 2.4, ease(u)), lerp(-3.6, -2.8, u), lerp(4.3, 5.0, u)), (lerp(-1.5, 1.5, ease(u)), 3, lerp(3.95, 4.0, u)), 23, roll=lerp(.09, -.08, u))
        return {}
    return anim


def s_plaster(S, T):
    """More than a thousand people were hurt. The same front without glass; the windows wear big plasters, on the sills people with arms in slings and bandaged heads; a nurse waves; the cat has a tiny plaster on its ear. Warm, no blood."""
    A.air("dawn", 1.)
    E, C = front(col=2)
    MN = crowd(C, 3.0, 6)
    K.prim("cube", "sn", SNOW(), None, loc=(0, 0, -.06), scale=(30, 12, .05), size=2)
    pm = R.mat("plm", (.62, .36, .15), .8, bump=.3, bscale=50)
    bn = R.mat("bnd", (.72, .64, .42), .9, bump=.8, bscale=40)
    for i, (x, z) in enumerate(C):
        r = (.6, -.5, .7, -.7)[i % 4]
        if i % 3 != 1:
            K.prim("cube", "ps", pm, E, loc=(x + .20 * (-1) ** i, -.10, z + .34), rot=(0, r, 0), scale=(.34, .010, .085), size=2, bevel=.008)
            K.prim("cube", "ps", A.CREAM(), E, loc=(x + .20 * (-1) ** i, -.113, z + .34), rot=(0, r, 0), scale=(.10, .006, .070), size=2)
        P = MN[i]
        if i % 2 == 0:
            for k in range(3):
                K.prim("torus", "bd", bn, P.H, loc=(0, .0, .235 + .03 * k), rot=(.12, .10 * (k - 1), 0), scale=(1, .97, 1), major_radius=.150 - .012 * k, minor_radius=.020, major_segments=50)
        else:
            K.tube("bd", [(-.12, -.12, 1.34), (.02, -.30, 1.05), (.20, -.26, 1.06), (.14, -.08, 1.34)], .032, bn, P.E)
    K.light("SUN", (-8, -9, 9), 2.2, (1, .78, .42), .02, (0, 3, 2))

    def anim(t, lt, u):
        for i, P in enumerate(MN):
            P.z0 = C[i][1] - 1.36
            P.walk(0, 0)
            P.E.location.x, P.E.location.y = C[i][0], 3.34
            P.E.rotation_euler = (0, .05 * math.sin(lt * 1.6 + i), .12 * math.sin(lt + i * 2))
            s = math.sin(lt * 7 + i)
            w = i % 4 == 2
            P.arm(1, (.30 + .10 * s * w, -.30, 1.62 if w else 1.15))
            P.arm(-1, (-.05, -.29, 1.08) if i % 2 else (-.26, -.30, 1.12))
            P.look(.6 * math.sin(lt * 1.2 + i), 0, .1 if (lt * .7 + i * .37) % 2.2 < .12 else .95, .15 + .1 * w * abs(s))
            P.H.rotation_euler = (.04 * math.sin(lt * 2 + i), .08 * math.sin(lt * 1.3 + i), 0)
        cam((lerp(1.5, -1.2, ease(u)), lerp(-3.0, -2.4, u), lerp(2.7, 1.9, u)), (lerp(.1, -.1, u), 3, lerp(2.4, 2.15, u)), 22, roll=lerp(-.07, .08, u))
        return {}
    return anim


def s_big(S, T):
    """I write this in big letters: light (nur) in the sky? Keep away from the window! He hangs on a rope from the roof with a paint brush before a big paper on the house front; the words grow behind the brush."""
    town(1.1, "dawn", 3, 3)
    K.prim("cube", "wl", R.mat("fbm1", WALL[1], .9, bump=.6, bscale=8), None, loc=(0, 3.2, 3), scale=(3.4, .15, 3.4), size=2)
    K.prim("cube", "wl", SNOW(), None, loc=(0, 3.2, 6.45), scale=(3.5, .3, .1), size=2, bevel=.06)
    K.prim("cube", "pp", A.PAPER(), None, loc=(0, 3.02, 2.2), scale=(1.95, .012, .90), size=2)
    D.picture("lt", "s18_lite.png", 3.1, .682, None, .05, (0, 3.0, 2.62))
    D.picture("aw", "s18_away.png", 3.7, .718, None, .05, (0, 3.0, 1.80))
    CV = [K.prim("cube", "cv", A.PAPER(), None, loc=(0, 2.985, z), scale=(1.93, .003, .38), size=2) for z in (2.62, 1.80)]
    for x in (-1.98, 1.98):
        K.prim("cylinder", "pr", A.WOOD(), None, loc=(x, 2.98, 2.2), radius=.045, depth=2.0, vertices=24)
    b = A.burghi()
    RP = K.tube("rp", [(0, 0, 0)] * 3, .020, A.CREAM(), None)
    BR = K.empty("br", (0, 0, 0), bpy.data.objects["b_hand.-1"])
    K.tube("br", [(0, .02, -.10), (0, -.02, .22)], .020, A.WOOD(), BR)
    K.prim("cube", "br", A.BRASS(), BR, loc=(0, -.02, .25), scale=(.06, .025, .04), size=2, bevel=.008)
    K.prim("cube", "br", A.REDB(), BR, loc=(0, -.02, .33), scale=(.055, .020, .06), size=2, bevel=.015)
    BK = K.empty("bk", (0, 0, 0), bpy.data.objects["b_hand.1"])
    V.lathe("bk", [(0, -.32), (.09, -.32), (.12, -.10), (.105, -.10), (.08, -.30), (0, -.30)], A.STEEL(), BK, n=40)
    A.key(1.3, (0, 2.6, 2.2))

    def anim(t, lt, u):
        a, c = seg(u, .02, .44), seg(u, .47, .90)
        for k, o in zip((a, c), CV):
            x1 = 1.93 - 3.86 * k
            o.scale.x = max(1e-3, (x1 + 1.93) / 2)
            o.location.x = (x1 - 1.93) / 2
        k, z_ = (a, 2.62) if u < .455 else (c, 1.80)
        x = 1.75 - 3.5 * k
        s = math.sin(lt * 13)
        zz = z_ - 1.05 + (.0 if u < .455 else -.02)
        X = x - .52
        bu(T, t, lt, b, max(-2.3, X), 2.35, .35, z=zz + .04 * s, look=(.6, .3), wide=1., brow=.7, tilt=.08 * math.sin(lt * 5), arms=(1.3, 2.35 + .25 * s), blink=lt - 2.6)
        A.pts(RP, [Vector((max(-2.3, X), 2.38, zz + 1.72)), Vector((max(-2.3, X) * .6, 2.45, 4.6)), Vector((0, 2.7, 6.5))])
        cam((lerp(1.6, -1.1, ease(u)), lerp(-3.2, -3.9, u), lerp(2.1, 2.7, u)), (lerp(.35, -.12, ease(u)), 3, lerp(2.35, 2.25, u)), 24, roll=lerp(.07, -.06, u))
        return {}
    return anim


def s_frame(S, T):
    """This is the most important paper you wrote in your life. Ziad hangs a small copy in a golden frame on the warm wall, sets it straight; Burghi touches his heart, a drop of oil runs from his eye; he moves the frame one hair crooked again; it swings."""
    K.world((.05, .04, .02), 1)
    K.prim("cube", "wl", R.mat("wlp2", (.10, .20, .10), .9, bump=.3, bscale=16, col2=(.13, .23, .10), cscale=6), None, loc=(0, 2.8, 2), scale=(6, .1, 3), size=2)
    K.prim("cube", "wl", A.WOOD(), None, loc=(0, 2.68, .45), scale=(6, .04, .45), size=2)
    K.prim("cube", "fl", A.WOOD(), None, loc=(0, 1, -.05), scale=(6, 3, .05), size=2)
    FR = K.empty("fr", (.02, 2.62, 1.98))
    PC = K.empty("pc", (0, 0, -.30), FR)
    K.prim("cube", "pc", A.PAPER(), PC, scale=(.46, .010, .23), size=2)
    D.picture("lt", "s18_lite.png", .74, .163, PC, .08, (0, -.014, .10))
    D.picture("aw", "s18_away.png", .86, .167, PC, .08, (0, -.014, -.09))
    A.frame([(-.49, -.02, -.26), (.49, -.02, -.26), (.49, -.02, .26), (-.49, -.02, .26)], .030, A.BRASS(), PC)
    K.tube("pc", [(-.40, .0, .26), (0, .0, .32), (.40, .0, .26)], .006, A.BRASS(), PC)
    z = A.ziad((-.72, 2.05, 0), 2.75)
    b = A.burghi()
    DP = K.prim("uv_sphere", "dp", R.mat("oil", (.10, .05, .01), .05, coat=1.), None, scale=(.022, .022, .032), segments=24, ring_count=16)
    A.key(1.3, (0, 2.0, 1.5))
    K.light("AREA", (0, .8, 3.6), 90, (1, .74, .36), .8, (0, 2.6, 1.6))

    def anim(t, lt, u):
        s = math.sin(lt * 2.4)
        st = ease(seg(u, .06, .34))
        g = max(0, u - .74) * 5
        FR.rotation_euler.y = lerp(.16, 0, st) + (.20 * math.exp(-g * .8) * math.sin(g * 5 + .4) if g > 0 else 0)
        bpy.context.view_layer.update()
        c = PC.matrix_world @ Vector((-.49, -.06, -.05))
        tn = ease(seg(u, .40, .62))
        z.rotation_euler.z = lerp(2.75, .45, tn)
        bpy.context.view_layer.update()
        zi(T, t, z, None, A.grip(z, c, -1.5, .7) if tn < .02 else None, 1 - tn, brows=.4, yaw=lerp(.0, .35, tn), pitch=lerp(-.15, .10, tn), blink=lt - 2.0)
        k = ease(seg(u, .64, .74)) * (1 - ease(seg(u, .80, .92)))
        bu(T, t, lt, b, .92, 1.85, lerp(.55, -.15, ease(seg(u, .30, .5))), z=.10, look=(-.5, .5 * (1 - ease(seg(u, .3, .5)))), wide=1.0, brow=-.9, nod=.05, tilt=-.12 + .04 * s, arms=(1.75 + .8 * k, 1.9 + .1 * s), blink=lt - 1.2)
        bpy.context.view_layer.update()
        e = bpy.data.objects["b_head"].matrix_world @ Vector((-.13, -.30, .16 - .30 * seg(u, .45, .75)))
        DP.location = e if .42 < u < .8 else (0, -50, 0)
        cam((lerp(-.75, .60, ease(u)), lerp(-1.0, -.75, u), lerp(1.45, 1.65, u)), (lerp(-.02, .12, u), 2.3, lerp(1.58, 1.54, u)), 24, roll=lerp(-.06, .06, u))
        return {}
    return anim
