"""FILM 5, scene 6: the mountain that slept.

Lines: 0 Z far away from here, in Indonesia, the mountain was asleep | 1 B does it snore | 2 Z sometimes, and nobody pays attention | 3 Z its name is Tambora, people grow rice at its feet | 4 B it looks nice |
5 Z it was higher than four thousand metres | 6 B was? and now? | 7 Z because the mountain woke up | 8 B did it drink its coffee | 9 Z it drank something much hotter
"""
import math
import random

try:
    import bpy
    import cast as C
    import court as Q
    import kit as K
    import sea5 as Z5
    import tambora as TB
    import villa as V
    from f402_crowd import place
    from f409_hit import vapour
    from f415_snow import birds
    from mathutils import Vector
    from m001_knock import HANG, UP, cam, hands, live
    seg, ease, lerp = K.seg, K.ease, K.lerp
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
FULL = ("s_arrive", "s_eye")
SOURCES = [(3, 3, "Smithsonian"), (5, 5, "Smithsonian")]


def shots(T):
    w = T.w
    return [dict(t0=0, f=live(s_arrive)), dict(t0=w(1) - .3, f=live(s_snore)), dict(t0=w(2) - .3, f=live(s_buffalo)), dict(t0=w(3) - .3, f=live(s_rice)), dict(t0=w(4) - .3, f=live(s_nice)),
            dict(t0=w(5) - .3, f=live(s_high)), dict(t0=w(6) - .3, f=live(s_missing)), dict(t0=w(7) - .3, f=live(s_eye)), dict(t0=w(8) - .3, f=live(s_cup)), dict(t0=w(9) - .3, f=live(s_straw))]


def sky(k=1.):
    return Q.dusk(top=(.02 * k, .16 * k, .42 * k), mid=(.18 * k, .48 * k, .62 * k), low=(1. * k, .66 * k, .40 * k), sun=None, k=.95)


def puffs(n, name="stm", col=(1, .97, .94), k=.5):
    return [(K.prim("ico_sphere", "pu", vapour(name, col, k), None, subdivisions=4, radius=1.), i / n) for i in range(n)]


def boat(s=1., par=None):
    """An outrigger with a striped sail."""
    E = K.empty("boa", (0, 0, 0), par)
    E.scale = (s,) * 3
    wd = K.pbr("hwo", (.36, .17, .06), .75, bump=.6, bscale=8)
    K.prim("uv_sphere", "o0", wd, E, scale=(.75, .13, .12), segments=50, ring_count=24)
    for q in (-1, 1):
        K.tube("o1", [(-.5, q * .42, .0), (0, q * .44, -.02), (.5, q * .42, .03)], .022, wd, E)
        for x in (-.28, .28):
            K.tube("o2", [(x, 0, .10), (x, q * .25, .14), (x, q * .43, .0)], .014, wd, E)
    K.prim("cylinder", "o3", wd, E, loc=(0, 0, .55), radius=.016, depth=1.1, vertices=12)
    a, b = K.pbr("sl1", (.95, .30, .05), .8, sss=.25), K.pbr("sl2", (.98, .84, .50), .8, sss=.25)
    n = 8
    for i in range(n):
        x0, x1 = -.05 + .72 * i / n, -.05 + .72 * (i + 1) / n
        zt = lambda x: 1.08 - 1.05 * (x + .05) ** 1.3
        bl = lambda x: .10 * math.sin(PI * (x + .05) / .75)
        K.mesh("o4", [(x0, bl(x0), .18), (x1, bl(x1), .18), (x1, bl(x1), max(.18, zt(x1))), (x0, bl(x0), zt(x0))], [(0, 1, 2, 3)], a if i % 2 else b, E, smooth=False)
    return E


def s_arrive(S, T):
    """Straight out of the shadow play: a flight over a warm sea, and there it is, enormous and breathing."""
    sky()
    TB.sea((.0, .34, .36))
    TB.island()
    TB.day((-6, -7, 6), 2.2, (0, 0, 1))
    r = random.Random(2)
    CL = [(K.prim("ico_sphere", "cl", vapour("cl6", (1, .93, .88), .60), None, subdivisions=4, radius=1.), r.uniform(-5, 5), r.uniform(-2, 5), r.uniform(.35, .8)) for _ in range(13)]
    BO = [(boat(.34), x, y) for x, y in ((-1.6, -7.0), (2.2, -7.6), (.6, -9.6))]
    PU = puffs(16)
    B = birds(9, 5, .5)

    def anim(t, lt, u):
        for o, x, y, s in CL:
            o.location, o.scale = (x + .12 * lt, y, 1.55 + .8 * s), (1.0 * s, .62 * s, .24 * s)
        for i, (E, x, y) in enumerate(BO):
            E.location, E.rotation_euler = (x + .12 * lt, y, .03 + .015 * math.sin(lt * 3 + i)), (.08 * math.sin(lt * 2 + i), .04 * math.sin(lt * 2.6), .35 + i)
        for o, p in PU:
            q = (lt * .28 + p) % 1
            o.location = (.35 * q + .22 * q * math.sin(p * 43), .15 * q * math.cos(p * 29), 3.0 + 1.1 * q)
            o.scale = ((.10 + .34 * q) * (1 - q) ** .5 + 1e-4,) * 3
        cam((lerp(-3.2, 1.0, ease(u)), lerp(-13.5, -8.8, ease(u)), lerp(.55, 2.3, ease(u))), (lerp(.4, 0, u), 0, lerp(1.6, 1.75, u)), 28, roll=lerp(-.12, .05, u))
        return {}
    return anim


def s_snore(S, T):
    """A doctor's visit: he puts his ear to the ground. The ground goes up and down."""
    sky()
    g = K.terrain("gd", TB.painted("gdm"), (14, 12), 150, lambda x, y: 1.0 * math.exp(-((x - .9) ** 2 + (y - .4) ** 2) / 1.6) + .06 * K.fbm(x, y, 2, 4))
    TB.paint(g, lambda c, n: TB.mix(TB.mix(TB.GREEN, TB.LIME, .5 + K.fbm(c.x * 2, c.y * 2, 0, 3)), TB.ROCK, seg(c.z, .75, 1.0)))
    K.prim("cylinder", "hl", K.pbr("dkc", (.02, .015, .015), .9), None, loc=(.9, .4, .97), radius=.11, depth=.12, vertices=40)
    for i in range(8):
        a = i * 2.4
        TB.palm((-1.2 + 4.4 * math.cos(a), 4.5 + 1.4 * math.sin(a), 0), 1.2, seed=i)
    TB.day(k=1.)
    b = V.burghi(False)
    ZZ = []
    for i in range(4):                                    # the snore: rings, larger and larger
        ZZ.append((K.prim("torus", "zr", vapour("zr", (1, .98, .95), .9), None, major_radius=1., minor_radius=.26, major_segments=60), i / 4))

    def anim(t, lt, u):
        s = math.sin(lt * 2.6)
        g.scale.z = 1 + .07 * s
        place(b, -.46, -.10, .15 + .03 * s, .25)
        C.act(t, T.amp(t, "B"), look=(.8, -.2), wide=.4, brow=-.4, nod=.10, tilt=-.42, arms=(.5, 1.6), blink=lt - .7)
        for o, p in ZZ:
            q = (lt * .42 + p) % 1
            o.location = (.9 + .12 * math.sin(q * 6), .4, 1.05 + 1.25 * q)
            k = (.08 + .22 * q) * min(1, 6 * (1 - q)) + 1e-4
            o.scale = (k, k, k * .8)
        cam((lerp(-1.1, .4, ease(u)), lerp(-2.7, -3.1, u), lerp(.6, 1.1, u)), (.20, 0, lerp(1.0, 1.18, u)), 29, roll=lerp(-.10, .05, u))
        return {}
    return anim


def buffalo(loc, rot=0., s=1.):
    """A water buffalo who has seen everything."""
    E = K.empty("buf", loc)
    E.rotation_euler.z, E.scale = rot, (s,) * 3
    hd = K.pbr("bfh", (.10, .085, .09), .75, bump=.6, bscale=22, col2=(.16, .13, .13), cscale=3)
    K.prim("ico_sphere", "b0", hd, E, loc=(0, .35, .72), scale=(.36, .68, .36), subdivisions=5)
    K.prim("ico_sphere", "b0", hd, E, loc=(0, -.05, .82), scale=(.30, .38, .32), subdivisions=5)
    for x in (-.20, .20):
        for y in (-.10, .78):
            K.tube("b1", [(x, y, .60), (x * 1.05, y - .02, .30), (x * 1.05, y, 0)], .085, hd, E, taper=(1.3, .9, .95))
    H = K.empty("bh", (0, -.38, .90), E)
    K.prim("ico_sphere", "b2", hd, H, loc=(0, -.10, .02), scale=(.19, .24, .20), subdivisions=5)
    K.prim("ico_sphere", "b3", K.pbr("bfm", (.24, .17, .16), .6), H, loc=(0, -.33, -.08), scale=(.145, .13, .115), subdivisions=5)
    for q in (-1, 1):
        K.tube("b4", [(q * .10, -.02, .15), (q * .36, .05, .20), (q * .56, .12, .36), (q * .50, .14, .54)], .050, K.pbr("bfo", (.42, .36, .28), .5, coat=.3), H, taper=(1.2, 1, .7, .15))
        K.prim("ico_sphere", "b5", hd, H, loc=(q * .27, .03, .02), rot=(0, q * .5, 0), scale=(.13, .03, .06), subdivisions=4)
        K.prim("ico_sphere", "b6", K.pbr("5k", (.01, .01, .02), .04, coat=1.), H, loc=(q * .05, -.455, -.06), scale=(.018, .008, .014), subdivisions=3)
    e = Z5.eyes(H, .052, .095, -.255, .10)
    JW = K.prim("ico_sphere", "b7", K.pbr("bfm", (.24, .17, .16), .6), H, loc=(0, -.29, -.19), scale=(.11, .11, .05), subdivisions=4)
    return E, H, JW, e


def s_buffalo(S, T):
    """Behind him the mountain blows a ring. He goes on eating."""
    sky()
    o, h = TB.island(3.6, 3.4, 9.0, (26, 26), 200)
    o.location = (1.6, 11, -.25)
    g = K.terrain("gd", TB.painted("gdm"), (12, 9), 90, lambda x, y: .05 * K.fbm(x, y, 2, 4))
    TB.paint(g, lambda c, n: TB.mix(TB.GREEN, TB.LIME, .5 + K.fbm(c.x * 2, c.y * 2, 0, 3)))
    TB.rice(((-3, 3), (-.9, 3), 0), 420, 3, .13)
    E, H, J, e = buffalo((-.30, .1, 0), .75, 1.05)
    ZZ = [(K.prim("torus", "zr", vapour("zr", (1, .98, .95), .9), None, major_radius=1., minor_radius=.26, major_segments=60), i / 3) for i in range(3)]
    TB.day(k=1., tgt=(0, 0, .8))
    K.light("AREA", (-4, 2, 7), 650, (1, .88, .7), 2, (1.6, 11, 1.5))
    tf = K.pbr("ric", (.10, .38, .010), .5, sss=.15, col2=(.24, .46, .02), cscale=2)
    TF = K.empty("tf", (0, -.46, -.15), H)
    for i in range(7):
        K.tube("t", [(0, 0, 0), (-.07 + .025 * i, -.05, -.04), (-.13 + .043 * i, -.07, -.14 - .01 * (i % 3))], .008, tf, TF)

    def anim(t, lt, u):
        c = math.sin(lt * 7)
        J.location.x, J.location.z = .03 * c, -.19 - .02 * abs(c)
        TF.rotation_euler = (0, .25 * c, 0)
        H.rotation_euler = (.10 + .03 * math.sin(lt * 2), .05 * math.sin(lt * 1.4), .10 * math.sin(lt * .9))
        Z5.look(e, .1, -.1, .052, 0 if .9 < lt < 1.05 or 1.9 < lt < 2.02 else 9)
        for x in e:
            x[0].scale.z *= .55
        for k, p in ZZ:
            q = (lt * .33 + p) % 1
            k.location = (1.6 + .5 * q, 11, 3.2 + 1.7 * q)
            s = (.16 + .42 * q) * min(1, 5 * (1 - q)) + 1e-4
            k.scale = (s, s, s * .8)
        cam((lerp(-1.5, -.3, ease(u)), lerp(-2.9, -3.3, u), lerp(.65, 1.0, u)), (lerp(.0, .22, u), 0, lerp(1.02, 1.18, u)), 28, roll=lerp(.09, -.04, u))
        return {}
    return anim


def terraces(n=9, seed=2):
    """Rice steps: bent pools that hold the sky."""
    rim = K.pbr("trm", (.055, .20, .012), .9, bump=.6, bscale=12, col2=(.15, .085, .025), cscale=2)
    wt = K.pbr("trw", (.05, .26, .30), .04, coat=1., bump=.10, bscale=4)
    R = []
    for i in range(n):
        y0, z = -1.6 + 1.05 * i, .17 * i
        N, v = 90, []
        for j in range(N + 1):
            x = lerp(-7, 7, j / N)
            y = y0 + .42 * math.sin(x * .75 + i * .55) + .16 * math.sin(x * 1.9 + i)
            v += [(x, y, z - .5), (x, y, z + .05), (x, y + .10, z + .05), (x, y + .12, z - .03), (x, y + 1.9, z - .03)]
            if j % 2 == 0:
                R.append((x, y, z))
        K.mesh("tr", v, [(5 * j + e, 5 * j + 5 + e, 5 * j + 6 + e, 5 * j + 1 + e) for j in range(N) for e in range(3)], rim)
        K.mesh("tw", v, [(5 * j + 3, 5 * j + 8, 5 * j + 9, 5 * j + 4) for j in range(N)], wt)

    def edge(x, i):
        return -1.6 + 1.05 * i + .42 * math.sin(x * .75 + i * .55) + .16 * math.sin(x * 1.9 + i), .17 * i
    return edge


def s_rice(S, T):
    """At its feet: steps of water, green fire in rows, songs."""
    sky()
    e = terraces()
    o, h = TB.island(4.2, 4.0, 9.0, (26, 26), 200, 1.)
    o.location = (-1.2, 15.5, .5)

    def rows(r, n):
        out = []
        for i in range(8):
            for k in range(3):
                x = -5 + r.uniform(0, .1)
                while x < 5:
                    y, z = e(x, i)
                    out.append((x, y + .30 + .24 * k, z - .03))
                    x += .26
        return out
    RI = TB.rice(rows, 0, 3, .20)
    F = []
    for i, (x, c) in enumerate(((-1.35, (.70, .10, .05)), (.35, (.06, .20, .55)), (1.75, (.85, .45, .05)), (-2.7, (.40, .06, .35)), (2.9, (.05, .35, .30)), (-.5, (.80, .15, .30)))):
        k = (1, 1, 2, 3, 4, 4)[i]
        y, z = e(x, k)
        F.append((TB.Farmer((x, y + .55, z - .05), (-.4, .3, .5, 0, -.3, .2)[i], c, .82), i))
    for i, (x, k) in enumerate(((-4.0, 3), (4.3, 2), (3.7, 5), (-3.2, 6), (.9, 7))):
        y, z = e(x, k)
        TB.palm((x, y + .05, z), 1.1, seed=i + 3)
    y, z = e(-1.9, 5)
    TB.hut((-1.9, y + .6, z), 1., .4)
    y, z = e(1.6, 6)
    TB.hut((1.6, y + .6, z), 1., -.4)
    TB.day((-4, -4, 6), 1.5, (0, 2, 1))
    K.light("AREA", (-6, 4, 9), 800, (1, .88, .7), 2, (-1.2, 15, 2))

    def anim(t, lt, u):
        for o, x in RI[::3]:
            o.rotation_euler.x = .12 * math.sin(lt * 2.6 + x * 1.3)
        for f, i in F:
            s = .5 + .5 * math.sin(lt * 3.2 + i * 1.1)
            f.pose(t, look=(0, -.6), lean=.45 * s + .1, nod=.1 - .3 * (1 - s), arms=(.5 + .7 * s, .5 + .7 * s), mouth=.4 * (1 - s), blink=(lt + i * .3) % 2.2)
        cam((lerp(2.6, -.9, ease(u)), lerp(-5.2, -4.4, u), lerp(1.2, 2.1, u)), (lerp(.3, -.3, u), 3, lerp(1.2, 1.5, u)), 29, roll=lerp(.09, -.05, u))
        return {}
    return anim


def s_nice(S, T):
    """He has been here for five seconds and he already owns the hat and three ducks."""
    sky()
    e = terraces(6)
    b = V.burghi(False)
    H = TB.hat(None, 1.05)
    RI = TB.rice(((-3.5, 3.5), (.35, 1.0), -.02), 90, 4, .24)
    ye, ob = K.pbr("dky", (1, .72, .06), .7, sss=.3, bump=.4, bscale=40), K.pbr("dko", (1, .30, .02), .5)
    DK = []
    for i in range(3):
        E = K.empty("dk")
        K.prim("ico_sphere", "d0", ye, E, loc=(0, .02, .09), scale=(.085, .125, .08), subdivisions=5)
        K.prim("ico_sphere", "d1", ye, E, loc=(0, -.09, .22), scale=(.066,) * 3, subdivisions=5)
        K.prim("ico_sphere", "d2", ob, E, loc=(0, -.165, .205), scale=(.034, .040, .014), subdivisions=4)
        K.prim("cone", "d3", ye, E, loc=(0, .15, .14), rot=(-1.0, 0, 0), radius1=.045, radius2=0, depth=.09, vertices=20)
        ey = Z5.eyes(E, .017, .030, -.142, .245)
        DK.append((E, ey, i))
    for i, x in enumerate((-3.0, 2.6, 3.6)):
        TB.palm((x, 3.2, .3), 1.3, seed=i + 8)
    TB.hut((-1.7, 4.0, .75), 1.2, .5)
    TB.day(k=1.2, tgt=(0, 0, 1))

    def anim(t, lt, u):
        s = math.sin(lt * 3)
        place(b, 0, -.75, -.05 + .02 * s, .12 * s)
        C.act(t, T.amp(t, "B"), look=(.2, -.3), wide=.2, brow=-.2, tilt=.08 * s, arms=(1.0, 2.3), blink=lt - .5)
        H.location = (.05 * s * .3, -.75, 1.50 + .02 * s)
        H.rotation_euler = (.05, -.08 * s, 0)
        for E, ey, i in DK:
            a = lt * 1.3 + i * .55
            E.location = (.80 * math.cos(a), -1.05 - .55 * math.sin(a), .13 + .015 * abs(math.sin(lt * 9 + i)))
            E.rotation_euler = (0, .10 * math.sin(lt * 11 + i), -a + 0)
            Z5.look(ey, 0, 0, .017, 9)
        cam((lerp(1.0, -.3, ease(u)), lerp(-3.5, -3.2, u), lerp(.6, 1.15, u)), (0, -.5, lerp(.82, .90, u)), 27, roll=lerp(-.07, .06, u))
        return {}
    return anim


def s_high(S, T):
    """Up, up, past the kite, past the clouds, past the birds. And there is still mountain."""
    sky()
    TB.sea((.0, .34, .36))
    H = 5.4
    o, h = TB.island(H, 3.9, 6.2, (18, 18), 240, 2.)
    TB.day((-6, -7, 8), 3., (0, 0, 2.4))
    r = random.Random(3)
    CL = [(K.prim("ico_sphere", "cl", vapour("cl6", (1, .93, .88), .60), None, subdivisions=4, radius=1.), r.uniform(-4, 4), r.uniform(-3.2, 1), r.uniform(.35, .8)) for _ in range(14)]
    z, sc, A = V.ziad((0, 0, 0), 0)
    top = h(0, -.46)
    KT = K.empty("kte")
    K.mesh("k0", [(0, 0, .28), (.20, 0, 0), (0, 0, -.34), (-.20, 0, 0)], [(0, 1, 2, 3)], K.pbr("ktr", (.95, .06, .10), .7, sss=.2), KT, smooth=False)
    TL = [K.prim("cube", "k1", K.pbr("kty", (1, .75, .05), .7), KT, scale=(.05, .004, .025), size=2) for _ in range(6)]
    B = birds(8, 6, .6)

    def anim(t, lt, u):
        for o_, x, y, s in CL:
            o_.location, o_.scale = (x + .10 * lt, y, 2.3 + .8 * s), (1.1 * s, .7 * s, .28 * s)
        KT.location, KT.rotation_euler = (1.0 + .1 * math.sin(lt * 2), -4.4, 1.3 + .3 * u), (.3, .2 * math.sin(lt * 3), 0)
        for i, o_ in enumerate(TL):
            o_.location, o_.rotation_euler.y = (.05 * math.sin(lt * 6 - i), 0, -.42 - .09 * i), .5 * math.sin(lt * 6 - i)
        z.location, z.scale = (.05, -.46, top - .01), z.scale
        hands(z, HANG, ((.20, -.30, 1.95, .1, .1), (-.40, -.12, 1.10, .1, .5)), ease(seg(lt, .8, 1.3)))
        K.face(z, brows=.2, lids=0, jaw=T.amp(t, "Z"), yaw=0, pitch=0, blink=9)
        A.location = z.location
        sc.rotation_euler = (.1, .6 + .2 * math.sin(lt * 9), 0)
        k = ease(min(1, u * 1.45))
        cam((lerp(2.2, -.7, k) + .5 * u, lerp(-8.6, -5.2, k), lerp(.5, top + 1.15, k)), (lerp(0, .02, k), lerp(-1, -.46, k), lerp(1.2, top + .70, k)), 28, roll=lerp(-.12, .05, u))
        return {}
    return anim


def s_missing(S, T):
    """He counts. A piece of the sky is where a piece of mountain should be; only a dotted line remembers it."""
    Q.dusk(top=(.10, .12, .30), mid=(.42, .28, .42), low=(.95, .52, .35), sun=None, k=.9)
    TB.sea((.02, .20, .28))

    def cut(x, y):                                       # today: the same feet, no head
        d = math.hypot(x, y)
        q = TB.mount(x, y, 3.4, 3.3, .42)
        lim = 1.42 + .10 * math.sin(math.atan2(y, x) * 5) + .05 * math.sin(math.atan2(y, x) * 11)
        if d < 1.05:
            return lim - .85 * ease(seg(1.05 - d, 0, .5))
        return min(q, lim + .3 * max(0, 1.05 - d))
    land = lambda x, y: ease(seg(5.4 * (1 + .1 * math.sin(3 * math.atan2(y, x))) - math.hypot(x, y), -.6, .8))
    g = K.terrain("cu", TB.painted("cum"), (15, 15), 240, lambda x, y: -.30 + .42 * land(x, y) + cut(x, y) * land(x, y) + .02 * K.fbm(x * 3, y * 3, 1, 3))
    TB.paint(g, lambda c, n: TB.SAND if c.z < .13 else TB.mix(TB.mix(TB.GREEN, TB.JUNGLE, .5 + K.fbm(c.x * 2, c.y * 2, 0, 3)), TB.ROCK, max(seg(c.z, 1.0, 1.4), seg(1 - n.z, .3, .6), 1. if math.hypot(c.x, c.y) < 1.05 else 0)))
    g.location.y = 5.5
    dt = K.pbr("dot", (1, 1, 1), .5, emit=(1, .92, .7), es=2.6)
    pr = [(-1.12, 1.62), (-.86, 2.02), (-.62, 2.42), (-.42, 2.78), (-.20, 2.86), (0, 2.80), (.20, 2.86), (.42, 2.78), (.62, 2.42), (.86, 2.02), (1.12, 1.62)]
    DT = []
    for i, (a, b_) in enumerate(zip(pr, pr[1:])):
        for q in (.0, .5):
            x, zz = lerp(a[0], b_[0], q), lerp(a[1], b_[1], q)
            an = math.atan2(b_[1] - a[1], b_[0] - a[0])
            DT.append(K.prim("cylinder", "dt", dt, None, loc=(x, 4.6, zz), rot=(0, PI / 2 - an, 0), radius=.045, depth=.17, vertices=16, bevel=.014))
    b = V.burghi(False)
    H = TB.hat(None, 1.05)
    rk = K.terrain("rk", TB.painted("rkm"), (6, 3), 60, lambda x, y: -.06 + .08 * K.fbm(x, y, 1, 4))
    TB.paint(rk, lambda c, n: TB.mix(TB.GREEN, TB.ROCK, .5 + K.fbm(c.x * 2, c.y * 2, 0, 3)))
    rk.location = (-.6, -.3, 0)
    TB.day((-4, -4, 5), 1.0, (0, 1, 1))
    K.light("AREA", (-5, 0, 7), 600, (1, .75, .5), 2, (0, 5.5, 1))

    def anim(t, lt, u):
        for i, o in enumerate(DT):
            o.hide_render = lt < .15 + .045 * i or (lt * 3 + i * .5) % 4 > 3.6
        place(b, -1.45, .0, 0, .9)
        C.act(t, T.amp(t, "B"), look=(.7, .5), wide=.7, brow=-.7, nod=-.10, tilt=.12 * math.sin(lt * 3), arms=(.6, 2.2), blink=lt - 1.0)
        H.location, H.rotation_euler = (-1.45, .0, 1.56), (.05, .06, 0)
        cam((lerp(-1.6, .2, ease(u)), lerp(-3.6, -4.2, u), lerp(.8, 1.35, u)), (lerp(-.55, -.35, u), 1, lerp(1.45, 1.65, u)), 28, roll=lerp(.09, -.05, u))
        return {}
    return anim


def s_eye(S, T):
    """The crater opens. It is an eye, and it has slept for a thousand years."""
    Q.dusk(top=(.02, .02, .08), mid=(.16, .05, .14), low=(.55, .16, .10), sun=None, k=.9)

    def h(x, y):
        d = math.hypot(x, y)
        a = math.atan2(y, x)
        rim = .9 * math.exp(-((d - 2.35) / .55) ** 2) * (1 + .14 * math.sin(7 * a) + .08 * math.sin(13 * a))
        return rim + (-.5 if d < 1.7 else 0) * ease(seg(1.9 - d, 0, .4)) - .55 * max(0, d - 2.6) + .08 * K.fbm(x * 2, y * 2, 1, 5)
    g = K.terrain("cr", TB.painted("crm", .9, .8, 6), (12, 12), 230, h)
    TB.paint(g, lambda c, n: TB.mix((.12, .075, .06), (.24, .15, .11), .5 + K.fbm(c.x * 2, c.y * 2, 0, 4)))
    m = TB.painted("irm", .5, .2, 9, 1.)
    n, R, v, f = 180, 26, [], []
    for j in range(R + 1):
        for i in range(n):
            q, a = 1.86 * j / R, 2 * PI * i / n
            v.append((q * math.cos(a), q * math.sin(a), .30 - .10 * (q / 1.86) ** 2 + .30 * (1 - (q / 1.9) ** 2) ** .5 if q < 1.9 else .3))
    f = [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for j in range(R) for i in range(n)]
    IR = K.mesh("ir", v, f, m)

    def col(c, nr):
        d, a = math.hypot(c.x, c.y), math.atan2(c.y, c.x)
    
        if (c.x / .17) ** 2 + (c.y / .80) ** 2 < 1:             # a slit, like a cat's
            return (.01, .002, .002, .0)
        st = .5 + .5 * math.sin(a * 34 + 4 * math.sin(a * 5) + 3 * d)
        k = TB.mix((1, .42, .03), (.75, .03, .002), seg(d, .5, 1.75) * .8 + .3 * st)
        return (*k, 1.5 * (1 - .55 * seg(d, 1.2, 1.86)))
    TB.paint(IR, col)
    LD = []
    lm = K.pbr("lid", (.15, .09, .07), .9, bump=1., bscale=6, col2=(.09, .05, .04), cscale=2)
    for s in (-1, 1):                                          # two lids of rock
        E = K.empty("ld", (0, 0, .28))
        N, M, v = 60, 16, []
        for j in range(M + 1):
            for i in range(N + 1):
                a, p = PI * i / N, PI / 2 * j / M
                rr = 2.02 * (1 + .012 * K.fbm(a * 4, p * 4, s, 3))
                v.append((rr * math.cos(a), s * rr * math.sin(a) * math.cos(p), .62 * rr / 2 * math.sin(a) * math.sin(p)))
        K.mesh("l0", v, [(j * (N + 1) + i, j * (N + 1) + i + 1, (j + 1) * (N + 1) + i + 1, (j + 1) * (N + 1) + i) for j in range(M) for i in range(N)], lm, E)
        LD.append((s, E))
    L = K.light("AREA", (0, 0, 1.2), 0, (1, .22, .03), 2.0, (0, 0, 5))
    L2 = K.light("POINT", (0, 0, 1.6), 0, (1, .25, .04), .8)
    K.light("AREA", (-5, -5, 6), 420, (.55, .60, 1), 2, (0, 0, .4))
    K.light("AREA", (5, 4, 5), 300, (1, .45, .25), 2, (0, 0, .4))
    B = birds(14, 7, .9)
    r = random.Random(4)
    ST = [(K.prim("ico_sphere", "st", K.pbr("stn", (.10, .06, .05), .9), None, subdivisions=2, radius=r.uniform(.03, .09)), r.uniform(0, 6.3), r.uniform(.8, 2.0)) for _ in range(30)]

    def anim(t, lt, u):
        k = ease(seg(lt, .35, .75)) * .45 + ease(seg(lt, .95, 1.25)) * .55
        if 1.85 < lt < 2.0:
            k = .2
        for s, E in LD:
            E.rotation_euler.x = s * lerp(.03, 1.10, k)
        L2.data.energy = 260 * k
        IR.rotation_euler.z = .30 * math.sin(max(0, lt - 1.1) * 2.6) * k
        IR.location = (.12 * math.sin(max(0, lt - 1.1) * 3), 0, 0)
        for o, a, v_ in ST:
            q = max(0, lt - .35)
            o.location = ((2.2 + .7 * q * v_) * math.cos(a), (2.2 + .7 * q * v_) * math.sin(a), .9 + 1.5 * q * v_ - 2.4 * q * q)
        sk = .010 * (lt > .3) * math.exp(-1.2 * max(0, lt - .3))
        cam((lerp(-.6, .5, ease(u)) + sk * math.sin(lt * 71), lerp(-5.4, -3.2, ease(u)), lerp(3.0, 5.2, ease(u)) + sk * math.sin(lt * 83)), (0, lerp(.2, .05, u), .25), 28, roll=lerp(-.14, .10, u))
        return {}
    return anim


def s_cup(S, T):
    """Room service."""
    sky(.85)
    o, h = TB.island(3.6, 3.4, 9.0, (26, 26), 200)
    o.location = (1.4, 10, -.2)
    g = K.terrain("gd", TB.painted("gdm"), (12, 9), 90, lambda x, y: .05 * K.fbm(x, y, 2, 4))
    TB.paint(g, lambda c, n: TB.mix(TB.GREEN, TB.LIME, .5 + K.fbm(c.x * 2, c.y * 2, 0, 3)))
    b = V.burghi(False)
    H = TB.hat(None, 1.05)
    CP = K.empty("cup")
    ce = K.pbr("cer", (.95, .93, .88), .15, coat=1.)
    V.lathe("c0", [(0, 0), (.17, 0), (.28, .12), (.33, .34), (.34, .42), (.315, .42), (.30, .34), (.25, .14), (0, .06)], ce, CP, n=70)
    K.prim("torus", "c1", ce, CP, loc=(.38, 0, .22), rot=(PI / 2, 0, 0), major_radius=.12, minor_radius=.03, major_segments=50)
    K.prim("cylinder", "c2", K.pbr("cof", (.09, .03, .01), .08, coat=1.), CP, loc=(0, 0, .37), radius=.305, depth=.01, vertices=70)
    V.lathe("c3", [(0, -.03), (.30, -.03), (.48, .02), (.50, .035), (.30, 0), (0, 0)], ce, CP, n=70)
    K.prim("torus", "c4", K.pbr("crd", (.80, .05, .04), .3, coat=.8), CP, loc=(0, 0, .30), major_radius=.325, minor_radius=.010, major_segments=70)
    PU = puffs(16, "stc", (1, 1, 1), .35)
    SM = puffs(20, "smk", (.35, .30, .32), .8)
    TB.day(k=1.1)
    K.light("AREA", (-4, 2, 7), 650, (1, .88, .7), 2, (1.6, 11, 1.5))

    def anim(t, lt, u):
        rt = .02 * math.sin(lt * 40)
        x = lerp(-1.5, -.55, ease(seg(lt, 0, .8)))
        place(b, x, 0, .02 * abs(math.sin(lt * 11)), .55)
        C.act(t, T.amp(t, "B"), look=(.6, .3), wide=.4, brow=-.3, tilt=.06 * math.sin(lt * 6), arms=(1.4, 1.6), blink=lt - .9)
        H.location, H.rotation_euler = (x, 0, 1.56), (.04, .05 * math.sin(lt * 6), 0)
        CP.location, CP.rotation_euler = (x + .62, -.42, .80 + .02 * abs(math.sin(lt * 11))), (rt, rt, 0)
        for o, p in PU:
            q = (lt * .7 + p) % 1
            o.location = CP.location + Vector((.10 * math.sin(q * 7 + p * 9), 0, .42 + .8 * q))
            o.scale = ((.05 + .11 * q) * (1 - q) ** .5 + 1e-4,) * 3
        for o, p in SM:
            q = (lt * .35 + p) % 1
            o.location = (1.4 + .6 * q + .40 * q * math.sin(p * 43), 10, 3.2 + 1.9 * q)
            o.scale = ((.20 + .6 * q) * (1 - q) ** .4 + 1e-4,) * 3
        cam((lerp(.6, -.5, ease(u)), lerp(-3.3, -3.6, u), lerp(1.25, .85, u)), (lerp(-.10, .15, u), 0, lerp(1.15, 1.30, u)), 28, roll=lerp(-.08, .06, u))
        return {}
    return anim


def s_straw(S, T):
    """The mountain cut like a cake: a red lake far below, and one long throat. It drinks."""
    Q.dusk(top=(.02, .05, .16), mid=(.15, .16, .32), low=(.80, .36, .28), sun=None, k=.9)
    pr = [(x, TB.mount(x, 0, 2.5, 3.0, .32) + .0) for x in [lerp(-5, 5, i / 160) for i in range(161)]]
    ro = K.pbr("cut", (.17, .075, .045), .95, bump=.8, bscale=5, col2=(.28, .14, .08), cscale=1.4)
    v = [(x, 0, z) for x, z in pr] + [(x, 0, -3.4) for x, z in pr]
    K.mesh("ct", v, [(i, i + 1, 162 + i, 161 + i) for i in range(160)], ro, smooth=False)
    g = K.terrain("bk", TB.painted("gdm"), (10, 5), 140, lambda x, y: TB.mount(x, y + 2.5, 2.5, 3.0, .32) + .02 * K.fbm(x * 3, y * 3, 1, 3))
    g.location.y = 2.5
    TB.paint(g, lambda c, n: TB.mix(TB.mix(TB.GREEN, TB.JUNGLE, .5 + K.fbm(c.x * 2, c.y * 2, 0, 3)), TB.ROCK, seg(c.z, 1.0, 1.7)))
    for i, zz in enumerate((-.35, -.95, -1.45)):            # layers
        ly = K.pbr("ly%d" % i, ((.34, .20, .11), (.12, .06, .05), (.26, .12, .07))[i], .95, bump=.6, bscale=7)
        w = .11
        pts = [(lerp(-5, 5, k / 60), zz + .10 * math.sin(k * .22 + i * 2)) for k in range(61)]
        K.mesh("la", [(x, -.004, z + w) for x, z in pts] + [(x, -.004, z - w) for x, z in pts], [(k, k + 1, 62 + k, 61 + k) for k in range(60)], ly, smooth=False)
    mg = K.pbr("mgm", (.8, .08, .01), .6, emit=(1, .022, .0), es=1.0, col2=(1, .10, .004), cscale=2.5, bump=.4, bscale=4)
    N = 90
    CH = K.mesh("ch", [(0, 0, 0)] + [((1.55 + .10 * math.sin(3 * a) + .07 * math.sin(7 * a + 1)) * math.cos(a), 0, (.62 + .06 * math.sin(5 * a)) * math.sin(a)) for a in [2 * PI * i / N for i in range(N)]], [(0, 1 + i, 1 + (i + 1) % N) for i in range(N)], mg, smooth=False)
    CH.location = (0, -.012, -2.35)
    thr = lambda z: .10 * math.sin(z * 2.2) * seg(1.9 - z, 0, .6)
    TH = K.mesh("th", [(0, 0, i) for i in range(2 * 61)], [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(60)], mg, smooth=False)
    dk = K.pbr("thd", (.05, .015, .01), 1.)
    K.mesh("td", [(thr(z) + q * .13, -.006, z) for z in [lerp(-1.95, 1.72, i / 60) for i in range(61)] for q in (-1, 1)], [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(60)], dk, smooth=False)
    LP = K.light("POINT", (0, -.6, -2.2), 60, (1, .30, .05), .4)
    LT = K.light("POINT", (0, -.5, 0), 25, (1, .30, .05), .2)
    K.light("AREA", (-4, -5, 4), 380, (1, .85, .7), 2, (0, 0, .5))
    K.light("AREA", (4, -5, -1), 150, (.5, .6, 1), 2, (0, 0, -1))
    r = random.Random(5)
    BB = [(K.prim("uv_sphere", "bb", K.pbr("mgb", (1, .6, .1), .4, emit=(1, .22, .008), es=1.8), None, scale=(.05,) * 3, segments=20, ring_count=12), r.uniform(-1.2, 1.2), r.random(), r.uniform(.5, 1.1)) for _ in range(22)]
    SM = puffs(20, "smk", (.35, .30, .32), .8)

    def anim(t, lt, u):
        top = lerp(-1.95, 1.62, ease(seg(lt, .2, T.we(9) - T.w(9) + .5)))
        me = TH.data
        for i in range(61):
            z = lerp(-1.95, top, i / 60)
            w = .10 + .035 * math.sin(z * 6 - lt * 13)                                  # gulps
            for j, q in enumerate((-1, 1)):
                me.vertices[2 * i + j].co = (thr(z) + q * w, -.014, z)
        me.update()
        LT.location.z, LP.data.energy = top, 60 * (1 + .15 * math.sin(lt * 9))
        CH.scale = (1 - .06 * u, 1, 1 - .16 * u)
        for o, x, p, s in BB:
            q = (lt * .6 * s + p) % 1
            o.location = (x * (1 - .8 * q), -.03, -2.7 + .75 * q)
            k = .05 * s * math.sin(PI * q) + 1e-4
            o.scale = (k, k * .4, k)
        for o, p in SM:
            q = (lt * .4 + p) % 1
            o.location = (.4 * q + .30 * q * math.sin(p * 43), .2, 1.75 + 1.3 * q)
            o.scale = ((.14 + .42 * q) * (1 - q) ** .4 + 1e-4,) * 3
        cam((lerp(1.2, -.4, ease(u)), lerp(-4.6, -6.6, ease(u)), lerp(-2.0, .3, ease(u))), (0, 0, lerp(-1.9, .0, ease(u))), 28, roll=lerp(-.10, .05, u))
        return {}
    return anim
