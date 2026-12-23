"""FILM 14, scene 15: the sound comes back.

Lines: (silence; one cricket) 0 B Ziad... do you hear? | 1 Z yes; the sound has come back | 2 B and I see lamps on the hills! | 3 Z families who came back to their land | 4 B and now... my bottle! | 5 Z Burghi! don't open it like that! |
(he turns the cap by a hair: a long thin happy hiss) 6 B a little... a little... as we have learned | 7 Z well done! now you are an expert | 8 B excuse me! I had gas too! | 9 Z and you, what is the quietest place you were ever afraid of? | 10 B tell us in the comments! and follow us, before my bottle explodes! |
11 Z and in the next film... a farm sixty-six million years old! | 12 B and who planted it? there was no human! | 13 Z it was planted by farmers... each of them has six legs!
"""
import math
import random

try:
    import bpy
    import cast as C
    import club as Q
    import grove as G
    import hotel as H_
    import kit as K
    import lake as L
    import nerves as W
    import numpy as np
    import rain as R
    import space3 as S3
    import villa as V
    from club import bu, zi
    from mathutils import Matrix, Vector
    from m001_knock import HANG, cam, hands, live
    seg, ease, lerp = K.seg, K.ease, K.lerp
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
SOURCES = [(3, 3, "Smithsonian Magazine"), (11, 13, "Science 2024")]
BLU = (.006, .17, .15)


def shots(T):
    w = T.w
    return [dict(t0=0, f=live(s_cricket)), dict(t0=w(0) - .3, f=live(s_hear)), dict(t0=w(1) - .3, f=live(s_back)), dict(t0=w(2) - .3, f=live(s_lamps)), dict(t0=w(3) - .3, f=live(s_families)), dict(t0=w(4) - .3, f=live(s_mine)),
            dict(t0=w(5) - .3, f=live(s_stop)), dict(t0=T.we(5) + .15, f=live(s_hiss)), dict(t0=w(6) - .3, f=live(s_little)), dict(t0=w(7) - .3, f=live(s_expert)), dict(t0=w(8) - .3, f=live(s_burp)), dict(t0=w(9) - .3, f=live(s_you)),
            dict(t0=w(10) - .3, f=live(s_follow)), dict(t0=w(11) - .3, f=live(s_farm)), dict(t0=w(12) - .3, f=live(s_who)), dict(t0=w(13) - .3, f=live(s_ants))]


def shore(k=2.3, **a):
    return L.Country("dusk", BLU, **dict(dict(c=(0, 11), r=(11, 9), seed=24., grass=900, trees=30, clear=((-3, 3), (-9, 2.2)), k=k), **a))


def cricket(s=1.):
    """A small brown cricket along +x. Returns (E, wings, feelers)."""
    E = K.empty("crk", (0, 0, 0))
    E.scale = (s,) * 3
    c, d, w = K.pbr("ck1", (.30, .13, .025), .35, coat=.5, bump=.2, bscale=30, sss=.1), K.pbr("ck2", (.09, .04, .012), .35, coat=.5), K.pbr("ck3", (.55, .32, .08), .3, coat=.6, alpha=.85, bump=.5, bscale=50)
    K.prim("uv_sphere", "ck", c, E, loc=(-.30, 0, .22), scale=(.40, .15, .15), segments=40, ring_count=26)
    K.prim("uv_sphere", "ck", d, E, loc=(.12, 0, .26), scale=(.17, .155, .15), segments=36, ring_count=24)
    H = K.empty("ckh", (.28, 0, .28), E)
    K.prim("uv_sphere", "ck", c, H, loc=(.06, 0, 0), scale=(.13, .14, .16), segments=36, ring_count=24)
    for t in (-1, 1):
        K.prim("uv_sphere", "ck", Q.BLACK(), H, loc=(.10, t * .105, .06), radius=.042, segments=24, ring_count=16)
        for leg, (x0, x1, x2) in enumerate(((.18, .30, .42), (.02, .02, .10))):
            K.tube("ck", [(x0, t * .12, .20), (x1, t * .30, .30), (x2, t * .38, .0)], .016, c, E, [1.4, 1., .6])
        K.tube("ck", [(-.10, t * .13, .22), (-.42, t * .26, .52), (-.62, t * .30, .60)], .040, c, E, [1.7, 1.5, .6])
        K.tube("ck", [(-.62, t * .30, .60), (-.60, t * .32, .30), (-.66, t * .33, .0)], .016, d, E, [1.2, 1., .8])
        K.tube("ck", [(-.66, t * .05, .22), (-.86, t * .14, .26), (-1.04, t * .20, .34)], .012, d, E, [1.2, .8, .3])
    WG = []
    for t in (-1, 1):
        e = K.empty("ckw", (.02, t * .03, .385), E)
        v = [(-.62 * q, t * (.02 + .13 * math.sin(PI * min(1, q * 1.1 + .1)) * r_), .02 * math.sin(PI * r_) - .10 * r_ ** 2 - .04 * q) for q in np.linspace(0, 1, 12) for r_ in np.linspace(0, 1, 6)]
        o = K.mesh("ckw", v, [(j * 6 + i, j * 6 + i + 1, (j + 1) * 6 + i + 1, (j + 1) * 6 + i) for j in range(11) for i in range(5)], w, e)
        o.modifiers.new("t", "SOLIDIFY").thickness = .008
        WG.append(e)
    FE = []
    for t in (-1, 1):
        e = K.empty("ckf", (.14, t * .05, .10), H)
        K.tube("ck", [(0, 0, 0), (.20, t * .06, .24), (.42, t * .16, .32), (.70, t * .30, .26)], .008, d, e, [1.3, 1., .7, .3])
        FE.append(e)
    return E, WG, FE


def s_cricket(S, T):
    """Silence over the dusk lake. Then, on a leaf in front of us, one cricket lifts its wings and sings; the gold sun shines through them."""
    W_ = shore(1.8, grass=500)
    h0 = W_.h(0, 0)
    E, WG, FE = cricket(.42)
    lf = K.pbr("blf", (.05, .22, .03), .45, coat=.3, bump=.3, bscale=12, col2=(.16, .30, .03), cscale=3, sss=.15)
    n = 26
    v = []
    for j in range(n):
        q = j / (n - 1)
        for i in range(7):
            r = i / 3 - 1
            v.append((-1.1 + 1.9 * q, r * .23 * math.sin(PI * q ** .8) ** .8, .30 * math.sin(2.1 * q) - .05 * (1 - abs(r))))
    LF = K.mesh("blf", v, [(j * 7 + i, j * 7 + i + 1, (j + 1) * 7 + i + 1, (j + 1) * 7 + i) for j in range(n - 1) for i in range(6)], lf)
    LF.location = (0, 0, h0 + .95)
    K.tube("blf", [(-1.1, 0, h0 + .95), (-1.25, .05, h0 + .5), (-1.2, .1, h0 - .1)], .022, lf)
    K.light("AREA", (.9, 1.3, h0 + 2.0), 26, (1, .60, .20), .6, (0, 0, h0 + 1.3)).visible_glossy = False
    K.light("AREA", (-.9, -1.6, h0 + 1.9), 22, (.6, 1, .75), .8, (0, 0, h0 + 1.3)).visible_glossy = False

    def anim(t, lt, u):
        W_.wave(t=t * .6)
        W_.grass.set(t * .7)
        sw = .02 * math.sin(lt * 1.3)
        LF.rotation_euler.x = sw
        E.location, E.rotation_euler = (.03, 0, h0 + 1.205 + sw * .1), (0, .05, .35)
        k = seg(u, .40, .48)
        ch = k * (.5 + .5 * math.sin(lt * 7.5) > .35)
        for e, s in zip(WG, (-1, 1)):
            e.rotation_euler = (s * (.10 + .35 * k + .16 * ch * math.sin(lt * 75)), .42 * k, s * .10 * ch * math.sin(lt * 75))
        for e, s in zip(FE, (-1, 1)):
            e.rotation_euler = (.16 * math.sin(lt * 1.7 + s), .22 * math.sin(lt * 1.3 + 2 * s), .12 * s * math.sin(lt))
        cam((lerp(1.3, .35, ease(u)), lerp(-1.9, -1.15, ease(u)), h0 + lerp(1.55, 1.42, u)), (lerp(.1, -.02, u), .1, h0 + lerp(1.34, 1.32, u)), 32, roll=lerp(-.06, .04, u))
        return {}
    return anim


def s_hear(S, T):
    """Ziad... do you hear? He stands still like a hunting dog, one claw beside his head; only the eyes travel to the sound."""
    W_ = shore()
    h0 = W_.h(0, 0)
    b, z = L.burghi(), L.ziad((.62, .45, h0), -.25)

    def anim(t, lt, u):
        W_.wave(t=t * .6)
        W_.grass.set(t)
        k = ease(seg(u, .2, .45))
        bu(T, t, lt, b, -.30, -.15, .30 - .35 * k, z=h0, look=(lerp(.3, -.8, k), .1), wide=.8, brow=.7, tilt=.16 * k, arms=(1., lerp(1.2, 2.45, k)), blink=lt - 1.9)
        L.visor(0)
        zi(T, t, z, (.30, -.30, 1.0, -.7, .3), None, .1, brows=.4, yaw=lerp(.2, -.35, ease(seg(u, .5, .7))), blink=lt - 1.2)
        cam((lerp(-1.3, .1, u), lerp(-2.9, -2.4, u), h0 + lerp(1.15, 1.35, u)), (.02, 0, h0 + 1.30), 31, roll=lerp(-.05, .04, u))
        return {}
    return anim


def s_back(S, T):
    """Yes. The sound has come back. Ziad with closed eyes; over the meadow behind them glow-worms rise, frogs' rings on the water, birds cross the sun: the whole land breathes in."""
    W_ = shore(2.1, clear=((-2.2, 2.2), (-9, 2.2)))
    h0 = W_.h(0, 0)
    z = L.ziad((.25, 0, h0), -.15)
    n = 70
    D = W.Dots(n, (.85, 1, .28), 5., "glw")
    q = np.random.default_rng(5)
    X = q.uniform((-4, .3, .1), (4, 5, 1.9), (n, 3))
    f = q.uniform(0, 6.3, n)
    BD = []
    for i in range(7):
        E = K.empty("brd", (0, 0, 0))
        wg = [K.mesh("bw", [(0, -.05, 0), (s * .26, 0, .02), (s * .10, .07, 0), (0, .06, 0)], [(0, 1, 2, 3)], L.mat("dkb", (.03, .05, .03), .7), E, False) for s in (-1, 1)]
        K.prim("uv_sphere", "bb", L.mat("dkb", (.03, .05, .03), .7), E, scale=(.035, .11, .035), segments=16, ring_count=10)
        BD.append((E, wg, i))

    def anim(t, lt, u):
        W_.wave(lambda X_, Y_: sum(.012 * np.sin(9 * np.hypot(X_ - a, Y_ - b) - lt * 8) * np.exp(-1.1 * np.hypot(X_ - a, Y_ - b)) for a, b in ((-1.6, 3.6), (1.9, 4.6), (.2, 6))))
        W_.grass.set(t)
        k = seg(u, .1, .5)
        D.set(X + np.stack([.2 * np.sin(f + lt), .1 * np.cos(f * 2 + lt), .25 * lt / 3 + .1 * np.sin(f * 3 + lt * 1.4)], 1), .011 * k * (.5 + .5 * np.sin(f * 5 + lt * 3)) + 1e-5)
        for E, wg, i in BD:
            x = -7 + lt * 2.2 + .9 * abs(i - 3)
            E.location, E.rotation_euler = (x - 1.5, 15 + .5 * i, 4.6 + .35 * (i - 3) + .2 * lt), (0, 0, -PI / 2)
            E.scale = (1.7,) * 3
            for o, s in zip(wg, (-1, 1)):
                o.rotation_euler.y = -s * (.15 + .55 * math.sin(lt * 9 + i))
        zi(T, t, z, (.30, -.20, .95, -.6, .3), None, .2, brows=.1, yaw=lerp(.1, -.2, ease(u)), pitch=-.10, blink=lt - 1.4)
        cam((lerp(.9, -.5, ease(u)), lerp(-2.4, -2.9, u), h0 + lerp(1.55, 1.35, u)), (lerp(.2, -.15, u), .3, h0 + lerp(1.5, 1.55, u)), 32, roll=lerp(.05, -.04, u))
        return {}
    return anim


def homes(x, y):
    return .055 * max(0, abs(x) - 5) ** 1.7 + .30 * K.fbm(x * .2, y * .2, 8., 3) * seg(y, 0, 4) + 3.6 * seg(y, 5, 17)


HUTS = [(-3.4, 6.2, 1.), (-.6, 6.8, 1.1), (2.4, 6.0, 1.), (4.9, 8.0, 1.05), (-5.6, 8.8, 1.), (-2.2, 9.0, 1.1), (1.0, 9.4, 1.), (3.4, 10.8, 1.), (-4.2, 11.8, 1.05), (-.9, 12.0, 1.), (6.2, 12.2, 1.), (1.9, 13.4, 1.1), (-2.8, 14.6, 1.), (4.6, 15.4, 1.), (.4, 16.0, 1.)]


def s_lamps(S, T):
    """And I see lamps on the hills! The dark hills over the lake; one window lights up, then one more, then five, then all; he counts them with his claw and hops at each."""
    W_ = L.Country("dusk", None, h=homes, trees=22, clear=((-8, 8.6), (-9, 17)), k=1.45, bush=30, grass=700)
    VI = L.Village(homes, HUTS)
    b = L.burghi()
    order = [6, 3, 8, 0, 11, 2, 5, 13, 9, 1, 4, 12, 7, 10, 14]

    def anim(t, lt, u):
        W_.grass.set(t)
        j = 0
        for i, o in enumerate(order):
            a = .10 + .60 * (i / 14) ** .7
            k = seg(u, a, a + .03)
            VI.lamp(o, k * (1 + .06 * math.sin(t * 9 + i)))
            j += math.sin(PI * seg(u, a, a + .05)) if i < 6 else 0
        bu(T, t, lt, b, -.75, -.2, 2.55 + .3 * math.sin(lt * 1.6), z=homes(-.75, -.2) + .10 * j, look=(.3, .3), wide=.7, brow=.6, nod=-.14, arms=(1., 2.1 + .35 * math.sin(lt * 5)), blink=9)
        L.visor(0)
        cam((lerp(1.6, -1.1, ease(u)), lerp(-3.8, -3.2, u), lerp(1.3, 1.9, u)), (0, 7, lerp(2.0, 2.45, u)), 29, roll=lerp(.05, -.05, u))
        return {}
    return anim


def s_families(S, T):
    """Families who came back to their land. A door stands open, warm light falls out; at the pot over the fire the wooden toy car stands again, small sandals beside big ones; a goat with a bell comes up the path."""
    W_ = L.Country("dusk", None, h=lambda x, y: .06 * K.fbm(x * .8, y * .8, 2., 3) + .06 * max(0, y - 6) ** 1.5, trees=16, clear=((-6, 6), (-9, 7)), bush=18, grass=400, k=1.6)
    VI = L.Village(lambda x, y: 0, [(-1.5, 2.2, 1.9), (2.6, 3.4, 1.7), (-4.4, 5.0, 1.6), (.8, 6.4, 1.5)], 4)
    ck = Q.mat("cly", (.34, .12, .05), .7, bump=.4, bscale=14)
    P = K.empty("pot", (.75, .75, 0))
    V.lathe("pt", [(0, .22), (.16, .23), (.27, .33), (.30, .46), (.25, .59), (.205, .63), (.225, .67), (.20, .675), (.185, .63), (.18, .60)], ck, P, n=60)
    fl = [K.prim("cone", "flm", K.pbr("flm", (1, .5, .08), .6, emit=(1, .30, .02), es=5., alpha=.85), P, loc=(.10 * math.cos(i * 1.6), .10 * math.sin(i * 1.6), .13), radius1=.055, radius2=.004, depth=.26, vertices=20) for i in range(7)]
    LI = K.light("POINT", (.75, .30, .42), 34, (1, .46, .12), .14)
    LI.visible_glossy = False
    ST = L.Mist(24, (.95, .92, .80), .10, .12, 3)
    q = np.random.default_rng(1)
    p0, x0 = q.uniform(0, 1, 24), q.normal(0, .05, (24, 2))
    for (x, y, s, m) in ((-.62, .62, 1.2, L.WOOD()), (-.34, .66, 1.2, L.WOOD()), (-.05, .60, .72, L.ORNG()), (.10, .62, .72, L.ORNG())):
        K.prim("uv_sphere", "sdl", m, None, loc=(x, y, .035), scale=(.050 * s, .110 * s, .018), segments=30, ring_count=16)
        K.tube("sdl", [(x - .045 * s, y - .01, .04), (x, y - .04 * s, .06 + .035 * s), (x + .045 * s, y - .01, .04)], .009, L.CREAM())
    CR = K.empty("toy", (.15, -.35, .05))
    CR.scale = (1.5,) * 3
    Q.box((0, 0, .06), (.12, .055, .03), L.WOOD(), CR, bev=.008)
    Q.box((.02, 0, .11), (.055, .05, .028), L.ORNG(), CR, bev=.01)
    for x in (-.075, .075):
        for s in (-1, 1):
            K.prim("cylinder", "toy", L.CREAM(), CR, loc=(x, s * .062, .03), rot=(PI / 2, 0, 0), radius=.032, depth=.018, vertices=26)
    g = H_.Goat()
    E = next(v for v in vars(g).values() if isinstance(v, bpy.types.Object) and v.type == "EMPTY" and v.parent is None)
    E.scale = (.8,) * 3

    def anim(t, lt, u):
        W_.grass.set(t)
        for i, o in enumerate(fl):
            o.scale = (1, 1, .8 + .5 * math.sin(t * (9 + i) + i * 2) ** 2)
        LI.data.energy = 34 * (1 + .12 * math.sin(t * 13) + .08 * math.sin(t * 21))
        a = (p0 + t * .28) % 1
        ST.set([tuple(v) for v in np.stack([.75 + x0[:, 0] * (1 + 2 * a), .75 + x0[:, 1] * (1 + 2 * a), .66 + .75 * a], 1)], .06 + .14 * a * (1 - .6 * a), .9)
        CR.location.x, CR.rotation_euler.z = lerp(-.45, .22, ease(seg(u, .05, .55))), .12
        E.location, E.rotation_euler = (lerp(3.4, 1.95, seg(u, 0, .8)), .55, .03 * abs(math.sin(lt * 6)) * (1 - seg(u, .75, .8))), (.0, .04 * math.sin(lt * 6) * (1 - seg(u, .75, .8)), -PI / 2 - .3)
        cam((lerp(-1.1, .9, ease(u)), lerp(-2.9, -3.3, u), lerp(.75, 1.3, u)), (lerp(.0, .3, u), .7, lerp(.52, .72, u)), 32, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_mine(S, T):
    """And now... my bottle! He pulls it from behind his back, holds it before the sun: every bubble a spark; the claw already closes round the cap."""
    W_ = shore()
    h0 = W_.h(0, 0)
    b = L.burghi()
    B = L.Bottle(None, 1.4)
    K.light("AREA", (1.5, 1.6, h0 + 2.0), 60, (1, .60, .20), .8, (.2, -.3, h0 + 1.4)).visible_glossy = False

    def anim(t, lt, u):
        W_.wave(t=t)
        W_.grass.set(t)
        k = ease(seg(u, .10, .36))
        bu(T, t, lt, b, -.10, 0, lerp(-.5, .15, k), z=h0 + .06 * math.sin(PI * seg(u, .3, .5)), look=(lerp(0, .5, k), .2 * k), wide=.8, brow=.8, tilt=.08 * math.sin(lt * 3), arms=(lerp(.7, 2.0, k), lerp(1., 1.9, seg(u, .6, .8))), blink=lt - 1.7)
        L.visor(0)
        G.hold(b, B.E, 1, (.02, -.03, -.13), (0, .10 * math.sin(lt * 3), 0))
        B.set(t, .55)
        cam((lerp(-1.2, .5, u), lerp(-2.7, -2.3, u), h0 + lerp(1.0, 1.3, u)), (.06, 0, h0 + 1.24), 31, roll=lerp(-.06, .05, u))
        return {}
    return anim


def s_stop(S, T):
    """Burghi! Don't open it like that! Ziad throws both hands up; Burghi freezes in the middle of the movement, one eye on the cap, the bottle foams and trembles."""
    W_ = shore()
    h0 = W_.h(0, 0)
    b, z = L.burghi(), L.ziad((.60, .10, h0), -.65)
    B = L.Bottle(None, 1.3)

    def anim(t, lt, u):
        W_.wave(t=t)
        W_.grass.set(t)
        q = seg(u, .22, .30)
        bu(T, t, lt, b, -.42, -.05, .30, z=h0, look=(lerp(.5, .8, q), lerp(0, .15, q)), wide=lerp(.5, 1., q), brow=.9 * q, arms=(1.95, 1.75 + .25 * math.sin(lt * 14) * (1 - q)), blink=9)
        L.visor(0)
        G.hold(b, B.E, 1, (.02, -.03, -.13), (0, .04 * math.sin(lt * 40), 0))
        B.set(t, .95)
        zi(T, t, z, (.26, -.44, 1.38, -1.35, .3), (-.30, -.46, 1.34, -1.35, .3), ease(seg(u, .06, .20)), .5, brows=.9, lean=.08, blink=lt - 1.3)
        cam((lerp(.9, -.3, u), lerp(-3.1, -2.6, u), h0 + lerp(1.3, 1.45, u)), (.08, 0, h0 + 1.28), 32, roll=lerp(.05, -.05, u))
        return {}
    return anim


def neck(k=2.):
    """The bottle from near, the claw at the cap."""
    W_ = shore(k)
    h0 = W_.h(0, 0)
    b = L.burghi()
    B = L.Bottle(None, 1.5)
    K.light("AREA", (1.3, 1.4, h0 + 1.8), 50, (1, .60, .20), .6, (.1, -.4, h0 + 1.3)).visible_glossy = False
    n = 240
    D = W.Dots(n, (1, .88, .55), 1.2, "hss")
    D.o.visible_shadow = False
    q = np.random.default_rng(3)
    p, a, v = q.uniform(0, 1, n), q.uniform(-.24, .24, n), q.uniform(.6, 1.2, n)

    def hiss(top, lt, k):
        """A thin fan of mist to the left out of the cap."""
        f = (p + lt * 1.6 * v) % 1
        d = np.stack([-np.cos(a) * f * .75, -.12 * f + .10 * a * f, np.sin(a) * f * .75 + .22 * f ** 1.6], 1)
        D.set(np.array(top) + d, .0075 * k * (.4 + f) * (1 - f) ** .5 + 1e-5)
    return W_, h0, b, B, hiss


def s_hiss(S, T):
    """He turns the cap by a hair. From the crack comes a long, thin, happy hiss, a golden fan of mist; all the bubbles in the bottle wake and climb in a line."""
    W_, h0, b, B, hiss = neck()

    def anim(t, lt, u):
        W_.wave(t=t)
        W_.grass.set(t)
        k = seg(u, .22, .30)
        bu(T, t, lt, b, -.05, .15, .10, z=h0, look=(.35, -.15), wide=.6 + .3 * k, brow=.6, arms=(1.9, 1.9 + .05 * math.sin(lt * 20) * (1 - k)), blink=lt - 1.9)
        L.visor(1)
        G.hold(b, B.E, 1, (-.04, -.06, -.18), (0, .015 * math.sin(lt * 37) * k, 0))
        B.cap.location.z, B.cap.rotation_euler.z = .392 + .010 * k, 1.2 * ease(seg(u, .10, .30))
        B.set(t, .35 + .65 * k)
        hiss(B.E.matrix_basis @ Vector((0, 0, .40)), lt, k)
        p = B.E.location
        cam((p.x + lerp(-.75, .35, ease(u)), p.y + lerp(-1.75, -1.35, u), p.z + lerp(.40, .62, u)), (p.x - .06, p.y + .1, p.z + lerp(.32, .44, u)), 32, roll=lerp(-.07, .05, u))
        return {}
    return anim


def s_little(S, T):
    """A little... a little... as we have learned. Visor down, tongue in the corner of the mouth, he lets the bottle breathe; Ziad beside him breathes out too."""
    W_, h0, b, B, hiss = neck()
    z = L.ziad((.78, .30, h0), -.60)

    def anim(t, lt, u):
        W_.wave(t=t)
        W_.grass.set(t)
        k = .45 + .55 * (math.sin(lt * 2.6) > -.2)
        bu(T, t, lt, b, -.28, .0, .32, z=h0, look=(.5, -.10), wide=.3, brow=-.1, tilt=.07, nod=.05, arms=(1.9, 1.9), blink=lt - 1.2)
        L.visor(1 - seg(u, .82, .92))
        G.hold(b, B.E, 1, (-.02, -.05, -.15), (0, 0, 0))
        B.cap.location.z, B.cap.rotation_euler.z = .392 + .012 * k, 1.2 + .5 * u
        B.set(t, .9 - .3 * u)
        hiss(B.E.matrix_basis @ Vector((0, 0, .40)), lt, k * (1 - .6 * u))
        zi(T, t, z, (.26, -.36, 1.10 - .08 * seg(u, .4, .7), -1.2, .3), (-.28, -.36, 1.10 - .08 * seg(u, .4, .7), -1.2, .3), .8, brows=.4 - .3 * u, blink=lt - 1.7)
        cam((lerp(-1.0, .5, u), lerp(-2.8, -2.4, u), h0 + lerp(1.15, 1.35, u)), (.12, 0, h0 + 1.24), 32, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_expert(S, T):
    """Well done! Now you are an expert. Ziad pins a bottle cap on his suit like a medal; Burghi grows two centimetres and salutes against his own helmet."""
    W_ = shore()
    h0 = W_.h(0, 0)
    b, z = L.burghi(), L.ziad((.66, -.02, h0), -.95)
    MD = K.empty("mdl", (.10, -.335, .30), bpy.data.objects["b_body"])
    K.prim("cylinder", "md", L.ORNG(), MD, rot=(PI / 2, 0, 0), radius=.052, depth=.028, vertices=40, bevel=.006)
    K.mesh("md", [(-.03, 0, .03), (.03, 0, .03), (.045, -.01, .12), (-.045, -.01, .12)], [(0, 1, 2, 3)], L.mat("pyl", (.90, .48, .03), .4, coat=.4), MD, False)

    def anim(t, lt, u):
        W_.wave(t=t)
        W_.grass.set(t)
        k = ease(seg(u, .40, .54))
        MD.scale = (max(1e-3, seg(u, .24, .28)),) * 3
        bu(T, t, lt, b, -.28, -.05, .30, z=h0 + .05 * k, look=(lerp(.6, .1, k), lerp(-.2, .35, k)), wide=.5, brow=.6, nod=-.10 * k, arms=(1., lerp(1., 2.75, k)), blink=lt - 1.6)
        L.visor(0)
        zi(T, t, z, (lerp(-.02, .30, k), lerp(-.62, -.34, k), lerp(1.02, 1.10, k), -1.1, .5), (lerp(-.22, -.30, k), lerp(-.62, -.30, k), lerp(.98, .9, k), -1.1, .5), ease(seg(u, .02, .16)), brows=.4, yaw=-.1, lean=.12 * (1 - k), blink=lt - 1.1)
        cam((lerp(-1.1, .3, u), lerp(-2.7, -2.4, u), h0 + lerp(1.15, 1.35, u)), (.10, 0, h0 + lerp(1.12, 1.28, u)), 31, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_burp(S, T):
    """Excuse me! I had gas too! He has drunk the bottle empty; his belly swells up, he rises on his toes... out comes one big shining bubble that lifts his helmet and floats away with it."""
    W_ = shore()
    h0 = W_.h(0, 0)
    b = L.burghi()
    BD = bpy.data.objects["b_body"]
    HT = bpy.data.objects["lhat"]
    s0 = BD.scale.copy()
    gm = K.pbr("bbg", (.95, .95, .55), .04, coat=1., alpha=.30, emit=(1, .72, .22), es=.20)
    O = K.prim("uv_sphere", "bbg", gm, None, radius=1, segments=60, ring_count=40)
    O.visible_shadow = False
    B = L.Bottle(None, 1.2)
    for o in B.E.children_recursive:
        if o.name.startswith("bw"):
            o.hide_render = True

    def anim(t, lt, u):
        W_.wave(t=t)
        W_.grass.set(t)
        g = ease(seg(u, .0, .20)) * (1 - ease(seg(u, .22, .34)))
        BD.scale = (s0[0] * (1 + .22 * g), s0[1] * (1 + .22 * g), s0[2] * (1 + .04 * g))
        k = seg(u, .20, .40)
        f = seg(u, .40, 1.)
        bu(T, t, lt, b, -.15, 0, .12, z=h0 + .04 * g, look=(.2 * f, .1 + .8 * f), wide=.5 + .5 * f, brow=.8, nod=-.16 * f, arms=(1.8, lerp(1.2, 2.2, f)), blink=9)
        L.visor(0)
        G.hold(b, B.E, 1, (.02, -.03, -.13), (0, .5, 0))
        B.set(t, 0)
        r = .02 + .25 * ease(k)
        e = ease(f)
        O.location = (-.12 + .30 * e, -.42 - r * .6 + .25 * e, h0 + 1.22 + 1.15 * e)
        w = .05 * math.sin(lt * 9)
        O.scale = (r * (1 + w), r * (1 + w), r * (1 - w))
        O.hide_render = u < .20
        cam((lerp(1.1, -.2, u), lerp(-2.7, -3.0, u), h0 + lerp(1.1, 1.3, u)), (lerp(-.05, .02, u), 0, h0 + lerp(1.2, 1.5, u)), 31, roll=lerp(.05, -.05, u))
        return {}
    return anim


def s_you(S, T):
    """And you, what is the quietest place you were ever afraid of? Ziad right in front of us, the dusk lake behind him; he leans in and lowers his voice; the last sun leaves his face, a glow-worm lands on his finger."""
    W_ = shore(2.1, moon=(-9, 15))
    h0 = W_.h(0, 0)
    z = L.ziad((0, 0, h0), .04)
    D = W.Dots(1, (.85, 1, .28), 6., "gl1")
    LI = K.light("POINT", (0, 0, 0), .8, (.8, 1, .35), .03)
    LI.visible_glossy = False
    ff = G.fireflies(30, 5, ((-3, 3), (.6, 5), (h0, h0 + 2)))

    def anim(t, lt, u):
        W_.wave(t=t)
        W_.grass.set(t)
        if callable(ff):
            ff(t)
        k = ease(seg(u, .05, .2))
        zi(T, t, z, (.30, -.44, 1.30, -1.5, .2), None, k, brows=.4, lean=.08 * ease(seg(u, .3, .6)), yaw=.05 * math.sin(lt), pitch=.03, blink=lt - 1.9)
        e = ease(seg(u, .35, .62))
        p = Vector((lerp(1.3, .305, e) + .12 * math.sin(lt * 4) * (1 - e), lerp(.4, -.50, e), h0 + lerp(1.9, 1.50, e) + .08 * math.sin(lt * 5) * (1 - e)))
        D.set([tuple(p)], .014 * (1 + .3 * math.sin(lt * 6)))
        LI.location, LI.data.energy = p + Vector((-.03, -.05, .03)), .9 + .4 * math.sin(lt * 6)
        cam((lerp(-.7, .3, ease(u)), lerp(-1.95, -1.55, ease(u)), h0 + lerp(1.65, 1.58, u)), (.06, 0, h0 + 1.53), 32, roll=lerp(-.04, .04, u))
        return {}
    return anim


def s_follow(S, T):
    """Tell us in the comments! And follow us, before my bottle explodes! A second bottle, a giant one, as high as himself, trembles between his arms; the cap already whistles; he holds it down with his whole weight and grins at us."""
    W_ = shore()
    h0 = W_.h(0, 0)
    b = L.burghi()
    B = L.Bottle(None, 3.6, 90)
    B.E.location = (.42, -.10, h0)
    K.light("AREA", (1.7, 1.5, h0 + 2.2), 70, (1, .60, .20), .8, (.4, 0, h0 + 1)).visible_glossy = False
    n = 200
    D = W.Dots(n, (1, .88, .55), 1.2, "hs2")
    D.o.visible_shadow = False
    q = np.random.default_rng(3)
    p, a, v = q.uniform(0, 1, n), q.uniform(0, 6.3, n), q.uniform(.6, 1.2, n)

    def anim(t, lt, u):
        W_.wave(t=t)
        W_.grass.set(t)
        g = .4 + .6 * u
        j = .010 * g * math.sin(lt * 45)
        B.E.rotation_euler = (j, 1.4 * j, .3)
        B.cap.location.z = .392 + .006 * g * (1 + math.sin(lt * 31))
        B.set(t * 1.7, .6 + .4 * u)
        hop = abs(math.sin(lt * 5)) * g
        bu(T, t, lt, b, -.18, -.06, .15 + .2 * math.sin(lt * 1.6), z=h0 + .10 * hop, look=(lerp(0, .5, seg(u, .72, .8)), .15), wide=.5 + .5 * seg(u, .7, .8), brow=.7, tilt=.10 * math.sin(lt * 3), arms=(2.3 + .12 * math.sin(lt * 31) * g, lerp(1.2, 2.5, seg(u, .3, .4)) + .3 * math.sin(lt * 7) * seg(u, .3, .4)), blink=lt - 1.3)
        L.visor(0)
        f = (p + lt * 1.7 * v) % 1
        r = .14 + .55 * f
        D.set(np.stack([.42 + r * np.cos(a), -.10 + r * np.sin(a), h0 + 1.43 + .20 * f], 1), .012 * g * (1 - f) + 1e-5)
        cam((lerp(-.9, .7, ease(u)), lerp(-3.1, -2.7, u), h0 + lerp(1.2, 1.45, u)), (.12, 0, h0 + lerp(1.05, 1.12, u)), 33, roll=lerp(-.05, .05, u) + .3 * j)
        return {}
    return anim


# ---------------------------------------------------------------- the farm under the ground (film 15)
def cave(k=1., seed=2., back=5.5):
    """A dark round room in the earth with roots. Returns the floor height function."""
    K.world((.020, .014, .006), 1)
    ea = K.pbr("ear", (.13, .055, .018), .95, bump=1.2, bscale=7, col2=(.24, .11, .03), cscale=1.4)
    n, m = 110, 60
    v = []
    for j in range(m):
        q = lerp(-.10, 1.0, j / (m - 1)) * PI
        for i in range(n):
            a = lerp(-.25, PI + .25, i / (n - 1))
            d = Vector((math.cos(a) * math.sin(q), math.sin(a) * math.sin(q), math.cos(q)))
            r = 1 + .16 * K.fbm(d.x * 2.2, d.y * 2.2, d.z * 2.2 + seed, 4)
            v.append((d.x * 5.2 * r, -1.2 + d.y * back * r, 1.6 + d.z * 2.6 * r))
    K.mesh("ear", v, [(j * n + i, (j + 1) * n + i, (j + 1) * n + i + 1, j * n + i + 1) for j in range(m - 1) for i in range(n - 1)], ea)
    fh = lambda x, y: .10 * K.fbm(x * .9, y * .9, seed, 3)
    nx, ny = 110, 80
    v = [(-6 + 12 * i / (nx - 1), -5 + 11 * j / (ny - 1)) for j in range(ny) for i in range(nx)]
    K.mesh("eaf", [(x, y, fh(x, y)) for x, y in v], [(j * nx + i, j * nx + i + 1, (j + 1) * nx + i + 1, (j + 1) * nx + i) for j in range(ny - 1) for i in range(nx - 1)], ea)
    q = random.Random(int(seed))
    rt = K.pbr("rtt", (.42, .24, .08), .85, bump=.5, bscale=16)
    for i in range(9):
        x, y = q.uniform(-3.6, 3.6), q.uniform(.8, 3.4)
        K.tube("rtt", [(x, y, 4.3), (x + q.uniform(-.3, .3), y, 3.2), (x + q.uniform(-.5, .5), y - .1, q.uniform(1.9, 2.8))], .07, rt, None, [1.6, .9, .2])
    K.light("AREA", (-2.6, -3.0, 3.2), 150 * k, (1, .66, .30), 1.4, (0, 1, .8)).visible_glossy = False
    K.light("AREA", (3.4, 1.2, 2.6), 110 * k, (.35, 1, .66), 1.6, (0, 1, .6)).visible_glossy = False
    return fh


def garden(pts, seed=1, n=26, s=1.):
    """Soft heaps of pale fungus: many round knobs on short stalks. Returns the emission material."""
    q = random.Random(seed)
    m = K.pbr("fng", (.72, .74, .22), .55, sss=.4, bump=.3, bscale=30, emit=(.60, 1, .14), es=.10)
    b0 = K.prim("ico_sphere", "fng", m, None, subdivisions=3, radius=1)
    b0.location = (0, 0, -9)
    for (x, y, z, R) in pts:
        for i in range(n):
            a, r = q.uniform(0, 6.3), R * math.sqrt(q.random())
            h = R * .75 * (1 - (r / R) ** 2) * q.uniform(.7, 1.1) + .03
            o = b0.copy()
            bpy.context.scene.collection.objects.link(o)
            o.location = (x + r * math.cos(a), y + .8 * r * math.sin(a), z + h)
            o.scale = (R * q.uniform(.10, .20) * s,) * 3
    for (x, y, z, R) in pts:
        K.prim("uv_sphere", "fng", m, None, loc=(x, y, z), scale=(R * .95, R * .76, R * .62), segments=40, ring_count=24)
    return m


class Ant:
    """A farmer ant along +x, .5 long: red-brown, big head with elbow feelers, six legs, a small leaf hat. walk(t, k)."""

    def __init__(self, s=1., hat=True):
        E = self.E = K.empty("ant", (0, 0, 0))
        E.scale = (s,) * 3
        c, d = K.pbr("an1", (.36, .085, .014), .28, coat=.8, bump=.15, bscale=30), K.pbr("an2", (.18, .045, .010), .3, coat=.8)
        K.prim("uv_sphere", "an", c, E, loc=(-.24, 0, .20), scale=(.145, .115, .115), segments=36, ring_count=24)
        K.prim("uv_sphere", "an", d, E, loc=(-.085, 0, .17), radius=.032, segments=20, ring_count=14)
        K.prim("uv_sphere", "an", c, E, loc=(.03, 0, .19), scale=(.105, .062, .066), segments=30, ring_count=20)
        H = self.H = K.empty("anh", (.15, 0, .23), E)
        K.prim("uv_sphere", "an", c, H, loc=(.05, 0, 0), scale=(.105, .115, .095), segments=36, ring_count=24)
        for t in (-1, 1):
            K.prim("uv_sphere", "an", K.pbr("anw", (.95, .90, .72), .2, coat=1.), H, loc=(.125, t * .052, .035), radius=.034, segments=24, ring_count=16)
            K.prim("uv_sphere", "an", Q.BLACK(), H, loc=(.152, t * .050, .036), radius=.018, segments=18, ring_count=12)
            K.tube("an", [(.145, t * .025, -.045), (.20, t * .055, -.055), (.225, t * .015, -.055)], .012, d, H, [1.3, 1., .5])
            K.tube("an", [(.10, t * .05, .075), (.14, t * .12, .20), (.27, t * .16, .17)], .009, d, H, [1.2, 1., .7])
        self.L = []
        for i, x in enumerate((.09, .03, -.03)):
            for t in (-1, 1):
                e = K.empty("anl", (x, t * .05, .18), E)
                dx = (.13, .0, -.15)[i]
                K.tube("an", [(0, 0, 0), (dx * .5, t * .13, .10), (dx, t * .20, -.05), (dx * 1.25, t * .25, -.18)], .013, d, e, [1.4, 1.1, .8, .5])
                self.L.append((e, i, t))
        if hat:
            st = K.pbr("ahs", (.80, .56, .16), .85, bump=.9, bscale=60)
            V.lathe("ah", [(.165, .085), (.16, .080), (.085, .095), (.08, .155), (.045, .175), (0, .178)], st, H, n=40)
            K.prim("torus", "ah", K.pbr("ahb", (.55, .10, .015), .6), H, loc=(0, 0, .102), major_radius=.082, minor_radius=.009, major_segments=40)

    def walk(self, t, k=1., look=0.):
        for e, i, s in self.L:
            p = 9 * t + PI * ((i + (s > 0)) % 2)
            e.rotation_euler = (.16 * s * max(0, math.cos(p)) * k, 0, .30 * math.sin(p) * k)
        self.H.rotation_euler = (.05 * math.sin(t * 5) * k, .06 * math.sin(t * 7) * k, look)


def s_farm(S, T):
    """And in the next film... a farm sixty-six million years old! We sink through a dark shaft between roots, and below it opens: a hall with pale glowing gardens in round beds, terrace behind terrace."""
    fh = cave(1.1)
    P = [(-1.5, .6, .0, .62), (.3, 1.4, .05, .70), (1.9, .5, .0, .60), (-2.6, 2.0, .2, .62), (-.7, 2.7, .3, .66), (1.4, 2.6, .25, .62), (3.0, 1.9, .15, .60), (-.2, -.5, -.02, .42)]
    m = garden(P)
    n = 120
    D = W.Dots(n, (.80, 1, .40), 2.4, "spo")
    q = np.random.default_rng(2)
    X = q.uniform((-3.5, -1, .1), (3.5, 3.4, 3), (n, 3))
    f = q.uniform(0, 6.3, n)
    ea = K.pbr("ear2", (.10, .045, .015), .95, bump=1.2, bscale=5)
    K.prim("torus", "shf", ea, None, loc=(0, -2.2, 3.7), major_radius=1.55, minor_radius=.95, major_segments=60, minor_segments=30)

    def anim(t, lt, u):
        m.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"].default_value = lerp(.02, .22, seg(u, .25, .75)) * (1 + .15 * math.sin(lt * 2))
        D.set(X + np.stack([.15 * np.sin(f + lt), .1 * np.cos(f + lt), .2 * np.sin(f * 2 + lt * .6)], 1), .012 * seg(u, .3, .8) * np.ones(n) + 1e-5)
        e = ease(u)
        cam((lerp(.5, -.9, e), lerp(-2.7, -3.6, e), lerp(4.4, 1.7, e)), (0, lerp(.2, 1.4, e), lerp(.4, .7, e)), lerp(26, 24, e), roll=lerp(.22, -.04, e))
        return {}
    return anim


def s_who(S, T):
    """And who planted it? There was no human! He sticks head down out of a hole in the ceiling between two roots, helmet askew, and lights over the beds with a lamp; a small shadow with feelers runs over the wall behind him."""
    fh = cave(1.25, 5.)
    garden([(-1.3, .8, 0, .62), (1.2, .9, 0, .66), (.0, 2.0, .1, .7), (2.8, 1.9, .1, .6), (-2.7, 2.1, .1, .6)], 4)
    b = L.burghi()
    b.scale = (1.0,) * 3
    LI = K.light("SPOT", (0, 0, 0), 260, (1, .80, .42), .1, (0, 1, 0), None, 46, .5)
    LI.visible_glossy = False
    AN = [Ant(.9) for _ in range(2)]
    dk = K.pbr("shd", (.012, .006, .003), 1.)
    for o in [o for a in AN for o in a.E.children_recursive if o.type in ("MESH", "CURVE")]:
        o.data.materials.clear()
        o.data.materials.append(dk)

    def anim(t, lt, u):
        s = .10 * math.sin(lt * 1.8)
        bu(T, t, lt, b, look=(.5 * math.sin(lt * 1.6), .35), wide=.9, brow=.8, arms=(2.3, 2.0 + .3 * math.sin(lt * 2)), blink=lt - 1.4)
        L.visor(0)
        b.rotation_euler = (0, PI + s, .3 * math.sin(lt * 1.2))                                            # hangs head down
        b.location = (1.6 * math.sin(s), .1, 3.05 + .05 * math.sin(lt * 3))
        x = 1.6 * math.sin(lt * 1.3)
        LI.location = (.3, -.3, 1.75)
        LI.rotation_euler = (Vector((x, 1.4, .0)) - Vector(LI.location)).to_track_quat("-Z", "Y").to_euler()
        for i, a in enumerate(AN):
            a.walk(t + i * .3, 1)
            a.E.location, a.E.rotation_euler = (lerp(-3.4, 3.2, seg(u, .15, .95)) - .75 * i, 2.75, 1.55 + .25 * math.sin(lt)), (PI / 2, 0, .06)
        cam((lerp(-1.2, .8, u), lerp(-3.4, -3.0, u), lerp(1.2, 1.5, u)), (0, .4, lerp(1.55, 1.75, u)), 27, roll=lerp(-.08, .08, u))
        return {}
    return anim


def s_ants(S, T):
    """It was planted by farmers... each of them has six legs! Out of the dark tunnel they come: straw hats, green pieces of leaf like sails over their heads; one stops, looks at us, lifts its hat... and the whole column walks on over the lens."""
    fh = cave(1.3, 7.)
    garden([(-2.0, 1.6, 0, .66), (1.9, 1.7, 0, .7), (.0, 2.6, .1, .7), (-3.0, .3, 0, .5), (2.9, .2, 0, .5)], 6)
    lf = K.pbr("lfs", (.06, .34, .03), .45, coat=.4, sss=.2, bump=.3, bscale=14)
    A = []
    q = random.Random(4)
    for i in range(9):
        a = Ant(1.25)
        e = K.empty("sal", (.16, 0, .42), a.E)
        n = 12
        o = K.mesh("lfs", [(0, 0, 0)] + [((.17 + .05 * math.sin(3 * x + i)) * math.cos(x), .02 * math.sin(2 * x), .15 + (.21 + .04 * math.sin(2 * x + i)) * math.sin(x)) for x in np.linspace(0, 2 * PI, n, endpoint=False)], [(0, 1 + j, 1 + (j + 1) % n) for j in range(n)], lf, e, False)
        o.modifiers.new("t", "SOLIDIFY").thickness = .010
        e.rotation_euler = (0, -.35, q.uniform(.4, 1.1))
        A.append((a, e, q.uniform(-.1, .1)))

    def anim(t, lt, u):
        st = seg(u, .42, .46) - seg(u, .78, .82)
        for i, (a, e, d) in enumerate(A):
            lead = i == 0
            s = lt * .62 - .72 * i + 1.0
            if lead:
                s = lt * .62 + 1.0 - .62 * lt / max(u, 1e-3) * min(.36, max(0, u - .42))
            y = 2.7 - s if s < 2.2 else .5 - (s - 2.2) * .9
            x = .55 * math.sin((s + .3) * 1.5) + d + (.42 if not lead else 0) * seg(s, 1.6, 2.4)
            dx = .55 * 1.5 * math.cos((s + .3) * 1.5)
            a.E.location = (x, y, fh(x, y) - .005)
            a.E.rotation_euler = (0, 0, math.atan2(-1, dx) + (.5 * st if lead else 0))
            a.walk(t + i * .21, 1 - (st if lead else 0), .0)
            a.E.scale = (max(1e-3, 1.25 * seg(s, -.2, .1)),) * 3
            e.rotation_euler.x = .10 * math.sin(t * 6 + i)
            if lead:
                a.H.rotation_euler = (.25 * st * math.sin(lt * 4), -.22 * st, 0)
        cam((lerp(.9, -.35, ease(u)), lerp(-2.3, -1.75, ease(u)), lerp(.85, .62, u)), (lerp(.1, 0, u), .6, lerp(.42, .40, u)), 30, roll=lerp(-.08, .06, u))
        return {}
    return anim
