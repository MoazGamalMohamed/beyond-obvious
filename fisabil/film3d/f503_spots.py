"""FILM 5, scene 3: the Sun has freckles.

Lines: 0 B why did the Sun turn red | 1 Z because there is a fog in the sky that does not go away | 2 B I will blow on it with all my strength | 3 Z neither the wind removed it nor the rain | 4 B and what are these dots on her face |
5 Z sunspots, people saw them without a telescope | 6 B the Sun has freckles like children | 7 Z this freckle is bigger than the Earth | 8 B I will look too | 9 Z no! never look at the Sun | 10 B now I see twenty suns | (thunder) 11 Z a storm! run to that house
"""
import math
import random

try:
    import bpy
    import cast as C
    import court as Q
    import kit as K
    import villa as V
    from f402_crowd import place
    from f408_play import earth
    from f409_hit import vapour
    from f415_snow import flakes, snowcap, snowfall
    from f502_colours import cart
    from mathutils import Vector
    from m001_knock import HANG, UP, cam, hands, live
    seg, ease, lerp = K.seg, K.ease, K.lerp
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
FULL = ("s_peek", "s_no", "s_run")
SOURCES = [(1, 3, "AAAS"), (5, 5, "AAAS"), (7, 7, "NASA")]


def shots(T):
    w = T.w
    return [dict(t0=0, f=live(s_coin)), dict(t0=w(1) - .3, f=live(s_veil)), dict(t0=w(2) - .3, f=live(s_blow)), dict(t0=w(3) - .3, f=live(s_mill)), dict(t0=w(4) - .3, f=live(s_dots)), dict(t0=w(5) - .3, f=live(s_bridge)), dict(t0=w(6) - .3, f=live(s_freckles)),
            dict(t0=w(7) - .3, f=live(s_marble)), dict(t0=w(8) - .3, f=live(s_peek)), dict(t0=w(9) - .3, f=live(s_no)), dict(t0=w(10) - .3, f=live(s_twenty)), dict(t0=T.we(10) + .2, f=live(s_storm)), dict(t0=w(11) - .3, f=live(s_run))]


def haze(k=1.):
    """The dry fog of 1816: rust and rose, everything has a colour that it should not have."""
    return Q.dusk(top=(.16 * k, .10 * k, .10 * k), mid=(.46 * k, .24 * k, .17 * k), low=(.86 * k, .46 * k, .25 * k), sun=None, k=.9)


def redsun(loc, r=1., spots=True, es=1.):
    """A dull red coin with ink on it. Faces the camera side (-y)."""
    E = K.empty("rsu", loc)
    m = K.pbr("rsun", (.35, .015, .008), .9, emit=(.80, .030, .008), es=es, col2=(.55, .03, .01), cscale=2)
    K.prim("uv_sphere", "r0", m, E, scale=(r,) * 3, segments=90, ring_count=60)
    if spots:
        dk, pn = K.pbr("rsd", (.03, .004, .004), .95), K.pbr("rsp", (.28, .03, .015), .95, emit=(1, .06, .01), es=.18)
        for x, z, s in ((-.30, .22, .085), (-.18, .16, .045), (-.40, .12, .035), (.28, -.16, .070), (.40, -.10, .040), (.17, -.24, .030), (.06, .42, .028)):
            y = -math.sqrt(max(0, 1 - x * x - z * z))
            d = Vector((x, y, z))
            for mm, k, up in ((pn, 1.6, 1.001), (dk, 1., 1.006)):
                o = K.prim("ico_sphere", "r1", mm, E, loc=d * r * up, subdivisions=4)
                o.scale = (s * k * r, s * k * r, .010 * r)
                o.rotation_euler = d.to_track_quat("Z", "Y").to_euler()
                for w in o.data.vertices:
                    a = math.atan2(w.co.y, w.co.x)
                    q = 1 + .22 * math.sin(3 * a + x * 30) + .12 * math.sin(7 * a + z * 40)
                    w.co.x *= q
                    w.co.y *= q
    return E


def rusty(k=1., tgt=(0, 0, 1.1)):
    return [K.light("AREA", (-3, -4.2, 4.2), 420 * k, (1, .82, .66), 2.6, tgt), K.light("AREA", (3.2, -3.4, 2.2), 170 * k, (.70, .78, 1), 1.8, tgt), K.light("AREA", (.5, 4.5, 3.4), 330 * k, (1, .30, .14), 2.2, tgt)]


def s_coin(S, T):
    """A frozen lake, two small people, and a Sun that you would not buy."""
    haze()
    g, h = V.snowfield(21, flat=5, amp=.8)
    K.prim("cylinder", "lk", K.pbr("lki", (.20, .13, .14), .06, coat=1., bump=.15, bscale=2), None, loc=(0, 5.0, .06), scale=(1.5, 1, 1), radius=3.4, depth=.02, vertices=90)
    SU = redsun((1.4, 26, 7.4), 3.0)
    V.pines(22, 22, 9., 18., fog=.15)
    z, sc, A = V.ziad((-.25, 0, 0), PI - .15)
    b = V.burghi()
    F = flakes(260, 31)
    rusty()

    def anim(t, lt, u):
        hands(z, HANG)
        K.face(z, brows=0, lids=0, jaw=0, yaw=.2, pitch=-.12, blink=9)
        sc.rotation_euler = (.3 + .1 * math.sin(lt * 5), .2, 0)
        place(b, -1.05, .05, 0, PI + .3 - .9 * ease(seg(lt, 1.0, 1.5)))
        C.act(t, T.amp(t, "B"), look=(0, .8), wide=.2, nod=-.18, tilt=.08 * math.sin(lt * 3), arms=(.4, 1.9), blink=9)
        snowfall(F, t, .4, .14)
        cam((lerp(-1.8, -.5, ease(u)), lerp(-3.2, -4.4, u), lerp(.7, 1.5, u)), (lerp(.2, .35, u), 4, lerp(2.2, 2.0, u)), 30, roll=lerp(-.07, .04, u))
        return {}
    return anim


def s_veil(S, T):
    """He climbs to the sky to wipe it. The cloth gets dirty. The sky does not get clean."""
    haze()
    V.snowfield(23)
    SU = redsun((-2.3, 14, 7.6), 2.1, False)
    z, sc, A = V.ziad((.25, .25, 1.55), .05)
    wd = K.pbr("bxw", (.50, .26, .10), .65, bump=.5, bscale=7)
    for x in (.02, .48):
        K.tube("l0", [(x, -.35, -.2), (x, .55, 3.0)], .030, wd)
    for i in range(9):
        q = (i + .5) / 9
        K.prim("cylinder", "l1", wd, None, loc=(.25, lerp(-.35, .55, q), lerp(-.2, 3.0, q)), rot=(0, PI / 2, 0), radius=.020, depth=.46, vertices=14)
    vm = K.pbr("vei", (.90, .52, .32), 1., alpha=.55, emit=(1, .40, .18), es=.10)
    v, f, n, m = [], [], 44, 16
    for j in range(m + 1):
        for i in range(n + 1):
            x, zz = lerp(-4.6, 4.6, i / n), lerp(2.0, 5.2, j / m)
            v.append((x, .95 + .10 * math.sin(x * 2 + zz), zz))
    f = [(j * (n + 1) + i, j * (n + 1) + i + 1, (j + 1) * (n + 1) + i + 1, (j + 1) * (n + 1) + i) for j in range(m) for i in range(n)]
    VE = K.mesh("ve", v, f, vm)
    cl = K.pbr("clo", (.95, .93, .88), .9, sss=.2)
    CL = K.prim("ico_sphere", "cl", cl, None, subdivisions=5)
    for w in CL.data.vertices:
        w.co *= 1 + .35 * K.fbm(w.co.x * 3, w.co.y * 3, w.co.z * 3, 3)
    F = flakes(240, 32, ((-4, 4), (-2, 5), 5.))
    rusty(1., (0, 0, 2.6))
    ns = cl.node_tree.nodes.get("Principled BSDF")

    def anim(t, lt, u):
        s = math.sin(lt * 7)
        p = (.30 + .20 * s, -.30, 1.72 + .08 * math.cos(lt * 7), .3, .3)
        hands(z, HANG, (p, (-.26, -.38, 1.10, .1, .9)), 1)
        K.face(z, brows=.25, lids=-.05, jaw=T.amp(t, "Z"), yaw=.10, pitch=-.12, blink=lt - .8)
        CL.location = (.25 + p[0], .25 + p[1] - .05, 1.55 + p[2] + .05)
        CL.scale = (.13, .06, .10)
        c = ease(seg(lt, .6, 1.8))
        for l in list(ns.inputs["Base Color"].links):
            cl.node_tree.links.remove(l)
        ns.inputs["Base Color"].default_value = (lerp(.95, .22, c), lerp(.93, .09, c), lerp(.88, .04, c), 1)
        sc.rotation_euler = (-.4 + .1 * math.sin(lt * 5), .4, 0)
        VE.location.x = .3 * math.sin(lt * .6)
        snowfall(F, t, .6, .15)
        cam((lerp(1.5, -.5, ease(u)), lerp(-3.0, -3.3, u), lerp(1.9, 2.9, u)), (.05, 0, lerp(2.7, 2.95, u)), 29, roll=lerp(.08, -.05, u))
        return {}
    return anim


def s_blow(S, T):
    """One robot, one bellows of a blacksmith, one sky."""
    haze()
    V.snowfield(24)
    V.farm((-4.2, 7.0, .1), 1.4, .4)
    SU = redsun((3.6, 22, 6.6), 2.3)
    b = V.burghi()
    wd, le = K.pbr("bxw", (.50, .26, .10), .65, bump=.5, bscale=7), K.pbr("lea", (.30, .08, .04), .55, coat=.3, bump=.4, bscale=30)
    BE = K.empty("bel", (.42, -.35, 1.05))
    PL = []
    for q in (-1, 1):
        P = K.empty("bp", (.62, 0, 0), BE)
        o = K.prim("cylinder", "b0", wd, P, loc=(-.60, 0, 0), scale=(1.35, 1, 1), radius=.30, depth=.035, vertices=60, bevel=.008)
        K.prim("cylinder", "b1", wd, P, loc=(-1.14, 0, 0), rot=(0, PI / 2, 0), radius=.028, depth=.36, vertices=20)
        PL.append((q, P))
    K.prim("cone", "b2", K.pbr("gol", (1, .66, .22), .22, 1.), BE, loc=(.78, 0, 0), rot=(0, PI / 2, 0), radius1=.075, radius2=.028, depth=.42, vertices=32)
    BG = K.prim("uv_sphere", "b3", le, BE, loc=(.02, 0, 0), scale=(.40, .27, .16), segments=50, ring_count=40)
    BE.rotation_euler = (0, -.50, .10)
    PF = [(K.prim("ico_sphere", "pf", vapour("blw", (.95, .85, .80), .35), None, subdivisions=4, radius=1.), i / 22, random.Random(i).uniform(-1, 1), random.Random(i + 9).uniform(-1, 1)) for i in range(22)]
    F = flakes(320, 33)
    rusty()

    def anim(t, lt, u):
        s = .5 + .5 * math.sin(lt * 7.5)
        for q, P in PL:
            P.rotation_euler.y = q * lerp(.06, .30, s)
        BG.scale.z = lerp(.07, .20, s)
        place(b, -.42, .05, .03 * s, .35)
        C.act(t, T.amp(t, "B"), look=(.8, .6), wide=.35, brow=-.3, tilt=-.10 + .10 * s, arms=(lerp(1.2, 1.8, s), lerp(1.2, 1.8, s)), blink=lt - 1.)
        d = Vector((math.cos(.5), .12, math.sin(.5)))
        for o, p, a, w in PF:
            q = (lt * .95 + p) % 1
            o.location = Vector((1.25, -.28, 1.55)) + d * 3.2 * q + Vector((0, a * .5 * q, w * .5 * q))
            o.scale = ((.05 + .38 * q) * min(1, 5 * (1 - q)) + 1e-4,) * 3
        snowfall(F, t, lerp(.5, 1.4, s), .16)
        cam((lerp(-1.0, .5, ease(u)), lerp(-3.4, -3.6, u), lerp(.9, 1.5, u)), (.22, 0, 1.38), 29, roll=lerp(-.08, .06, u))
        return {}
    return anim


def s_mill(S, T):
    """The wind works. The rain works. The Sun is still the colour of a brick."""
    haze(.8)
    V.snowfield(25, flat=7)
    SU = redsun((-3.6, 26, 7.6), 2.8)
    M = K.empty("mil", (.95, 3.4, 0))
    wl = K.pbr("mwl", (.75, .68, .56), .85, bump=.5, bscale=9)
    sn = K.pbr("scp", (.94, .97, 1), .75, sss=.35, bump=.3, bscale=14)
    wd = K.pbr("bxw", (.50, .26, .10), .65, bump=.5, bscale=7)
    V.lathe("m0", [(.98, -.1), (.92, .5), (.78, 1.6), (.68, 2.5), (.66, 2.6)], wl, M, n=60)
    V.lathe("m1", [(.76, 2.58), (.72, 2.75), (.50, 3.10), (.18, 3.32), (0, 3.36)], sn, M, n=60)
    K.prim("cube", "m2", K.pbr("fdo", (.10, .20, .22), .6, coat=.2), M, loc=(0, -.93, .45), scale=(.20, .03, .42), bevel=.01, size=2)
    K.prim("cube", "m3", K.pbr("fwi", (1, .7, .3), .4, emit=(1, .42, .09), es=2.2), M, loc=(0, -.76, 1.65), scale=(.13, .03, .16), size=2)
    HU = K.empty("mhu", (0, -.86, 2.55), M)
    sa = K.pbr("shs", (.95, .92, .82), .8, sss=.25)
    for k in range(4):
        P = K.empty("mar", (0, 0, 0), HU)
        P.rotation_euler.y = PI / 2 * k
        K.prim("cube", "m4", wd, P, loc=(0, 0, .95), scale=(.028, .02, .95), size=2)
        for j in range(8):
            K.prim("cube", "m5", wd, P, loc=(.16, 0, .35 + .20 * j), scale=(.17, .010, .012), size=2)
        K.prim("cube", "m6", sa, P, loc=(.175, .015, 1.05), scale=(.15, .004, .78), size=2)
    z, sc, A = V.ziad((-.75, -.35, 0), .25)
    RA = V.Rain(((-3.5, 3.5), (-1.5, 4), (0, 4.6)), 260, 4, .26, (.80, .70, .66))
    rusty(1., (0, .5, 1.4))

    def anim(t, lt, u):
        HU.rotation_euler.y = -lt * 3.6
        RA.move(t, 7.5, 2.4)
        k = ease(seg(lt, T.w(3, 3) - T.w(3) + .1, T.w(3, 3) - T.w(3) + .5)) if len(T.lines[3]["words"]) > 3 else ease(seg(lt, 1.2, 1.6))
        hands(z, HANG, ((.55, -.16, lerp(1.45, 1.10, k), .5, .1), (-.40, -.30, lerp(1.0, 1.42, k), .5, .1)), ease(seg(lt, .1, .4)))
        K.face(z, brows=.2, lids=-.12, jaw=T.amp(t, "Z"), yaw=lerp(.30, -.10, k), pitch=.02, blink=lt - .7)
        sc.rotation_euler = (-.7 + .25 * math.sin(lt * 9), .9 + .2 * math.sin(lt * 8), 0)
        cam((lerp(-1.7, .3, ease(u)), lerp(-3.4, -4.2, u), lerp(.7, 1.5, u)), (-.02, 1, lerp(1.45, 1.6, u)), 29, roll=lerp(-.09, .05, u))
        return {}
    return anim


def s_dots(S, T):
    """He tries to clean the picture of the Sun, on a puddle of ice."""
    haze()
    V.snowfield(26)
    V.pines(24, 26, 5.)
    b = V.burghi()
    K.prim("cylinder", "ic", K.pbr("lki2", (.10, .06, .07), .03, coat=1.), None, loc=(.60, -.60, .045), scale=(1.15, .9, 1), radius=.62, depth=.02, vertices=80)
    SU = redsun((.60, -.58, .06), .42, es=1.)
    SU.rotation_euler.x = -PI / 2 + .25
    SU.scale.y = .30
    for i in range(12):
        a = 2 * PI * i / 12
        snowcap(None, (.60 + .72 * math.cos(a), -.60 + .58 * math.sin(a), .03), (.17, .15, .10), i)
    F = flakes(260, 34)
    rusty(1., (0, 0, .8))
    K.light("POINT", (.60, -.75, .62), 9, (1, .22, .08), .2)

    def anim(t, lt, u):
        s = math.sin(lt * 8)
        place(b, -.28, .02, 0, .62)
        C.act(t, T.amp(t, "B"), look=(.35 + .1 * s, -.85), wide=.3, brow=-.3, nod=.30, tilt=.10, arms=(.5, 1.05 + .12 * s), blink=lt - .8)
        snowfall(F, t, .4, .15)
        cam((lerp(1.7, .8, ease(u)), lerp(-3.1, -2.9, u), lerp(1.5, 2.3, u)), (.20, -.25, lerp(.62, .56, u)), 29, roll=lerp(-.06, .06, u))
        return {}
    return anim


def s_bridge(S, T):
    """A stone bridge full of people. Everyone points the same way; the dog too."""
    haze(.95)
    V.snowfield(27, flat=9)
    st = K.pbr("hst", (.46, .42, .38), .8, bump=.5, bscale=9, col2=(.32, .28, .26), cscale=2)
    sn = K.pbr("scp", (.94, .97, 1), .75, sss=.35, bump=.3, bscale=14)
    v, n = [], 40
    top = lambda x: .55 * math.cos(x * .42)
    for i in range(n + 1):
        x = lerp(-3.8, 3.8, i / n)
        lo = -1.2 if abs(x) > 1.25 else math.sqrt(max(0, 1.25 ** 2 - x * x)) - 1.05
        for y in (-.55, .75):
            v += [(x, y, lo), (x, y, top(x) - .02)]
    f = []
    for i in range(n):
        a = 4 * i
        f += [(a, a + 4, a + 5, a + 1), (a + 2, a + 3, a + 7, a + 6), (a + 1, a + 5, a + 7, a + 3), (a, a + 2, a + 6, a + 4)]
    K.mesh("br", v, f, st, None, smooth=False)
    for i in range(26):
        x = lerp(-3.6, 3.6, i / 25)
        K.prim("cube", "bp", st, None, loc=(x, .70, top(x) + .20), scale=(.15, .10, .22), bevel=.025, size=2)
        if i % 2:
            K.prim("cube", "bs", sn, None, loc=(x, .70, top(x) + .43), scale=(.15, .11, .035), bevel=.03, size=2)
    SU = redsun((.9, 24, 8.2), 3.3)
    G = [V.Guest("poet", (-1.55, .05, top(1.55)), .35), V.Guest("mary", (-.75, -.05, top(.75)), .25), V.Guest("doctor", (1.35, .05, top(1.35)), -.30), V.Guest("mary", (2.1, .1, top(2.1)), -.3, .72)]
    z, sc, A = V.ziad((.32, -.20, top(.3)), .0)
    br = K.pbr("dgb", (.40, .20, .09), .7, bump=.5, bscale=30)
    DG = K.empty("dog", (-2.35, -.15, top(2.35)))
    DG.rotation_euler.z = .6
    K.prim("ico_sphere", "d0", br, DG, loc=(0, .10, .30), scale=(.13, .26, .13), subdivisions=5)
    K.prim("ico_sphere", "d1", br, DG, loc=(0, -.20, .52), scale=(.12, .13, .12), subdivisions=5)
    K.prim("ico_sphere", "d2", br, DG, loc=(0, -.32, .50), scale=(.055, .09, .05), subdivisions=4)
    K.prim("uv_sphere", "d3", K.pbr("5k", (.01, .01, .02), .04, coat=1.), DG, loc=(0, -.41, .52), scale=(.022,) * 3)
    import sea5 as Z5
    de = Z5.eyes(DG, .032, .05, -.295, .575)
    for q in (-1, 1):
        o = K.prim("ico_sphere", "d4", br, DG, loc=(q * .12, -.17, .50), scale=(.03, .06, .11), subdivisions=4)
        for y in (-.06, .27):
            K.tube("d5", [(q * .07, y, .25), (q * .075, y, 0)], .032, br, DG)
    TL = K.tube("d6", [(0, 0, 0), (0, .10, .10), (0, .12, .24)], .025, br, DG)
    TL.location = (0, .34, .34)
    F = flakes(260, 35)
    rusty(1.05, (0, 0, 1.4))

    def anim(t, lt, u):
        k = ease(seg(lt, .15, .55))
        pt = lambda q, h: (q * .22 + .16, .30, h) if k > .5 else None
        for i, g in enumerate(G):
            h = .95 * g.h
            g.pose(t, look=(.1, .6), wide=.6, brow=1, mouth=.55 * k, pitch=-.10, blink=lt - .6 - .2 * i, hands=[None, (.34, -.12, lerp(.6, 1.45 * g.h, k))] if i != 2 else [(-.10, -.24, .90 * g.h), (.10, -.24, .90 * g.h)])
        Z5.look(de, .2, .8, .032, lt - 1.1)
        DG.rotation_euler.x = -.12
        TL.rotation_euler.y = .7 * math.sin(lt * 16)
        hands(z, HANG, ((.42, -.20, 1.62, .4, .1), (-.28, -.34, 1.12, .1, .5)), k)
        K.face(z, brows=.4, lids=0, jaw=T.amp(t, "Z"), yaw=-.15, pitch=0, blink=lt - .9)
        sc.rotation_euler = (-.3 + .1 * math.sin(lt * 5), .3, 0)
        snowfall(F, t, .5, .15)
        cam((lerp(-2.4, .4, ease(u)), lerp(-4.0, -5.0, u), lerp(.8, 1.9, u)), (.02, .4, lerp(1.35, 1.65, u)), 29, roll=lerp(-.08, .05, u))
        return {}
    return anim


def s_freckles(S, T):
    """A portrait of her as a child."""
    Q.dusk(top=(.26, .10, .12), mid=(.70, .28, .20), low=(.98, .60, .36), sun=None, k=.9)
    import sea5 as Z5
    SU = redsun((0, 3.2, 2.0), 1.75, False, 1.15)
    SU.children[0].data.materials[0] = K.pbr("sfc", (.95, .30, .06), .7, emit=(1, .22, .03), es=.55, sss=.2)
    ry = K.pbr("sry", (1, .40, .05), .6, emit=(1, .20, .02), es=.6)
    RY = []
    for k in range(18):
        a = 2 * PI * k / 18
        P = K.empty("ray", (0, 0, 0), SU)
        P.rotation_euler.y = a
        K.prim("cone", "rr", ry, P, loc=(0, 0, 2.12), scale=(1, .5, 1), radius1=.24, radius2=.02, depth=.50, vertices=28)
        RY.append((P, k))
    e = Z5.eyes(SU, .24, .36, -1.62, .26)
    ck = K.pbr("skk", (1, .10, .06), .6, sss=.3)
    for q in (-1, 1):
        K.prim("uv_sphere", "ck", ck, SU, loc=(q * .80, -1.52, -.22), scale=(.22, .05, .14), segments=36, ring_count=20)
    fr = K.pbr("frk", (.30, .035, .01), .9)
    r = random.Random(8)
    FR = []
    for q in (-1, 1):
        for i in range(9):
            x, z = q * r.uniform(.24, .98), r.uniform(-.34, .06)
            y = -math.sqrt(max(.1, 1.76 ** 2 - x * x - z * z))
            FR.append((K.prim("uv_sphere", "fr", fr, SU, loc=(x, y, z), scale=(.05, .022, .05), segments=20, ring_count=12), r.uniform(0, .6), r.uniform(.6, 1.1)))
    mo = K.tube("smi", [(-.34, 0, .10), (-.16, -.03, -.03), (.16, -.03, -.03), (.34, 0, .10)], .035, K.pbr("smm", (.35, .02, .02), .5), SU)
    mo.location = (0, -1.70, -.58)
    b = V.burghi()
    K.terrain("gr", K.pbr("snf2", (.92, .70, .62), .8, sss=.3, bump=.3, bscale=10), (20, 14), 90, lambda x, y: .10 * K.fbm(x * .5, y * .5, 2, 4))
    rusty(1., (0, 1, 1.5))

    def anim(t, lt, u):
        SU.location.z = 2.05 + .05 * math.sin(lt * 2)
        SU.rotation_euler = (0, .05 * math.sin(lt * 2.4), .10 * math.sin(lt * 1.7))
        for P, k in RY:
            s = 1 + .10 * math.sin(lt * 5 + k * PI)
            P.scale = (1, 1, s)
        Z5.look(e, lerp(-.5, .1, seg(lt, .8, 1.)), -.5, .24, lt - .5 if lt < 1.3 else lt - 1.5, 0)
        for o, a, s in FR:
            k = ease(seg(lt, .15 + a, .30 + a))
            o.scale = (.05 * s * k + 1e-4, .022 * k + 1e-4, .05 * s * k + 1e-4)
        place(b, -1.35, -.35, 0, .65)
        C.act(t, T.amp(t, "B"), look=(.7, .6), wide=.3, brow=-.3, nod=-.12, tilt=.08 * math.sin(lt * 4), arms=(.4, 1.9), blink=lt - .9)
        cam((lerp(1.2, -.3, ease(u)), lerp(-4.3, -4.7, u), lerp(1.0, 1.7, u)), (-.10, 1, 1.75), 31, roll=lerp(.07, -.05, u))
        return {}
    return anim


def s_marble(S, T):
    """The skin of the Sun: rice grains of fire, one black hole of a lake, and a blue marble that would fall in."""
    K.world((.004, .002, .004), 1)
    m = bpy.data.materials.new("skn")
    m.use_nodes = True
    nt = m.node_tree
    nt.nodes.clear()
    N, L = nt.nodes.new, nt.links.new
    out, em, tc, vo, rp, at, mu = N("ShaderNodeOutputMaterial"), N("ShaderNodeEmission"), N("ShaderNodeTexCoord"), N("ShaderNodeTexVoronoi"), N("ShaderNodeValToRGB"), N("ShaderNodeVertexColor"), N("ShaderNodeMixRGB")
    vo.inputs["Scale"].default_value = 5.5
    e = rp.color_ramp.elements
    e[0].position, e[0].color = .0, (1, .30, .03, 1)
    e[1].position, e[1].color = .75, (.55, .035, .002, 1)
    at.layer_name = "c"
    mu.blend_type, mu.inputs[0].default_value = "MULTIPLY", 1.
    L(tc.outputs["Object"], vo.inputs["Vector"])
    L(vo.outputs[0], rp.inputs[0])
    L(rp.outputs[0], mu.inputs[1])
    L(at.outputs[0], mu.inputs[2])
    L(mu.outputs[0], em.inputs[0])
    em.inputs[1].default_value = 1.
    L(em.outputs[0], out.inputs[0])

    def rim(x, y):
        a = math.atan2(y - 1.0, x - .55)
        return math.hypot((x - .55) / 1.55, (y - 1.0) / 1.25) * (1 + .10 * math.sin(3 * a + 1) + .05 * math.sin(8 * a))
    g = K.terrain("ss", m, (16, 14), 240, lambda x, y: -.55 * (1 - ease(seg(rim(x, y), .45, 1.05))) + .05 * K.fbm(x * 2, y * 2, 1, 4) - .010 * (x * x + y * y))
    vc = g.data.color_attributes.new("c", "FLOAT_COLOR", "POINT")
    for i, w in enumerate(g.data.vertices):
        d = rim(w.co.x, w.co.y)
        a = math.atan2(w.co.y - 1.0, w.co.x - .55)
        if d < .50:
            c = (.035, .02, .02)
        elif d < 1.02:
            k = .22 + .16 * math.sin(a * 46 + 3 * math.sin(a * 7))                       # threads of the half shadow
            c = (k, k * .8, k * .7)
        else:
            c = (1, 1, 1)
        vc.data[i].color = (*c, 1)
    G = earth(.40)
    K.light("AREA", (.4, 1, -.1), 60, (1, .25, .05), 2., (.3, .8, 2))
    K.light("AREA", (-3, -4, 5), 420, (1, .90, .80), 1.5, (.3, .8, 1.2))
    r = random.Random(5)
    fl = K.pbr("flm", (.6, .1, .02), .6, emit=(1, .045, .002), es=1.3)
    LP = [K.tube("lp", [(x, y, -.1), (x + .1, y, h * .8), (x + .5, y, h), (x + .95, y, h * .7), (x + 1.0, y, -.1)], .035, fl) for x, y, h in ((-4.2, 5.2, 1.5), (-3.9, 5.5, 1.0), (3.4, 5.6, 1.7), (3.8, 5.9, 1.1))]

    def anim(t, lt, u):
        G.location = (lerp(-1.6, .50, ease(u)), lerp(-.1, .92, ease(u)), lerp(1.25, .42, ease(u)) + .03 * math.sin(lt * 2))
        G.rotation_euler = (.2, .1, lt * .7)
        vo.inputs["Randomness"].default_value = 1 - .10 * abs(math.sin(lt * .8))
        for i, o in enumerate(LP):
            o.scale.z = 1 + .12 * math.sin(lt * 3 + i)
        cam((lerp(-1.6, .5, ease(u)), lerp(-3.4, -3.9, u), lerp(1.6, 3.2, u)), (lerp(-.4, .4, u), .8, .15), 30, roll=lerp(-.10, .05, u))
        return {}
    return anim


def s_peek(S, T):
    """Slowly, slowly he turns round."""
    haze()
    V.snowfield(28)
    V.pines(20, 28, 5.)
    b = V.burghi()
    K.light("AREA", (2.4, -3.2, 3.0), 240, (1, .24, .10), .8, (0, 0, 1.3))
    F = flakes(260, 36)
    rusty(.9)

    def anim(t, lt, u):
        k = ease(seg(lt, .1, .9))
        place(b, 0, 0, 0, lerp(-2.4, .30, k))
        C.act(t, T.amp(t, "B"), look=(.6, lerp(0, .9, k)), wide=.9 * k, brow=-.5, nod=-.16 * k, tilt=.05, arms=(.5, 2.0 * k), blink=9)
        snowfall(F, t, .5, .16)
        cam((lerp(-.6, .25, ease(u)), lerp(-2.2, -1.55, u), lerp(1.15, 1.30, u)), (0, 0, 1.30), 30, roll=lerp(-.05, .08, u))
        return {}
    return anim


def s_no(S, T):
    """Ziad arrives with the lid of the soup pot."""
    haze()
    V.snowfield(29)
    V.farm((3.6, 6.6, .1), 1.4, -.4)
    V.pines(14, 29, 6.)
    z, sc, A = V.ziad((.62, .15, 0), -.55)
    b = V.burghi()
    LD = K.empty("lid")
    me = K.pbr("lme", (.75, .77, .80), .2, 1., bump=.15, bscale=8)
    V.lathe("l0", [(.36, 0), (.35, .02), (.28, .07), (.12, .105), (0, .11)], me, LD, n=60)
    K.prim("uv_sphere", "l1", K.pbr("bxw", (.50, .26, .10), .65, bump=.5, bscale=7), LD, loc=(0, 0, .145), scale=(.045, .045, .04), segments=28, ring_count=18)
    F = flakes(280, 37)
    rusty(1.05, (0, 0, 1.3))

    def anim(t, lt, u):
        k = ease(seg(lt, .10, .30))
        x = lerp(2.4, .62, k)
        z.location.x = A.location.x = x
        hands(z, UP, ((.30, -.62, 1.34, .1, .8), (-.42, -.50, 1.46, .3, .4)), k)
        K.face(z, brows=lerp(.9, .3, seg(lt, .9, 1.4)), lids=.4 * (lt < 1.2), jaw=1.1 * T.amp(t, "Z"), yaw=-.15, pitch=.03, blink=lt - 1.3)
        sc.rotation_euler = (-.6, -1.1 * (1 - seg(lt, .3, .8)) + .2, 0)
        q = math.exp(-7 * max(0, lt - .28)) * (lt > .28)
        LD.location = Vector((lerp(1.9, -.33, k), -.56, lerp(1.7, 1.36, k)))
        LD.rotation_euler = (PI / 2 + .10 * math.sin(lt * 60) * q, 0, .12)
        place(b, -.45, 0, .02 * q, .05)
        C.act(t, 0, look=(.0, .2), wide=1., brow=-1., tilt=.14 * q * math.sin(lt * 34), arms=(1.9, 1.9), blink=9)
        snowfall(F, t, .5, .16)
        cam((lerp(-.7, .4, ease(u)), lerp(-2.9, -3.1, u), lerp(1.2, 1.45, u)), (.08, 0, 1.30), 30, roll=lerp(.09, -.05, u) + .03 * q * math.sin(lt * 50))
        return {}
    return anim


def s_twenty(S, T):
    """The world as he sees it now."""
    haze()
    V.snowfield(30)
    b = V.burghi()
    SN = []
    r = random.Random(3)
    for i in range(20):
        a = i * 2.39996
        d = .55 + .30 * math.sqrt(i)
        SN.append((redsun((0, 0, 0), .15 + .05 * (i % 3), i % 4 == 0, 1.1), a, d))
    F = flakes(260, 38)
    rusty(1., (0, 0, 1.4))

    def anim(t, lt, u):
        s = lt * 1.6
        place(b, .05 * math.sin(lt * 3), 0, 0, .25 * math.sin(lt * 2.2))
        a = lt * 6
        C.act(t, T.amp(t, "B"), look=(.75 * math.cos(a), .75 * math.sin(a)), wide=.5, brow=-.5, tilt=.16 * math.sin(lt * 3), arms=(1.5, 1.5), blink=9)
        for i, (E, p, d) in enumerate(SN):
            k = ease(seg(lt, .03 * i, .03 * i + .25))
            E.location = (1.25 * d * math.cos(p + s), .55 + .55 * math.sin(p + s), 1.62 + .62 * d * math.sin(p * 1.3 + s * .8))
            E.scale = (k + 1e-4,) * 3
        snowfall(F, t, .5, .16)
        cam((lerp(.6, -.35, ease(u)), lerp(-2.9, -3.3, u), lerp(1.2, 1.5, u)), (0, 0, 1.48), 31, roll=.10 * math.sin(lt * 1.7))
        return {}
    return anim


def lakehouse(loc, s=1.):
    """The villa from outside: three floors of dark windows, one of them awake."""
    E = K.empty("vil", loc)
    E.scale = (s,) * 3
    wl = K.pbr("vwl", (.30, .26, .24), .85, bump=.4, bscale=6)
    rf = K.pbr("vrf", (.05, .055, .08), .7, bump=.6, bscale=14)
    dk = K.pbr("vdk", (.015, .02, .035), .15, coat=1.)
    lit = K.pbr("fwi", (1, .7, .3), .4, emit=(1, .42, .09), es=2.2)
    tr = K.pbr("vtr", (.55, .50, .44), .7)
    K.prim("cube", "v0", wl, E, loc=(0, 0, 1.5), scale=(2.1, 1.2, 1.5), bevel=.03, size=2)
    v = [(-2.35, -1.45, 3.0), (2.35, -1.45, 3.0), (2.35, 1.45, 3.0), (-2.35, 1.45, 3.0), (-1.15, -.3, 4.15), (1.15, -.3, 4.15), (1.15, .3, 4.15), (-1.15, .3, 4.15)]
    K.mesh("v1", v, [(0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7), (4, 5, 6, 7), (3, 2, 1, 0)], rf, E, smooth=False)
    for x in (-1.5, 1.4):
        K.prim("cube", "v2", wl, E, loc=(x, .2, 4.1), scale=(.16, .16, .55), size=2)
    for j, z in enumerate((.75, 1.62, 2.45)):
        for i, x in enumerate((-1.55, -.78, 0, .78, 1.55)):
            if j == 0 and i == 2:
                continue
            on = (i, j) == (1, 1)
            K.prim("cube", "v3", lit if on else dk, E, loc=(x, -1.205, z), scale=(.17, .02, .27), size=2)
            for q in (-1, 1):
                K.prim("cube", "v4", tr, E, loc=(x + q * .25, -1.215, z), scale=(.065, .02, .28), bevel=.005, size=2)
    K.prim("cube", "v5", K.pbr("vdo", (.09, .03, .02), .5, coat=.4), E, loc=(0, -1.21, .52), scale=(.28, .03, .52), bevel=.01, size=2)
    K.prim("cube", "v6", tr, E, loc=(0, -1.55, 1.28), scale=(2.15, .38, .045), size=2)
    for i in range(9):
        K.prim("cylinder", "v7", tr, E, loc=(-2.0 + .5 * i, -1.88, 1.47), radius=.018, depth=.34, vertices=10)
    K.prim("cube", "v8", tr, E, loc=(0, -1.88, 1.65), scale=(2.12, .03, .025), size=2)
    for x in (-1.95, -.65, .65, 1.95):
        K.prim("cylinder", "v9", tr, E, loc=(x, -1.85, .62), radius=.05, depth=1.25, vertices=20)
    K.light("POINT", (-.78, -1.7, 1.62), 40, (1, .50, .16), .2, parent=E)
    return E


def tempest(seed=1, back=6):
    """Night comes at four in the afternoon. Returns move(t, zaps) -> flash 0..1."""
    V.grey(1.)
    V.snowfield(seed, flat=7)
    Z = K.light("AREA", (2.5, 6, 7), 0, (.62, .78, 1), 2., (0, 0, .8))
    Z2 = K.light("AREA", (-2.5, -4.5, 4), 0, (.62, .78, 1), 2., (0, 0, .8))
    K.light("AREA", (-3, 4, 5), 260, (.35, .50, 1), 3, (0, 0, 1))
    K.light("AREA", (2.6, -4, 3), 150, (.62, .72, 1), 2.5, (0, 0, 1))
    dome = next(o for o in bpy.data.objects if o.name.startswith("dome"))
    em = next(n for n in dome.data.materials[0].node_tree.nodes if n.type == "EMISSION")
    e0 = em.inputs[1].default_value
    RA = V.Rain(((-5, 5), (-3, back), (0, 5.)), 330, seed, .28, (.62, .74, 1))

    def move(t, lt, zaps):
        k = V.zap(lt, zaps)
        Z.data.energy, Z2.data.energy = 3000 * k, 700 * k
        em.inputs[1].default_value = e0 * (1 + 7 * k)
        RA.move(t, 9., 4.)
        return k
    return move


def bolt(p, q, seed=1, r=.03):
    """One lightning from p to q with its little branches."""
    m = K.pbr("blt", (.8, .9, 1), .5, emit=(.70, .84, 1), es=9.)
    rd = random.Random(seed)
    p, q = Vector(p), Vector(q)
    E = K.empty("blt")
    P = [p.lerp(q, i / 9) + Vector((rd.uniform(-.35, .35), 0, rd.uniform(-.1, .1))) * (0 < i < 9) for i in range(10)]
    K.tube("b0", P, r, m, E)
    for i in (3, 5, 6):
        a = P[i]
        K.tube("b1", [a, a + Vector((rd.uniform(.3, .7) * (1 if i % 2 else -1), 0, -.35)), a + Vector((rd.uniform(.6, 1.) * (1 if i % 2 else -1), 0, -.95))], r * .5, m, E)
    return E


def s_storm(S, T):
    """The weather has listened long enough. Goodbye, ice cream."""
    mv = tempest(31)
    V.pines(30, 31, 6., 14.)
    E, W, B, TB = cart()
    z, sc, A = V.ziad((-1.25, .1, 0), .6)
    b = V.burghi()
    BO = bolt((1.6, 9, 8.5), (2.3, 9, .8), 4, .06)

    def anim(t, lt, u):
        k = mv(t, lt, (.12,))
        BO.hide_render = not .10 < lt < .42
        for o in BO.children:
            o.hide_render = BO.hide_render
        q = max(0, lt - .35)
        E.location = (.75 + 2.6 * q ** 1.6, .1 - .3 * q, 1.15 * q ** 1.4)
        E.rotation_euler = (.35 * q, .9 * q, 1.1 * q)
        for P in W:
            P.rotation_euler.y = lt * 12
        B.rotation_euler = (0, .8 * math.sin(lt * 21), 0)
        hands(z, HANG, ((.44, -.40, 1.40, .5, .1), (-.24, -.36, 1.50, .2, .6)), ease(seg(lt, .4, .7)))
        K.face(z, brows=.8, lids=.3, jaw=.45, yaw=.05, pitch=-.05, blink=9)
        sc.rotation_euler = (-.9 + .3 * math.sin(lt * 13), 1.4 + .2 * math.sin(lt * 11), 0)
        place(b, -.45, -.20, .03, .85)
        C.act(t, 0, look=(.8, lerp(0, .8, u)), wide=1., brow=-1., tilt=-.12, arms=(2.1, 2.4), blink=9)
        cam((lerp(-.7, .3, ease(u)), lerp(-4.0, -4.4, u), lerp(.8, 1.2, u)), (.15, 0, lerp(1.25, 1.55, u)), 30, roll=lerp(-.05, .09, u))
        return {}
    return anim


def s_run(S, T):
    """The only light for a day's walk."""
    mv = tempest(32)
    lakehouse((2.9, 8.5, .35), 1.05)
    V.pines(18, 33, 11., 20.)
    z, sc, A = V.ziad((0, 0, 0), PI - .25)
    b = V.burghi()
    BO = bolt((-3.6, 16, 13), (-2.6, 16, 2.4), 7, .09)

    def anim(t, lt, u):
        mv(t, lt, (.55, 1.65))
        on = .53 < lt < .85 or 1.63 < lt < 1.9
        for o in BO.children:
            o.hide_render = not on
        s = lt * 12
        y = lerp(-.6, 2.6, u)
        z.location = (.05, y, .06 * abs(math.sin(s)))
        z.rotation_euler.x = -.14
        A.location, A.rotation_euler.x = z.location, -.14
        hands(z, HANG, ((.55, -.30, 1.55, .5, .1), (-.42, .25 * math.sin(s), 1.05, .1, .4)), 1)
        K.face(z, brows=.5, lids=.1, jaw=T.amp(t, "Z"), yaw=-.35, pitch=0, blink=9)
        sc.rotation_euler = (1.1 + .2 * math.sin(lt * 13), .3, 0)
        place(b, -.85, y - .35, .05 * abs(math.sin(s + 1)), PI - .1)
        C.act(t, 0, look=(0, .2), wide=.8, brow=-1., tilt=.10 * math.sin(s), arms=(2.3, 2.3), blink=9)
        cam((lerp(-1.6, -.5, ease(u)), lerp(-4.3, -2.9, u), lerp(.6, 1.3, u)), (lerp(.6, 1.35, u), 4, lerp(1.7, 1.9, u)), 30, roll=lerp(.08, -.05, u))
        return {}
    return anim
