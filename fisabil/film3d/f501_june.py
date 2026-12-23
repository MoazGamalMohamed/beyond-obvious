"""FILM 5, scene 1: snow in June.

Lines: 0 B the sunflower wears a hat | 1 Z it is June and it snows | 2 B perhaps the calendar is wrong | 3 Z no, it really happened, in New York on the sixth of June | 4 B in which year | 5 Z in 1816 | 6 B and the car got here without a map? |
7 Z I let you drive | 8 B and what do they call it | 9 Z the year that lost its summer | 10 B who loses a whole summer? | 11 Z that is what we came to find out
"""
import math
import random

try:
    import bpy
    import cast as C
    import kit as K
    import space3 as S3
    import villa as V
    from f402_crowd import place
    from f406_line import houses
    from f415_snow import flakes, snowcap, snowfall
    from mathutils import Vector
    from m001_knock import HANG, cam, hands, live
    seg, ease, lerp = K.seg, K.ease, K.lerp
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
FULL = ()
SOURCES = [(3, 3, "AAAS")]


def shots(T):
    w = T.w
    return [dict(t0=0, f=live(s_flower)), dict(t0=w(1) - .3, f=live(s_june)), dict(t0=w(2) - .3, f=live(s_calendar)), dict(t0=w(3) - .3, f=live(s_globe)), dict(t0=w(4) - .3, f=live(s_which)), dict(t0=w(5) - .3, f=live(s_1816)),
            dict(t0=w(6) - .3, f=live(s_tracks)), dict(t0=w(7) - .3, f=live(s_drive)), dict(t0=w(8) - .3, f=live(s_lost)), dict(t0=w(10) - .3, f=live(s_box)), dict(t0=w(11) - .3, f=live(s_go))]


def s_flower(S, T):
    """Two metres of summer, in a woolly hat."""
    V.grey()
    V.snowfield(1)
    V.pines(22, 1, 6.)
    V.farm((-4.2, 8.5, .3), 1.3, .3)
    E, H, ha, e = V.sunflower((.45, 0, 0), .92, rot=-.15)
    b = V.burghi()
    F = flakes(330, 5)
    V.snowlight(1., (0, 0, 1.2))

    def anim(t, lt, u):
        import sea5 as Z5
        sn = math.exp(-6 * max(0, lt - 1.55)) * (lt > 1.55)                          # it sneezes
        H.rotation_euler = (.10 * math.sin(lt * 1.3) + .5 * sn * math.sin(lt * 40), .08 * math.sin(lt * 1.7), 0)
        Z5.look(e, lerp(0, -.8, seg(lt, .8, 1.)), -.1, .055, 0. if 1.45 < lt < 1.75 else lt - .5)
        ha.rotation_euler = (0, .10 * math.sin(lt * 3), 0)
        place(b, lerp(-1.6, -.55, ease(seg(lt, .4, 1.0))), -.25, 0, .45)
        C.act(t, T.amp(t, "B"), look=(.6, .5), wide=.6, brow=-.5, tilt=.10 * math.sin(lt * 5), arms=(.6, 2.1), blink=lt - 1.2)
        snowfall(F, t, .6, .16)
        cam((lerp(.5, -.2, ease(u)), lerp(-1.35, -3.1, ease(u)), lerp(1.55, 1.25, u)), (lerp(.45, .02, ease(u)), 0, lerp(1.45, 1.15, u)), 30, roll=lerp(.07, -.04, u))
        return {}
    return anim


def s_june(S, T):
    """The van up to its windows. Ziad comes out of the roof."""
    V.grey()
    V.snowfield(2)
    V.pines(30, 2, 5.)
    W = S3.van()
    W["root"].location, W["root"].rotation_euler = (.55, .9, -.85), (.05, .10, -.35)
    snowcap(None, (0, -.4, 1.93), (.80, 1.3, .14), 2, W["body"])
    for x, y, s in ((-.6, -.55, .5), (1.7, -.5, .6), (.6, -.75, .42)):
        snowcap(None, (x, y, -.05), (s, s * .7, s * .5), int(x * 9))
    z, sc, A = V.ziad((-.95, -.35, -.25), .15)
    sh = K.empty("shv")
    K.prim("cylinder", "s0", K.pbr("shw", (.45, .24, .10), .6), sh, loc=(0, 0, .45), radius=.018, depth=.95, vertices=20)
    K.prim("cube", "s1", K.pbr("shm", (.85, .10, .06), .35, coat=.6), sh, loc=(0, 0, -.12), scale=(.13, .012, .16), bevel=.012, size=2)
    F = flakes(330, 6)
    V.snowlight(1., (0, 0, 1.))

    def anim(t, lt, u):
        k = math.sin(lt * 3.4)
        hands(z, ((.30, -.34, 1.16, .2, .5), (-.12, -.42, 1.30 + .05 * k, .1, .5)))
        sh.location, sh.rotation_euler = (-.70, -.80, .42 + .05 * k), (.42 + .10 * k, -.35, 0)
        K.face(z, brows=.5, lids=0, jaw=T.amp(t, "Z"), yaw=.12, pitch=.02, blink=lt - .7)
        sc.rotation_euler = (-.5 + .2 * math.sin(lt * 6), .5 + .15 * math.sin(lt * 7), 0)
        S3.van_move(W, t, spin=0, thrust=0)
        snowfall(F, t, .9, .20)
        cam((lerp(1.6, -.2, ease(u)), lerp(-3.6, -3.9, u), lerp(1.0, 1.5, u)), (0, 0, 1.02), 28, roll=lerp(-.08, .05, u))
        return {}
    return anim


def s_calendar(S, T):
    """The calendar is eaten by the wind, one page at a time."""
    V.grey()
    V.snowfield(3)
    V.farm((3.8, 6.5, .2), 1.4, -.35)
    V.pines(16, 3, 7.)
    b = V.burghi()
    pp = K.pbr("cpp", (.95, .92, .84), .8, sss=.2)
    rd = K.pbr("crd", (.85, .06, .08), .5, coat=.4)
    C0 = K.empty("cal")
    K.prim("cube", "c0", K.pbr("cbk", (.35, .17, .07), .6), C0, loc=(0, .02, 0), scale=(.22, .015, .29), bevel=.01, size=2)
    K.prim("cube", "c1", rd, C0, loc=(0, -.01, .22), scale=(.20, .012, .055), bevel=.01, size=2)
    sm = K.pbr("cls", (1, .62, .05), .4, coat=.4)
    P = []
    for i in range(12):
        E = K.empty("pg", (0, -.012 - .001 * i, .165), C0)
        K.prim("cube", "c2", pp, E, loc=(0, 0, -.20), scale=(.19, .001, .20), size=2)
        K.prim("cylinder", "c3", sm, E, loc=(0, -.004, -.20), rot=(PI / 2, 0, 0), radius=.07, depth=.006, vertices=40)
        for k in range(10):
            a = 2 * PI * k / 10
            K.prim("cone", "c4", sm, E, loc=(.108 * math.sin(a), -.004, -.20 + .108 * math.cos(a)), rot=(0, a, 0), radius1=.016, radius2=.002, depth=.045, vertices=8)
        P.append(E)
    F = flakes(300, 7)
    V.snowlight(1., (0, 0, 1.2))

    def anim(t, lt, u):
        place(b, -.35, 0, 0, .35)
        C.act(t, T.amp(t, "B"), look=(.7, -.2), wide=.2, brow=-.3, tilt=.08 * math.sin(lt * 3), arms=(.4, 1.55), blink=lt - .7)
        C0.location, C0.rotation_euler = (.62, -.28, 1.12), (.05, .08 * math.sin(lt * 3), -.15)
        for i, E in enumerate(P):
            a = lt - .25 - .16 * (11 - i)
            if a <= 0:
                E.location, E.rotation_euler = (0, -.012 - .001 * i, .165), (-.10 * abs(math.sin(lt * 9 + i)) * (i > 8), 0, 0)
            else:
                E.location = (1.9 * a + .3 * a * math.sin(a * 5 + i), -.3 * a, .165 + 1.0 * a - .25 * a * a)
                E.rotation_euler = (-7 * a, 3 * a, 2 * a * (1 if i % 2 else -1))
        snowfall(F, t, 1.8, .22)
        cam((lerp(-.8, .5, ease(u)), lerp(-2.7, -2.9, u), lerp(1.0, 1.4, u)), (.12, 0, 1.22), 29, roll=lerp(-.06, .06, u))
        return {}
    return anim


def s_globe(S, T):
    """A snow globe in a warm hand of light. Inside: a harbour, a ship, a whole city in June. Then we are inside."""
    V.grey(.35)
    V.snowfield(4)
    B = K.empty("glb", (0, 0, .30))
    wd = K.pbr("gwd", (.20, .07, .03), .3, coat=.7, bump=.3, bscale=6)
    V.lathe("g0", [(0, -.30), (.95, -.30), (.98, -.22), (.86, -.12), (.80, -.02), (.90, .06), (.84, .10), (0, .10)], wd, B)
    gl = K.prim("uv_sphere", "g1", K.pbr("ggl", (.75, .88, 1), .02, coat=1., alpha=.17), B, loc=(0, 0, .78), segments=90, ring_count=60, radius=1.02)
    K.keep(gl, lambda c: c.z > -.70)
    K.prim("cylinder", "g2", K.pbr("gwt", (.03, .16, .26), .08, coat=1., bump=.5, bscale=8), B, loc=(0, 0, .13), radius=.84, depth=.05, vertices=80)
    sn = K.pbr("scp", (.94, .97, 1), .75, sss=.35, bump=.3, bscale=14)
    o = K.prim("ico_sphere", "g3", sn, B, loc=(-.10, .30, .12), scale=(.66, .40, .13), subdivisions=5)
    for x, y, s, a in ((-.34, .30, .40, .15), (.20, .36, .44, -.10), (-.06, .56, .46, 0)):
        E = houses((x, y, .20), s)
        E.parent, E.rotation_euler.z = B, a
        for i, h_ in enumerate((.62, .76, .56, .70, .60)):
            for q in (-1, 1):
                K.prim("cube", "rs", sn, E, loc=(-.60 + .30 * i + q * .080, 0, h_ + .115), rot=(0, q * .911, 0), scale=(.125, .19, .022), bevel=.018, size=2)
    SH = K.empty("shp", (.30, -.30, .17), B)
    SH.scale = (.55,) * 3
    hu = K.pbr("shh", (.22, .09, .04), .5, coat=.3)
    K.prim("uv_sphere", "h0", hu, SH, scale=(.42, .12, .13), segments=40, ring_count=24)
    sa = K.pbr("shs", (.95, .92, .82), .8, sss=.25)
    for x, h_ in ((-.18, .62), (.06, .78), (.26, .56)):
        K.prim("cylinder", "h1", hu, SH, loc=(x, 0, h_ / 2 + .05), radius=.010, depth=h_, vertices=12)
        for j in range(3):
            v = [(x + .02 + .045 * math.sin(PI * b / 4), q * (.15 - .025 * j), .18 + h_ * .26 * j + h_ * .22 * b / 4) for b in range(5) for q in (-1, 1)]
            K.mesh("h2", v, [(2 * b, 2 * b + 1, 2 * b + 3, 2 * b + 2) for b in range(4)], sa, SH)
    r = random.Random(2)
    FK = []
    for i in range(210):
        while True:
            p = Vector((r.uniform(-1, 1), r.uniform(-1, 1), r.uniform(-.6, 1)))
            if p.length < .95:
                break
        FK.append((K.prim("ico_sphere", "gf", sn, B, subdivisions=2, radius=r.uniform(.008, .016)), p, r.uniform(0, 6.3)))
    F = flakes(160, 9)
    V.snowlight(.8, (0, 0, 1.))
    K.light("POINT", (.1, -.1, 1.75), 26, (1, .74, .42), .2)

    def anim(t, lt, u):
        B.rotation_euler = (0, .05 * math.sin(lt * 2.4), lerp(-.35, .30, u))
        SH.rotation_euler = (.06 * math.sin(lt * 2.6), .05 * math.sin(lt * 2.1), .75)
        for o, p, a in FK:
            z = (p.z + .62 - .28 * lt) % 1.6 - .62
            R = math.sqrt(max(.02, .92 - z * z))
            m = min(1, R / max(.01, math.hypot(p.x, p.y)))
            o.location = (p.x * m + .04 * math.sin(lt * 2 + a), p.y * m + .04 * math.cos(lt * 1.7 + a), .78 + z)
        snowfall(F, t, .5, .14)
        k = ease(u)
        cam((lerp(.9, .10, k), lerp(-4.0, -1.55, k), lerp(1.6, 1.10, k)), (0, 0, lerp(1.0, .92, k)), 27, roll=lerp(-.06, .03, u))
        return {}
    return anim


def s_which(S, T):
    """Half a robot, half a snowman."""
    V.grey()
    V.snowfield(5)
    V.pines(34, 5, 4.5, 11.)
    b = V.burghi()
    snowcap(None, (0, .02, .56), (.17, .16, .08), 3, bpy.data.objects["b_head"])
    h0 = snowcap(None, (0, 0, .0), (.75, .75, .62), 9)
    ca = K.prim("cone", "car", K.pbr("crt", (1, .24, .01), .5, bump=.4, bscale=20), bpy.data.objects["b_head"], loc=(0, -.42, .12), rot=(PI / 2, 0, 0), radius1=.045, radius2=.006, depth=.30, vertices=28)
    F = flakes(330, 11)
    V.snowlight(1., (0, 0, 1.2))

    def anim(t, lt, u):
        s = .012 * math.sin(lt * 46)
        place(b, s, 0, 0, .10)
        C.act(t, T.amp(t, "B"), look=(.3 * math.sin(lt * 3), .1), wide=.3, brow=-.3, tilt=.06 * math.sin(lt * 4), arms=(1.5, 1.5), blink=lt - .5)
        snowfall(F, t, .7, .20)
        cam((lerp(.8, -.2, ease(u)), lerp(-2.2, -2.0, u), lerp(1.0, 1.3, u)), (0, 0, 1.22), 29, roll=lerp(.06, -.05, u))
        return {}
    return anim


def s_1816(S, T):
    """The year, cut in ice, taller than a house."""
    V.grey(.2)
    V.snowfield(6, flat=6)
    ic = K.pbr("ic5", (.05, .34, .72), .06, coat=1., sss=.35, bump=.25, bscale=3, col2=(.30, .68, .95), cscale=1.2)
    D = V.digits("1816", ic, 4.1, .40, .08, None, (.3, 2.6, -.15))
    for i, x in enumerate((-2.1, -.75, .75, 2.15)):
        snowcap(None, (x, 2.35, .02), (.75, .55, .25), i)
    z, sc, A = V.ziad((-1.15, -.6, 0), .30)
    F = flakes(420, 12, ((-5, 5), (-3, 6), 5.))
    V.snowlight(1., (0, 0, 1.4))
    K.light("AREA", (0, 5.2, 1.2), 200, (.25, .62, 1), 2.4, (0, 2.6, 1.4))
    K.light("AREA", (-3.8, 1.0, 2.6), 200, (1, .56, .30), 1.2, (0, 2.6, 1.4))

    def anim(t, lt, u):
        n = T.w(5, 1) - T.w(5) + .3
        k = ease(seg(lt, .05, .75))
        D.location.z = lerp(-3.4, -.12, k) + .02 * math.sin(lt * 50) * (0 < k < 1)
        hands(z, HANG, ((.55, -.16, 1.44, .5, .1), (-.24, -.34, 1.10, .1, .5)), ease(seg(lt, .3, .7)))
        K.face(z, brows=.3, lids=0, jaw=T.amp(t, "Z"), yaw=.05, pitch=-.02, blink=lt - .9)
        sc.rotation_euler = (-.4 + .2 * math.sin(lt * 6), .4 + .15 * math.sin(lt * 7), 0)
        snowfall(F, t, .9, .16)
        cam((lerp(-1.9, .9, ease(u)), lerp(-4.2, -5.6, u), lerp(.7, 1.5, u)), (-.05, 1, lerp(1.35, 1.45, u)), 26, roll=lerp(-.08, .04, u))
        return {}
    return anim


def s_tracks(S, T):
    """From the clouds: the road that a robot drives when nobody looks."""
    V.grey()
    m = K.pbr("snf", (.86, .91, .98), .75, sss=.3, bump=.35, bscale=10, col2=(.78, .85, .96), cscale=1.2)

    def way(q):
        a = q * 2 * PI
        return Vector((-5.4 + 10.6 * q + 1.5 * math.sin(a * 2.2), 1.6 * math.sin(a * 3.1) + 1.0 * math.sin(a * 1.3 + 1), 0))
    P = [way(i / 420) for i in range(421)]

    def h(x, y):
        d = min((x - p.x) ** 2 + (y - p.y) ** 2 for p in P) ** .5
        return .10 * K.fbm(x * .5, y * .5, 2, 4) - .15 * (math.exp(-((d - .24) / .085) ** 2)) + .05 * math.exp(-((d - .42) / .10) ** 2)
    K.terrain("trk", m, (16, 11), 210, h)
    W = S3.van()
    W["root"].scale = (.40,) * 3
    pn = K.pbr("pin", (.03, .16, .08), .7, bump=.8, bscale=12)
    r = random.Random(4)
    for i in range(46):
        x, y = r.uniform(-7, 7), r.uniform(-4.6, 4.6)
        if min((x - p.x) ** 2 + (y - p.y) ** 2 for p in P) < .55:
            continue
        s = r.uniform(.5, .95)
        for j in range(3):
            K.prim("cone", "pn", pn, None, loc=(x, y, s * (.28 + .30 * j)), radius1=s * (.34 - .08 * j), radius2=.02, depth=s * .45, vertices=24)
            K.prim("cone", "ps", m, None, loc=(x, y, s * (.36 + .30 * j)), radius1=s * (.26 - .07 * j), radius2=.015, depth=s * .34, vertices=24)
    K.light("SUN", (0, 0, 0), 2.6, (1, .92, .82), .05, (.7, .35, -.55))
    K.light("AREA", (-4, -4, 7), 500, (.70, .82, 1), 4, (0, 0, 0))
    F = flakes(200, 5, ((-6, 6), (-5, 5), 7.), (.015, .035))

    def anim(t, lt, u):
        q = lerp(.55, .97, u)
        a, b_ = way(q), way(q + .006)
        d = b_ - a
        W["root"].location = (a.x, a.y, -.02)
        W["root"].rotation_euler.z = math.atan2(d.x, -d.y)
        S3.van_move(W, t, spin=lt * 9, thrust=.2)
        snowfall(F, t, .5, .16)
        cam((lerp(-1.6, 1.4, u), lerp(-5.2, -4.4, u), lerp(10.5, 8.6, u)), (lerp(-.6, .9, u), .1, 0), 30, roll=lerp(-.10, .08, u))
        return {}
    return anim


def s_drive(S, T):
    """The face of a man who knows whose fault it is."""
    V.grey()
    V.snowfield(7)
    V.farm((-3.4, 7.0, .2), 1.2, .2)
    V.farm((1.2, 9.0, .4), 1.3, -.1)
    V.pines(14, 7, 8.)
    z, sc, A = V.ziad((.30, 0, 0), .10)
    b = V.burghi()
    mp = K.empty("map")
    n = 10
    v = [(-.32 + .64 * i / n, .035 * (1 if i % 2 else -1), q * .22) for i in range(n + 1) for q in (-1, 1)]
    K.mesh("m0", v, [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(n)], K.pbr("mpp", (.88, .78, .52), .85, sss=.2, col2=(.35, .55, .30), cscale=5), mp, smooth=False)
    F = flakes(300, 13)
    V.snowlight(1., (0, 0, 1.3))

    def anim(t, lt, u):
        hands(z, HANG)
        K.face(z, brows=-.15, lids=-.42, jaw=T.amp(t, "Z"), yaw=lerp(-.30, 0, ease(seg(lt, .5, .8))), pitch=.04, blink=lt - 1.1)
        sc.rotation_euler = (-.3 + .15 * math.sin(lt * 5), .3, 0)
        place(b, -.62, .10, 0, .15)
        C.act(t, 0, look=(lerp(-.2, .9, seg(lt, .6, .8)), .3), wide=.35, brow=-.7, tilt=0, arms=(1.35, 1.35), blink=lt - .4)
        mp.location, mp.rotation_euler = (-.62, -.42, .92), (-.25, PI + .03 * math.sin(lt * 20), 0)
        snowfall(F, t, .6, .17)
        cam((lerp(-.7, .35, ease(u)), lerp(-2.6, -2.1, u), lerp(1.2, 1.45, u)), (lerp(-.12, .05, u), 0, 1.34), 28, roll=lerp(.05, -.04, u))
        return {}
    return anim


def s_lost(S, T):
    """A swing for two, a kite, a lemonade stall. All of them wait. Nobody comes."""
    V.grey(.1)
    V.snowfield(8, flat=7)
    V.pines(20, 8, 8.)
    V.farm((-4.8, 7.5, .1), 1.4, .35)
    wd = K.pbr("swd", (.60, .33, .14), .6, bump=.4, bscale=8)
    rp = K.pbr("srp", (.80, .66, .40), .9)
    sn = K.pbr("scp", (.94, .97, 1), .75, sss=.35, bump=.3, bscale=14)
    for x in (-1.75, .15):
        for q in (-1, 1):
            K.tube("s0", [(x, q * .55, -.1), (x, 0, 2.3)], .045, wd)
    K.prim("cylinder", "s1", wd, None, loc=(-.8, 0, 2.3), rot=(0, PI / 2, 0), radius=.05, depth=2.2, vertices=24)
    snowcap(None, (-.8, 0, 2.36), (1.05, .06, .06), 1)
    SW = []
    for x in (-1.25, -.35):
        P = K.empty("sw", (x, 0, 2.3))
        for q in (-1, 1):
            K.prim("cylinder", "s2", rp, P, loc=(q * .20, 0, -.85), radius=.010, depth=1.7, vertices=12)
        K.prim("cube", "s3", K.pbr("ss%d" % int(-x * 4), ((.90, .10, .10), (.98, .62, .05))[x > -1], .5, coat=.3), P, loc=(0, 0, -1.72), scale=(.25, .13, .022), bevel=.012, size=2)
        snowcap(None, (0, 0, -1.69), (.21, .11, .075), 3, P)
        SW.append(P)
    ST = K.empty("stl", (1.75, .1, 0))
    for x in (-.55, .55):
        K.prim("cylinder", "l0", wd, ST, loc=(x, 0, .9), radius=.03, depth=1.9, vertices=16)
    K.prim("cube", "l1", wd, ST, loc=(0, -.05, .72), scale=(.62, .28, .03), bevel=.01, size=2)
    K.prim("cube", "l2", K.pbr("lfr", (.98, .80, .10), .6, coat=.2), ST, loc=(0, -.28, .36), scale=(.60, .02, .34), bevel=.01, size=2)
    for i in range(8):
        K.prim("cube", "l3", K.pbr("la%d" % (i % 2), ((.98, .80, .10), (.97, .95, .90))[i % 2], .7), ST, loc=(-.60 + .171 * i, -.12, 1.86), rot=(.45, 0, 0), scale=(.0855, .38, .012), size=2)
    snowcap(None, (0, -.05, 1.90), (.62, .33, .12), 4, ST)
    K.prim("cylinder", "l4", K.pbr("ljr", (.96, .85, .30), .03, coat=1., alpha=.75), ST, loc=(.20, -.10, .88), radius=.10, depth=.26, vertices=40)
    for k in range(3):
        K.prim("uv_sphere", "l5", K.pbr("lem", (1, .80, .03), .4, coat=.4, bump=.4, bscale=40), ST, loc=(-.32 + .15 * k, -.10, .81), scale=(.075, .06, .06), segments=28, ring_count=18)
    z = b = None
    z, sc, A = V.ziad((-.02, -1.35, 0), .1)
    b = V.burghi()
    F = flakes(380, 14, ((-5, 5), (-3, 6), 4.5))
    V.snowlight(1.05, (0, 0, 1.1))

    def anim(t, lt, u):
        for i, P in enumerate(SW):
            P.rotation_euler.x = .30 * math.sin(lt * 2.0 + i * .7)
        g = T.w(9) - T.w(8)
        hands(z, HANG, ((.30, -.30, 1.05, .3, .5), (-.40, -.28, 1.30, .5, .2)), ease(seg(lt, g, g + .4)))
        K.face(z, brows=.15, lids=-.15, jaw=T.amp(t, "Z"), yaw=lerp(-.4, -.1, seg(lt, g, g + .4)), pitch=.03, blink=lt - 1.3)
        sc.rotation_euler = (-.3 + .15 * math.sin(lt * 5), .3, 0)
        place(b, -.95, -1.30, 0, .55)
        C.act(t, T.amp(t, "B"), look=(.6, .2), wide=.2, brow=-.3, tilt=.08, arms=(.4, .9), blink=lt - .9)
        snowfall(F, t, .8, .15)
        k = ease(u)
        cam((lerp(2.3, -.4, k), lerp(-3.6, -5.4, k), lerp(.7, 1.7, k)), (lerp(.7, .1, k), 0, lerp(1.15, 1.2, k)), 27, roll=lerp(.07, -.04, u))
        return {}
    return anim


def s_box(S, T):
    """Lost property. One flip-flop, one beach ball, no summer."""
    V.grey()
    V.snowfield(9)
    V.pines(24, 9, 5., 13.)
    V.farm((-3.6, 6.4, .1), 1.3, .4)
    b = V.burghi()
    wd = K.pbr("bxw", (.50, .26, .10), .65, bump=.5, bscale=7)
    X = K.empty("bx", (.55, -.30, 0))
    for x, y, sx, sy in ((0, -.36, .55, .03), (0, .36, .55, .03), (-.55, 0, .03, .38), (.55, 0, .03, .38)):
        K.prim("cube", "b0", wd, X, loc=(x, y, .28), scale=(sx, sy, .28), bevel=.01, size=2)
    ba = [K.pbr("bb%d" % i, c, .3, coat=.7) for i, c in enumerate(((.95, .08, .10), (.98, .95, .90), (.03, .30, .80), (1, .70, .05)))]
    BL = K.empty("bal")
    for k in range(8):
        n, m = 6, 16
        v = [(.24 * math.sin(PI * j / m) * math.cos(2 * PI * (k + i / n) / 8), .24 * math.sin(PI * j / m) * math.sin(2 * PI * (k + i / n) / 8), .24 * math.cos(PI * j / m)) for j in range(m + 1) for i in range(n + 1)]
        K.mesh("bl", v, [(j * (n + 1) + i, j * (n + 1) + i + 1, (j + 1) * (n + 1) + i + 1, (j + 1) * (n + 1) + i) for j in range(m) for i in range(n)], ba[(0, 1, 2, 1, 3, 1, 0, 1)[k]], BL)
    FL = []
    for i, c in enumerate(((1, .25, .45), (.05, .65, .60), (1, .55, .05))):
        E = K.empty("ff")
        o = K.prim("cylinder", "f0", K.pbr("ff%d" % i, c, .6), E, scale=(.07, .15, 1), radius=1, depth=.022, vertices=40, bevel=.006)
        for q in (-1, 1):
            K.tube("f1", [(0, -.07, .015), (q * .035, -.02, .05), (q * .062, .05, .015)], .008, ba[1], E)
        FL.append(E)
    GL = K.empty("gls")
    for q in (-1, 1):
        K.prim("cylinder", "g0", K.pbr("sgl", (.01, .01, .02), .05, coat=1.), GL, loc=(q * .085, 0, 0), rot=(PI / 2, 0, 0), radius=.072, depth=.014, vertices=40, bevel=.004)
        K.prim("torus", "g1", ba[0], GL, loc=(q * .085, 0, 0), rot=(PI / 2, 0, 0), major_radius=.074, minor_radius=.010, major_segments=48)
    F = flakes(300, 15)
    V.snowlight(1.05, (0, 0, 1.))

    def anim(t, lt, u):
        d = abs(math.sin(lt * 5))
        place(b, -.10, .16, 0, .55)
        C.act(t, 1.1 * T.amp(t, "B"), look=(.4, lerp(-.8, .5, seg(lt, 1.2, 1.5))), wide=.6, brow=-.4, nod=lerp(.35, 0, seg(lt, 1.2, 1.6)) + .1 * d, arms=(1.2 + 1.2 * d, 1.2 + 1.2 * (1 - d)), blink=lt - 1.)
        for i, (o, k, vx, vy) in enumerate(((BL, .1, .55, -.4), (FL[0], .35, -.6, -.7), (FL[1], .62, .9, -.1), (GL, .85, -.15, -.9), (FL[2], 1.1, .4, -.8))):
            a = lt - k
            if a < 0:
                o.location = (.55, -.3, .2)
            else:
                zf = .3 + 3.4 * a - 4.4 * a * a
                o.location = (.55 + vx * a, -.30 + vy * a * .8, max(.03 if o is not BL else .24, zf))
                o.rotation_euler = (6 * a, 4 * a, 3 * a) if zf > .1 else (0, 0, i)
        snowfall(F, t, .6, .17)
        cam((lerp(1.5, .1, ease(u)), lerp(-3.0, -3.2, u), lerp(.8, 1.5, u)), (.25, 0, .98), 29, roll=lerp(-.08, .05, u))
        return {}
    return anim


def s_go(S, T):
    """One lantern, two small people, a lot of white."""
    V.grey(.55)
    V.snowfield(10, flat=9)
    V.pines(36, 10, 4., 12., fog=.25)
    z, sc, A = V.ziad((.25, 0, 0), .0)
    b = V.burghi()
    L = K.empty("lan")
    br = K.pbr("gol", (1, .66, .22), .22, 1.)
    for zz in (0, .24):
        K.prim("cylinder", "l0", br, L, loc=(0, 0, zz), radius=.075, depth=.03, vertices=32, bevel=.006)
    K.prim("cylinder", "l1", K.pbr("lgl", (1, .75, .35), .1, emit=(1, .42, .08), es=3., alpha=.9), L, loc=(0, 0, .12), radius=.055, depth=.20, vertices=32)
    K.prim("torus", "l2", br, L, loc=(0, 0, .33), rot=(PI / 2, 0, 0), major_radius=.06, minor_radius=.008, major_segments=32)
    for k in range(4):
        a = PI / 2 * k + .4
        K.prim("cylinder", "l3", br, L, loc=(.068 * math.cos(a), .068 * math.sin(a), .12), radius=.006, depth=.24, vertices=8)
    P = K.light("POINT", (0, 0, .12), 60, (1, .52, .18), .08, parent=L)
    F = flakes(480, 16, ((-5, 5), (-4, 6), 4.5), (.012, .038))
    K.light("AREA", (-3, 5, 4), 260, (.50, .68, 1), 3, (0, 0, 1))
    K.light("AREA", (2, -5, 3), 110, (.60, .75, 1), 3, (0, 0, 1))

    def anim(t, lt, u):
        s = lt * 5.5
        y = lerp(.6, -.9, u)
        z.location = (.25, y, .02 * abs(math.sin(s)))
        A.location = z.location
        hands(z, HANG, ((.34, -.34, 1.52, .2, .3), (-.30, .10 * math.sin(s), .95, .1, .3)), 1)
        K.face(z, brows=-.05, lids=-.08, jaw=T.amp(t, "Z"), yaw=.0, pitch=.02, blink=lt - .8)
        sc.rotation_euler = (-.6 + .2 * math.sin(lt * 8), .8 + .2 * math.sin(lt * 7), 0)
        L.location = (.60, y - .40, 1.18)
        L.rotation_euler = (0, .20 * math.sin(s * .5), 0)
        place(b, -.45, y + .1, .01 * math.sin(lt * 30), .05)
        C.act(t, 0, look=(.3, 0), wide=.3, brow=-.2, tilt=.05 * math.sin(s), arms=(1.3, 1.3), blink=lt - 1.2)
        snowfall(F, t, 2.0, .24)
        cam((lerp(-.9, .3, ease(u)), lerp(-3.6, -3.4, u), lerp(.9, 1.3, u)), (0, 0, 1.18), 28, roll=lerp(-.05, .05, u))
        return {}
    return anim
