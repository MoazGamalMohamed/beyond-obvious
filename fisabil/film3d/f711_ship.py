"""FILM 7, scene 11: a ship in the fog. The biggest case of all, three men with beards, and the end of a beautiful costume.

Lines: 0 Z and now the biggest case. who crossed the ocean before Columbus? | 1 B me? | 2 Z the men of the north. the Vikings | 3 B the ones with the horned helmets! | 4 Z their helmets had no horns | 5 B all my fancy dress... a lie! |
6 Z they built a village on the shore of Canada. but... when? | 7 B did they not write the date? | 8 Z they wrote stories. two hundred years later! | 9 B then... we ask the wood!
"""
import math
import random

try:
    import bpy
    import cast as C
    import kit as K
    import norse as N
    import space3 as S3
    import villa as V
    import wood as O
    from f402_crowd import place
    from mathutils import Vector
    from m001_knock import HANG, cam, hands, live
    seg, ease, lerp = K.seg, K.ease, K.lerp
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
FULL = ()
SOURCES = [(2, 2, "National Geographic (2021)"), (4, 4, "History.com"), (6, 6, "National Geographic (2021)"), (8, 8, "National Geographic (2021)")]


def shots(T):
    w = T.w
    return [dict(t0=0, f=live(s_fog)), dict(t0=w(1) - .3, f=live(s_me)), dict(t0=w(2) - .3, f=live(s_north)), dict(t0=w(3) - .3, f=live(s_horns)), dict(t0=w(4) - .3, f=live(s_none)), dict(t0=w(5) - .3, f=live(s_lie)),
            dict(t0=w(6) - .3, f=live(s_village)), dict(t0=w(7) - .3, f=live(s_date)), dict(t0=w(8) - .3, f=live(s_saga)), dict(t0=w(9) - .3, f=live(s_wood))]


def ride(E, x, y, t, k=1., z=0., yaw=0.):
    """A hull on the swell."""
    a, b, c = N.swell(x, y, t), N.swell(x + .9, y, t), N.swell(x - .9, y, t)
    E.location = (x, y, z + k * a)
    E.rotation_euler = (.5 * k * (N.swell(x, y + .4, t) - N.swell(x, y - .4, t)), -.45 * k * (b - c), yaw)


def s_fog(S, T):
    """Two of them in a small boat. Something with teeth goes by behind, without a sound."""
    N.north(.95, sky=(.24, .50, .56))
    SE, FG = N.Sea(), N.Fog(13, 2, (3.2, 14))
    FR = N.Fog(4, 5, (1.6, 2.6), al=.12, z=.2)
    E = N.boat()
    D, sv, row = N.ship(None)
    z, b = O.ziad((0, 0, 0), .5), O.burghi()

    def anim(t, lt, u):
        SE.move(t)
        FG.move(t)
        FR.move(t)
        ride(E, .05, -.10, t)
        y = E.location.z
        ride(D, lerp(-6.2, 4.6, u), 5.2, t, 1., -.05)
        sv(t)
        row(t)
        z.location = (-.55, -.05, y + .04)
        k = ease(seg(lt, .1, .6))
        hands(z, HANG, ((lerp(.36, .46, k), -.34, lerp(1.05, 1.28, k), .1, .8), (-.36, -.32, 1.08, .1, .6)), k)
        K.face(z, brows=.7, lids=.04, jaw=T.amp(t, "Z"), yaw=.35 * math.sin(lt * 1.1), blink=lt - 1.6)
        S3.wear(z)
        place(b, .62, -.05, y + .10, lerp(-.4, -2.6, ease(seg(u, .55, .75))))
        C.act(t, 0, look=(.5 * math.sin(lt * 2), .1), wide=lerp(.5, 1, u), brow=-.5, tilt=.10 * math.sin(lt * 2.2), arms=(1.2, 1.2), blink=lt - 1.2)
        cam((lerp(1.9, -.7, ease(u)), lerp(-4.2, -5.0, u), lerp(.95, 1.5, u)), (.05, .2, lerp(1.10, 1.30, u)), 26, roll=lerp(-.06, .05, u))
        return {}
    return anim


def s_me(S, T):
    """On the bow, one wheel forward, chin up, a kitchen colander for a crown."""
    N.north(1.0, sky=(.86, .52, .38), warm=(1, .60, .30))
    SE, FG = N.Sea(), N.Fog(13, 4, (3, 14))
    E = N.boat()
    b = O.burghi()
    for o in bpy.data.objects["stk"].children_recursive:
        o.hide_render = True
    ad = K.pbr("adb", (.05, .09, .26), .7, bump=.2, bscale=40)                            # an admiral's paper-thin hat
    H = K.empty("ah", (0, 0, .34), bpy.data.objects["b_head"])
    n = 40
    K.mesh("a", [(.46 * math.cos(PI * i / n), s * .16 * math.sin(PI * i / n) ** .7, .02 + .30 * math.sin(PI * i / n) ** 1.3 * (s != 0) + .0) for s in (-1, 1) for i in range(n + 1)] + [(.46 * math.cos(PI * i / n), 0, .40 * math.sin(PI * i / n)) for i in range(n + 1)],
           [(s * (n + 1) + i, s * (n + 1) + i + 1, 2 * (n + 1) + i + 1, 2 * (n + 1) + i) for s in (0, 1) for i in range(n)], ad, H).modifiers.new("t", "SOLIDIFY").thickness = .03
    K.prim("uv_sphere", "a", K.pbr("gol", (1, .66, .22), .22, 1.), H, loc=(0, -.17, .20), scale=(.07, .02, .07))
    TL = K.empty("tl", (0, 0, 0))
    go = K.pbr("gol", (1, .66, .22), .22, 1.)
    for i, (r, x) in enumerate(((.045, 0), (.060, .20), (.078, .40))):
        K.prim("cylinder", "t", go if i != 1 else K.pbr("trs", (.30, .14, .06), .3, coat=.7), TL, loc=(x, 0, 0), rot=(0, PI / 2, 0), radius=r, depth=.22, vertices=36, bevel=.008)

    def anim(t, lt, u):
        SE.move(t)
        FG.move(t)
        ride(E, -.45, -.05, t, 1., 0, .15)
        place(b, .30, -.10, E.location.z + .20, lerp(-.5, .35, ease(seg(lt, .2, .6))))
        C.act(t, T.amp(t, "B"), look=(.2, .1), wide=.4, brow=.9, tilt=-.10, nod=-.12, arms=(1.35, 1.75), blink=lt - .6)
        O.hold(TL, .02, -.15)
        cam((lerp(-1.1, .8, ease(u)), lerp(-3.0, -2.8, u), lerp(.55, .9, u)), (.22, 0, lerp(1.28, 1.36, u)), 28, roll=lerp(.10, -.06, u))
        return {}
    return anim


def s_north(S, T):
    """The fog opens. First the teeth, then the sail, then three beards."""
    N.north(1.0, sky=(.82, .46, .30), warm=(1, .56, .24))
    SE, FG = N.Sea(), N.Fog(9, 6, (6.5, 16))
    FR = N.Fog(6, 9, (-.6, 1.2), al=.17, z=.6)
    D, sv, row = N.ship(None)
    V_ = [O.person("viking%d" % (i + 1), (0, 0, 0), 0, .92) for i in range(3)]

    def anim(t, lt, u):
        SE.move(t)
        FG.move(t)
        for i, (o, x, p) in enumerate(FR.O):
            o.location.x = x + (1 if i % 2 else -1) * 7 * ease(seg(lt, .0, 1.6))
        x = lerp(-3.4, .6, ease(u))
        ride(D, x, 2.3, t, 1., -.05, -.30)
        sv(t)
        row(t)
        c, s = math.cos(-.30), math.sin(-.30)
        for i, F in enumerate(V_):
            dx = (1.35, .62, -.85)[i]
            F.R.location = (x + dx * c, 2.3 + dx * s, D.location.z + .14 - .40 * .0)
            F.R.rotation_euler.z = -.1 + .15 * math.sin(lt + i)
            g = math.sin(lt * 3 + i * 1.4)
            F.pose(t, look=(.2, .1), wide=.4, brow=-.4, tilt=.06 * g, a=(.42, -.24, .80 + .5 * max(0, g) * (i == 1)), b=(-.40, -.22, .76 + .45 * max(0, -g) * (i == 0)), blink=lt - 1 - .4 * i)
        cam((lerp(3.4, 1.0, ease(u)), lerp(-3.0, -4.4, u), lerp(.8, 1.7, u)), (lerp(.9, .5, u), 1.6, lerp(1.75, 1.55, u)), 25, roll=lerp(.09, -.04, u))
        return {}
    return anim


def bare():
    for o in bpy.data.objects["stk"].children_recursive:
        o.hide_render = True


def s_horns(S, T):
    """He has been waiting for this. It has horns, and the horns have opinions."""
    N.north(1.0, sky=(.52, .36, .66), warm=(1, .60, .50))
    SE, FG = N.Sea(), N.Fog(12, 8, (3.5, 14))
    E = N.boat()
    b = O.burghi()
    bare()
    hd = bpy.data.objects["b_head"]
    H = N.helmet(hd, (.80, .46, .16), 1.04)
    H.location = (0, .02, .27)
    HR, Q = N.horns(H, 1.75, -.02)
    fr = K.pbr("fur", (.34, .22, .12), 1., bump=1., bscale=26)
    V.lathe("fr", [(.14, .10), (.30, .05), (.33, -.02), (.27, -.08), (.14, -.03)], fr, bpy.data.objects["b_body"], n=50, wave=.08).location = (0, 0, .22)
    AX = K.empty("ax", (0, 0, 0))
    K.prim("cylinder", "a", K.pbr("axw", (.62, .34, .12), .6), AX, loc=(0, 0, .12), radius=.022, depth=.62, vertices=20)
    K.mesh("a", [(.02, 0, .30), (.24, 0, .42), (.28, 0, .26), (.22, 0, .10), (.02, 0, .20)], [(0, 1, 2, 3, 4)], K.pbr("rls", (.75, .76, .80), .18, 1.), AX, smooth=False).modifiers.new("t", "SOLIDIFY").thickness = .03

    def anim(t, lt, u):
        SE.move(t)
        FG.move(t)
        ride(E, .0, -.05, t)
        s = math.sin(lt * 8)
        place(b, .0, -.10, E.location.z + .12 + .07 * abs(s), .22 * math.sin(lt * 4))
        C.act(t, T.amp(t, "B"), look=(0, .1), wide=.9, brow=-.9, tilt=.16 * math.sin(lt * 4), arms=(2.4 + .15 * s, 1.5), blink=lt - 1.1)
        O.hold(AX, .05, .3)
        for q, h in zip((-1, 1), Q):
            h.rotation_euler.y = q * .10 * math.sin(lt * 9)
        cam((lerp(1.0, -.7, ease(u)), lerp(-2.9, -3.3, u), lerp(.6, 1.1, u)), (0, 0, lerp(1.38, 1.44, u)), 28, roll=lerp(-.11, .06, u))
        return {}
    return anim


def s_none(S, T):
    """Ziad knocks on the evidence. The evidence is smooth, bare and rather proud."""
    N.north(1.0, sky=(.22, .60, .66))
    SE, FG = N.Sea(), N.Fog(12, 11, (4.5, 15))
    D, sv, row = N.ship(None)
    F = O.person("viking2", (0, 0, 0), 0, 1.12)
    z = O.ziad((0, 0, 0), .45)
    G = O.person("viking1", (0, 0, 0), 0, 1.02)

    def anim(t, lt, u):
        SE.move(t)
        FG.move(t)
        ride(D, -.4, .75, t, .6, -.05)
        sv(t)
        row(t, 0)
        y = D.location.z + .12
        z.location = (-.62, .62, y)
        F.R.location, F.R.rotation_euler.z = (.50, .60, y), -.25
        G.R.location, G.R.rotation_euler.z = (1.42, .75, y), -.35
        kn = max(0, math.sin(lt * 9)) * (.5 < lt < 1.5)
        F.pose(t, look=(-.3, .8), wide=.7, brow=.5, nod=-.06 - .05 * kn, a=(.34, -.40, .62), b=(-.10, -.36, 1.05), blink=lt - .4)
        G.pose(t, look=(-.8, .1), wide=.6, brow=.9, tilt=-.10, a=(.12, -.32, 1.06), b=(-.36, -.30, .70), blink=lt - 1.2)
        k = ease(seg(lt, .1, .45))
        hands(z, HANG, ((lerp(.36, .66, k), -.30 - .02 * kn, lerp(1.05, 1.60 - .08 * kn, k), .1, .5), (-.36, -.32, 1.08, .1, .6)), k)
        K.face(z, brows=.6, lids=.06, jaw=T.amp(t, "Z"), yaw=lerp(.35, -.1, ease(seg(lt, 1.2, 1.7))), blink=lt - 1.)
        S3.wear(z)
        cam((lerp(-1.4, .6, ease(u)), lerp(-3.2, -3.5, u), lerp(1.3, 1.6, u)), (.30, .3, lerp(1.32, 1.36, u)), 27, roll=lerp(.07, -.05, u))
        return {}
    return anim


def s_lie(S, T):
    """A wardrobe of lies: every one of them with horns. They come off one after another."""
    K.world((.30, .10, .12), .9)
    K.light("AREA", (-3.4, -3.4, 3.2), 170, (1, .76, .50), 1.1, (0, 0, 1))
    K.light("AREA", (3.4, -2.4, 2.8), 90, (.40, .70, 1), 1.4, (0, 0, 1))
    K.light("AREA", (0, 3, 4), 170, (1, .45, .30), 1.6, (0, 0, 1))
    n, m = 160, 2
    cu = K.pbr("crt7", (.46, .04, .05), .85, bump=.1, bscale=40, sss=.05)
    K.mesh("cu", [(lerp(-6, 6, i / n), 1.6 + .13 * math.sin(i * .9), 4. * j) for j in range(m) for i in range(n + 1)], [(i, i + 1, n + 2 + i, n + 1 + i) for i in range(n)], cu)
    K.prim("cube", "fl", K.pbr("dfl", (.30, .13, .05), .4, bump=.25, bscale=6, coat=.3), None, loc=(0, 0, -.05), scale=(7, 5, .05), size=2)
    wd = K.pbr("bnc", (.42, .17, .06), .45, bump=.35, bscale=7, coat=.3)
    HS = []
    pal = ((.80, .46, .16), (.36, .38, .42), (.90, .30, .55), (.20, .55, .75), (.95, .72, .15), (.40, .70, .30))
    for i in range(6):
        x = -2.0 + .80 * i
        y = .85 - .12 * abs(i - 2.5)
        zt = .92 + .34 * (i % 2)
        K.prim("cylinder", "ps", wd, None, loc=(x, y, zt / 2), radius=.035, depth=zt, vertices=24)
        K.prim("cylinder", "ps", wd, None, loc=(x, y, .02), radius=.20, depth=.04, vertices=40, bevel=.01)
        K.prim("ico_sphere", "ps", K.pbr("mnq", (.86, .72, .56), .7), None, loc=(x, y, zt + .14), scale=(1, .95, 1.15), subdivisions=4, radius=.20)
        h = N.helmet(None, pal[i], .86)
        h.location = (x, y, zt + .20)
        R, Q = N.horns(h, (1., 1.5, .8, 1.9, 1.2, 1.5)[i], -.02)
        HS.append((h, Q, i, Vector((x, y, zt + .20))))
    b = O.burghi()
    bare()
    H = N.helmet(bpy.data.objects["b_head"], (.80, .46, .16), 1.04)
    H.location = (0, .02, .27)
    R, QB = N.horns(H, 1.75, -.02)

    def anim(t, lt, u):
        a = T.we(5) - T.w(5) - .1
        for h, Q, i, p in HS:
            for q, o in zip((-1, 1), Q):
                g = max(0, lt - .45 - .17 * i - .08 * (q > 0))
                o.location = (q * .22 + q * .7 * min(g, .8), -.5 * min(g, .8), .08 + 1.6 * g - 4.9 * g * g if g < .75 else -p.z)
                o.rotation_euler = (g * 5 * (g < .75), q * g * 4 * (g < .75), 0)
        for q, o in zip((-1, 1), QB):
            g = seg(lt, a - .25, a + .35)
            o.rotation_euler.y = q * 1.35 * ease(g)
            o.location.z = .08 - .06 * g
        k = ease(seg(lt, .3, .8))
        place(b, .05, -.45, 0, .5 * math.sin(lt * 1.7) * (1 - k))
        C.act(t, T.amp(t, "B"), look=(.4 * math.sin(lt * 3), .1), wide=lerp(1, .3, k), brow=lerp(.2, 1, k), tilt=.12 * math.sin(lt * 2.4), nod=lerp(-.04, .10, k), arms=(lerp(1.2, 2.3, k), lerp(1.2, 2.3, k)), blink=lt - 1.7)
        cam((lerp(-1.6, .6, ease(u)), lerp(-3.9, -3.6, u), lerp(1.0, 1.5, u)), (0, 0, lerp(1.20, 1.24, u)), 27, roll=lerp(-.07, .06, u))
        return {}
    return anim


def s_village(S, T):
    """Grass roofs, a green shore, a ship asleep on the sand. Everything is there except the date."""
    N.north(1.05, sky=(.26, .60, .78))
    h = N.shore(3.)
    SE = N.Sea(y0=3.5, y1=26, k=.6)
    SE.o.location.z = -.75
    FG = N.Fog(10, 14, (8, 18), al=.13, z=.4)
    for x, y, r, s, i in ((1.25, 1.35, -.25, .80, 1), (3.6, 2.4, -.5, .85, 2), (-3.0, 2.9, .35, .80, 3)):
        N.turf((x, y, h(x, y) - .03), r, s, i)
    D, sv, row = N.ship(None, True, 0)
    D.location, D.rotation_euler, D.scale = (-.9, 7.4, -.45), (.06, 0, .25), (.9,) * 3
    q = random.Random(3)
    sm = K.pbr("smk", (.90, .90, .92), 1., alpha=.30, sss=.4)
    SM = [(K.prim("ico_sphere", "sm", sm, None, subdivisions=3, radius=.16), i / 10) for i in range(10)]
    z, b = O.ziad((-1.05, -.25, h(-1.05, -.25)), .5), O.burghi()
    e = T.w(6, len(T.lines[6]["words"]) - 1) - T.w(6)
    F = O.person("viking3", (2.35, .15, 0), -.35, .95)
    HM = K.empty("hm2", (0, 0, 0))
    K.prim("cylinder", "h", K.pbr("axw", (.62, .34, .12), .6), HM, radius=.022, depth=.42, vertices=20)
    K.prim("cube", "h", K.pbr("rls", (.55, .56, .60), .25, 1.), HM, loc=(0, 0, .20), scale=(.10, .045, .05), size=2, bevel=.01)

    def anim(t, lt, u):
        SE.move(t)
        FG.move(t)
        sv(t * .5)
        for o, p in SM:
            k = (lt * .22 + p) % 1
            o.location = (1.25 + .5 * k * k + .06 * math.sin(k * 9), 1.35, 1.0 + 1.9 * k)
            o.scale = (.4 + 1.6 * k,) * 3
            o.hide_render = k > .9
        k = ease(seg(lt, .1, .5))
        s = ease(seg(lt, e - .2, e + .1))                                                # "when?": both palms up
        hands(z, HANG, ((lerp(.36, .52, k), -.36, lerp(1.05, lerp(1.34, 1.16, s), k), .1, lerp(.8, 1, s)), (lerp(-.36, -.52, s), -.36, lerp(1.08, 1.16, s), .1, 1.)), k)
        K.face(z, brows=lerp(.4, 1, s), lids=.04, jaw=T.amp(t, "Z"), yaw=lerp(.35, .0, s), blink=lt - 1.7)
        S3.wear(z)
        g = max(0, math.sin(lt * 6))
        F.pose(t, look=(-.2, -.4), wide=.3, brow=-.2, nod=.08, a=(.10, -.42, .72 + .40 * g), b=(-.26, -.36, .62), blink=lt - 1.)
        bpy.context.view_layer.update()
        HM.location, HM.rotation_euler = F.R.matrix_world @ Vector((.10, -.48, .84 + .40 * g)), (.9 - .9 * g, 0, 0)
        place(b, .22, -.40, h(.2, -.4), lerp(-.8, .3, ease(u)))
        C.act(t, 0, look=(.5, .2), wide=.7, brow=.5, tilt=.08, arms=(1.1, 1.1), blink=lt - 2.)
        cam((lerp(2.4, -.4, ease(u)), lerp(-3.9, -5.4, ease(u)), lerp(2.6, 1.7, u)), (lerp(.6, .35, u), .3, lerp(1.0, 1.25, u)), 26, roll=lerp(-.06, .04, u))
        return {}
    return anim


def s_date(S, T):
    """He has lifted a whole house by the edge to look for it underneath. The owner is still holding his porridge."""
    N.north(1.05, sky=(.80, .62, .34), warm=(1, .66, .30))
    h = N.shore(5.)
    SE = N.Sea(y0=4.5, y1=26, k=.6)
    SE.o.location.z = -.75
    FG = N.Fog(9, 15, (8, 18), al=.13, z=.4)
    H = N.turf((1.0, .95, 0), 0, .92, 4)
    K.prim("cube", "ht", K.pbr("tfs", (.16, .09, .04), 1., bump=.9, bscale=12), None, loc=(1.0, .95, .005), scale=(1.32, .84, .012), size=2, bevel=.01)
    F = O.person("viking1", (1.75, .20, 0), -.3, .92)
    BW = K.empty("bw", (0, 0, 0))
    V.lathe("b", [(.07, 0), (.08, .01), (.15, .08), (.165, .12), (.155, .12), (.07, .03), (0, .03)], K.pbr("axw", (.62, .34, .12), .6), BW, n=50)
    K.prim("cylinder", "b", K.pbr("prr", (.92, .82, .60), .6), BW, loc=(0, 0, .10), radius=.150, depth=.01, vertices=40)
    b = O.burghi()

    def anim(t, lt, u):
        SE.move(t)
        FG.move(t)
        a = ease(seg(lt, .05, .6)) * .50 + .02 * math.sin(lt * 15)
        px = 1.0 + 1.42 * .92
        H.rotation_euler.y = a
        H.location = (px - 1.42 * .92 * math.cos(a), .95, 1.42 * .92 * math.sin(a))
        place(b, -.62, -.0, 0, lerp(.9, .5, u))
        C.act(t, T.amp(t, "B"), look=(.6, lerp(-.7, .3, ease(seg(lt, .8, 1.2)))), wide=.9, brow=-.5, tilt=.14 + .03 * math.sin(lt * 15), nod=.05, arms=(2.0, 1.2), blink=lt - 1.)
        F.pose(t, look=(-.8, .0), wide=1, brow=.9, yaw=-.45, a=(.12, -.36, .82), b=(-.12, -.36, .82), blink=9)
        bpy.context.view_layer.update()
        BW.location = F.R.matrix_world @ Vector((0, -.42, .82))
        cam((lerp(-1.4, .6, ease(u)), lerp(-3.6, -3.9, u), lerp(.8, 1.4, u)), (.45, .1, lerp(1.02, 1.08, u)), 27, roll=lerp(.09, -.05, u))
        return {}
    return anim


def s_saga(S, T):
    """The story is told at the fire, two centuries late. In the smoke, the ship gets bigger with every winter."""
    K.world((.020, .040, .085), 1.1)
    K.light("AREA", (-3.4, -3.4, 3.0), 70, (1, .66, .36), 1.1, (0, 0, 1))
    K.light("AREA", (3.4, -2.6, 2.8), 60, (.35, .60, 1), 1.4, (0, 0, 1))
    K.light("AREA", (0, 5, 5), 130, (.25, .60, .85), 2., (0, 0, 1))
    h = O.ground(21., 4., col=(.05, .11, .06), col2=(.08, .16, .06), amp=.8)
    burn = N.fire((.55, .15, 0), .95, 95)
    F = O.person("viking2", (1.75, .45, 0), -.5, 1.0)
    G = O.person("viking3", (1.18, 1.55, 0), -.2, .95)
    z = O.ziad((-1.0, -.05, 0), .5)
    b = O.burghi()
    D, sv, row = N.ship(None, True, 0, False)
    gl = K.pbr("sgl", (1, .50, .14), .6, emit=(1, .30, .04), es=.6, alpha=.75)
    for o in D.children_recursive:
        if o.type in ("MESH", "CURVE"):
            for s in o.material_slots:
                s.material = gl
    dg = K.pbr("dgf", (1, .62, .20), .4, emit=(1, .46, .10), es=1.5)
    DG = K.empty("dg", (0, 0, 0))
    V.digits("200", dg, .80, .03, .008, DG, (0, 0, 0))
    q = random.Random(9)
    SP = [(K.prim("ico_sphere", "sp", dg, None, subdivisions=2, radius=q.uniform(.008, .022)), [q.random() for _ in range(4)]) for _ in range(70)]
    n = len(T.lines[8]["words"])
    a = T.w(8, min(2, n - 1)) - T.w(8)

    def anim(t, lt, u):
        burn(t)
        sv(t)
        k = ease(seg(lt, .15, 1.1))
        D.scale = (max(.001, .30 * k * (1 + .5 * u)),) * 3
        D.location = (.55 + .10 * math.sin(lt), .30, lerp(.9, 1.80, k) + .05 * math.sin(lt * 1.7))
        D.rotation_euler = (0, .10 * math.sin(lt * 1.7), .25 * math.sin(lt * .8) + .15)
        g = ease(seg(lt, a, a + .4))
        DG.scale = (max(.001, g),) * 3
        DG.location = (.55, -.05, 1.12 + .12 * g + .03 * math.sin(lt * 2))
        for o, r in SP:
            p = (lt * (.35 + .3 * r[0]) + r[1]) % 1
            o.location = (.55 + (.15 + .7 * p) * math.sin(r[2] * 6.3 + 4 * p), .15 + .3 * math.cos(r[2] * 6.3), .3 + 3.0 * p)
            o.scale = (1.2 * (1 - p) + .05,) * 3
        s = math.sin(lt * 3.4)
        F.pose(t, look=(-.4, .5), wide=.9, brow=.7, tilt=.08 * s, a=(.55 + .06 * s, -.34, 1.28 + .10 * s), b=(-.55 - .06 * s, -.34, 1.28 - .10 * s), blink=lt - 1.1)
        F.mouth.scale = (.05, .02, .015 + .03 * abs(math.sin(lt * 9)))
        G.pose(t, look=(.1, .6), wide=1, brow=.6, a=(.10, -.34, .60), b=(-.10, -.34, .60), blink=lt - 1.6)
        kk = ease(seg(lt, .1, .4))
        hands(z, HANG, ((lerp(.36, .50, kk), -.34, lerp(1.05, 1.30, kk), .1, .8), (-.36, -.32, 1.08, .1, .6)), kk)
        K.face(z, brows=.5, lids=.05, jaw=T.amp(t, "Z"), yaw=lerp(.1, .4, .5 + .5 * math.sin(lt * 1.3)), blink=lt - 1.4)
        S3.wear(z)
        place(b, -1.85, .25, 0, .5)
        C.act(t, 0, look=(.5, .6), wide=1, brow=.4, nod=-.06, arms=(1.1, 1.1), blink=lt - 1.9)
        cam((lerp(-1.7, .6, ease(u)), lerp(-4.2, -4.7, u), lerp(1.1, 1.7, u)), (.20, .1, lerp(1.36, 1.44, u)), 26.5, roll=lerp(-.06, .05, u))
        return {}
    return anim


def s_wood(S, T):
    """On the sand lies a log that saw everything. He sits down opposite it, like a lawyer."""
    N.north(1.0, sky=(.88, .48, .40), warm=(1, .56, .26))
    h = N.shore(7., (.46, .34, .18), .2)
    SE = N.Sea(y0=2.5, y1=26, k=.7)
    SE.o.location.z = -.55
    FG = N.Fog(9, 18, (8, 18), al=.13, z=.4)
    LG = K.empty("lg", (.80, .15, .36))
    LG.rotation_euler = (0, 0, -.35)
    n, m = 60, 40
    bk = O.bark("cdb", (.26, .085, .045), (.40, .15, .07), 3.)
    K.mesh("l", [(.38 * (1 + .05 * K.fbm(2 * math.cos(6.283 * i / n), 2 * math.sin(6.283 * i / n), j * .3, 3)) * math.cos(6.283 * i / n), 2.6 * j / m, .38 * (1 + .05 * K.fbm(2 * math.cos(6.283 * i / n), 2 * math.sin(6.283 * i / n), j * .3, 3)) * math.sin(6.283 * i / n)) for j in range(m + 1) for i in range(n)],
           [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for j in range(m) for i in range(n)], bk, LG)
    E, mr = O.slab(LG, .39, .05, 12, 33., (0, -.02, 0), (PI / 2, 0, 0), wob=.05)
    from f705_chain import Eyes
    y = Eyes(LG, (0, -.10, .12), .105, 1.15, (.42, .22, .09))
    mo = K.prim("uv_sphere", "mo", K.pbr("gmo", (.22, .01, .015), .4), LG, loc=(0, -.055, -.15), scale=(.09, .02, .02))
    b = O.burghi()
    MC = K.empty("mc", (0, 0, 0))
    O.glass(MC, .13)

    def anim(t, lt, u):
        SE.move(t)
        FG.move(t)
        k = ease(seg(lt, .7, 1.1))
        y.look(lerp(0, -.7, k), .3 * k, 1 - k)
        mo.scale = (.09, .02, .015 + .03 * k * abs(math.sin(lt * 4)))
        place(b, -.52, -.25, .04 * abs(math.sin(lt * 6)), .62)
        C.act(t, T.amp(t, "B"), look=(.5, -.5), wide=.7, brow=.7, tilt=.12, nod=.08, arms=(1.3, 1.9), blink=lt - .8)
        O.hold(MC, .04, .8, 1)
        cam((lerp(1.0, -.5, ease(u)), lerp(-3.1, -3.4, u), lerp(1.6, 1.1, u)), (.12, 0, lerp(.98, 1.02, u)), 27, roll=lerp(.08, -.05, u))
        return {}
    return anim
