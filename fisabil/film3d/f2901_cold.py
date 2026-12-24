"""FILM 29, scene 1: the pot boils on a cold stove, then on the fridge; a kitchen without a cook.

Lines: 0 B I put the fire out and the pot still boils | 1 Z put it somewhere cold | 2 B I put it on the fridge! it still boils! | 3 Z this happened once before, about two billion years ago | 4 B who was the cook? | 5 Z nobody; there was no cook on Earth, not even a fish | 6 B a pot without fire, a kitchen without a cook?! | 7 Z and its story began with a theft | 8 B a theft?! where is my coat?"""
import math
import random

try:
    import bpy
    import cast as C
    import clinic as M
    import scute as Y
    import frost as X
    import cellar as U
    import cola as CO
    import oklo as U
    import f2807_album as E7
    import grove as GR
    import sea5 as Z5
    import lost as O
    import neigh as G
    import godwit as P
    import island as N
    import store as I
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
    mat = R.mat
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
SOURCES = [(3, 3, "Scientific American")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f
    return [dict(t0=0, f=live(s_knob)), dict(t0=w(0) - .3, f=live(s_off)), dict(t0=w(1) - .3, f=live(s_cool)), dict(t0=w(2) - .3, f=live(s_fridge)), dict(t0=w(3) - .3, f=live(s_before)), dict(t0=g(3, .52), f=live(s_earth)),
            dict(t0=w(4) - .3, f=live(s_who)), dict(t0=w(5) - .3, f=live(s_nobody)), dict(t0=w(6) - .3, f=live(s_ghost)), dict(t0=w(7) - .3, f=live(s_theft)), dict(t0=w(8) - .3, f=live(s_coat))]


def s_knob(S, T):
    """A lid dances; the knob clicks: off, off, off. An orange claw turns the ivory knob to zero again and again, up there the lid goes on dancing."""
    P.kitchen(.6, win=None)
    kn = U.stove()
    p = U.Pot((0, 1.72, .89))
    c = K.empty("clw", (0, 0, 0))
    K.tube("clw", [(.10, -.75, -.30), (.05, -.42, -.10), (0, -.13, 0)], .030, G.INK(), c)
    K.prim("uv_sphere", "clw", O.IVOR(), c, loc=(0, -.13, 0), radius=.052, segments=30, ring_count=20)
    for s in (-1, 1):
        K.tube("clw", [(s * .02, -.11, 0), (s * .075, -.06, .02), (s * .045, .0, .01)], .020, G.SAFF(), c)

    def anim(t, lt, u):
        p.set(t, 1.)
        k = sum(ease(seg(u, a, a + .10)) for a in (.18, .42, .66))
        back = sum(ease(seg(u, a, a + .08)) for a in (.31, .55))
        a = -.9 * (k - back)
        kn[0].rotation_euler.y = a
        c.location, c.rotation_euler = (.40, 1.265, .70), (0, a, 0)
        cam((lerp(.75, .10, ease(u)), lerp(.30, -.10, u), lerp(.72, 1.15, u)), (lerp(.36, .08, ease(u)), 1.6, lerp(.74, 1.05, ease(u))), 26, roll=lerp(.07, -.05, u))
        return {}
    return anim


def s_off(S, T):
    """Ziad! I put the fire out. And the pot is still boiling! Burghi bends down, looks under the pot with a candle's distance of nothing: no flame; back up; the lid jumps, he jumps."""
    P.kitchen(.85, win=None)
    U.stove()
    p = U.Pot((0, 1.72, .89))
    b = U.burghi("plain")

    def anim(t, lt, u):
        p.set(t, 1.)
        d = seg(u, .22, .34) * (1 - seg(u, .52, .60))
        j = abs(math.sin(PI * seg(u, .60, .72)))
        bu(T, t, lt, b, -.72, 1.22, lerp(.75, .55, u), z=.16 * j, look=(.8, lerp(.1, .5, d) - .3 * j), wide=.4 + .7 * j, brow=-.6, tilt=.34 * d, arms=(1.0 + j, 1.35 + .9 * j), blink=lt - .8)
        cam((lerp(.55, -.35, u), lerp(-1.15, -.95, u), lerp(1.15, 1.42, u)), (lerp(-.25, -.15, u), 1.5, 1.12), 21, roll=lerp(.05, -.05, u))
        return {}
    return anim


def s_cool(S, T):
    """Put it somewhere cold. Ziad does not look up from his plate: a piece of cake on a fork."""
    P.kitchen(.8, win=1.55)
    z = P.ziad((.10, 1.55, 0), .15)
    P.table(.1, .95, .63)
    c = U.Cake(.26, .13, 26, (.18, .90, .665), cut=1.1)
    c.E.rotation_euler.z = -1.2

    def anim(t, lt, u):
        k = ease(seg(u, .15, .45))
        zi(T, t, z, (.44, -.46, .98, -.2, .4), (-.24, lerp(-.46, -.34, k), lerp(.98, 1.32, k), -.5, .4), 1, yaw=.10 - .2 * k, pitch=.16 - .12 * k, brows=.15, blink=lt - 1.0)
        cam((lerp(-.65, -.10, u), lerp(-1.05, -.75, u), 1.40), (.08, 1.3, 1.22), 22, roll=lerp(-.04, .04, u))
        return {}
    return anim


def s_fridge(S, T):
    """I put it on the fridge! And it is still boiling! The pot on top of the green fridge, steam up to the ceiling, frost at the door; Burghi on a stool with both arms up."""
    P.kitchen(.85, win=None)
    E, D = U.fridge((.45, 1.95, 0), -.06, 1.05)
    p = U.Pot((.45, 2.0, 1.31), .95)
    b = U.burghi("plain")
    K.prim("cylinder", "stl", O.WOOD(1), None, loc=(-.55, 1.62, .33), radius=.28, depth=.05, vertices=60, bevel=.012)
    for a in range(4):
        K.tube("stl", [(-.55 + .22 * math.cos(a * PI / 2 + .7), 1.62 + .22 * math.sin(a * PI / 2 + .7), .32), (-.55 + .27 * math.cos(a * PI / 2 + .7), 1.62 + .27 * math.sin(a * PI / 2 + .7), 0)], .02, O.WOOD(0), None)

    def anim(t, lt, u):
        p.set(t, 1., 1.6)
        D.rotation_euler.z = -.06 * abs(math.sin(9 * t)) * (u > .5)
        E.rotation_euler.z = -.06 + .02 * math.sin(31 * t) * (u > .5)
        q = abs(math.sin(6.5 * lt))
        bu(T, t, lt, b, -.55, 1.62, .45, z=.36 + .05 * q, look=(.7, .5), wide=.8, brow=-.7, tilt=.05 * math.sin(6.5 * lt), arms=(2.3 + .4 * q, 2.5 - .3 * q), blink=lt - 1.1)
        cam((lerp(-.85, .55, ease(u)), lerp(-1.35, -1.0, u), lerp(.80, 1.30, u)), (.0, 1.7, lerp(1.15, 1.30, u)), 19, roll=lerp(-.07, .06, u))
        return {}
    return anim


def s_before(S, T):
    """This happened once before. Ziad beside the fridge, his face lit from the pot, the kitchen lamp goes low; his fork is still in his hand."""
    P.kitchen(.42, win=None)
    U.fridge((.85, 1.95, 0), -.10, 1.05)
    p = U.Pot((.85, 2.0, 1.31), .95)
    z = P.ziad((-.10, 1.62, 0), .10)
    l = K.light("POINT", (.55, 1.35, 1.75), 9, (1, .52, .14), .3)

    def anim(t, lt, u):
        p.set(t, .8)
        l.data.energy = 9 + 3 * math.sin(7 * t)
        zi(T, t, z, (.34, -.30, lerp(1.0, 1.34, ease(seg(u, .2, .5))), -.6, .4), (-.28, -.14, .92, -.1, .6), 1, yaw=lerp(.30, -.05, ease(seg(u, .4, .7))), pitch=-.05, brows=.4, blink=lt - 1.0)
        cam((lerp(-.70, -.15, u), lerp(-.75, -.30, ease(u)), lerp(1.35, 1.48, u)), (lerp(.12, .0, u), 1.6, 1.46), 22, roll=lerp(-.05, .03, u))
        return {}
    return anim


def s_earth(S, T):
    """...about two billion years ago! The kitchen is gone: a round old Earth, copper and jade without a tree, in one place a tiny amber light opens, closes, opens."""
    P.air("nite27", .7, (0, 3, 1.3))
    n, h = 260, 130
    a, b_ = np.meshgrid(np.linspace(0, 2 * PI, n), np.linspace(0, PI, h))
    X_, Y_, Z_ = np.sin(b_) * np.cos(a), np.sin(b_) * np.sin(a), np.cos(b_)
    H_ = np.sin(2.1 * X_ + 1.3 * np.sin(2.7 * Z_)) * np.cos(2.4 * Y_ + 1) + .5 * np.sin(5 * X_ + 2 * Y_) * np.sin(4.6 * Z_ + 1) + .25 * np.sin(11 * X_ + 3 * Z_) * np.sin(10 * Y_)
    E = K.empty("eth", (.0, 3.4, 1.35))
    R_ = 1.25 * (1 + .022 * np.clip(H_ - .28, 0, .5))
    K.mesh("eth", np.stack([R_ * X_, R_ * Y_, R_ * Z_], -1).reshape(-1, 3), U.grid(n, h), K.pbr("o_lnd", (.38, .17, .06), .85, bump=1., bscale=9, col2=(.24, .095, .035), cscale=5), E)
    K.prim("uv_sphere", "eth", K.pbr("o_oce", (.02, .24, .17), .12, coat=1.), E, radius=1.2538, segments=120, ring_count=70)
    K.prim("uv_sphere", "eth", K.pbr("o_atm", (.35, .85, .55), .5, alpha=.07, emit=(.3, .9, .55), es=.05), E, radius=1.32, segments=90, ring_count=50)
    d = K.empty("dot", (0, 0, 0), E)
    mk = K.pbr("o_dot", U.AMB, .4, emit=U.AMB, es=5.)
    dt = K.prim("uv_sphere", "dot", mk, d, loc=(.22, -1.225, .16), radius=.030, segments=24, ring_count=16)
    l = K.light("POINT", (.22, -1.48, .16), 0, U.AMB, .1)
    l.parent = d
    O.stars(500, 4, 50.)
    K.light("AREA", (-3.4, -1.0, 3.4), 420, (1, .80, .50), 1.4, (0, 3.4, 1.3)).visible_glossy = False

    def anim(t, lt, u):
        E.rotation_euler = (.15, 0, lerp(-1.1, .05, ease(u)))
        p = U.cycle(lt, .45, 1.1) if u > .25 else 0
        dt.scale = (max(.001, p),) * 3
        l.data.energy = 7 * p
        cam((lerp(-.5, .15, u), lerp(-1.8, -.2, ease(u)), 1.40), (lerp(0, .12, u), 3.2, 1.40), 26, roll=lerp(.10, -.06, u))
        return {}
    return anim


def s_who(S, T):
    """And who was the cook? Burghi with a spoon like a microphone, very near to us."""
    P.kitchen(.85, win=1.55)
    b = U.burghi("plain")
    s = P.spoon((0, 0, 0))
    s = s[0] if isinstance(s, tuple) else s

    def anim(t, lt, u):
        bu(T, t, lt, b, .0, 1.35, lerp(-.35, .1, u), look=(.1, .1), wide=.4, brow=.5, tilt=.08, arms=(1.0, 1.9), blink=lt - .6)
        s.location, s.rotation_euler = (.33, .93, 1.12), (.9, .2, .3)
        cam((lerp(.45, .05, u), lerp(-.85, -.55, u), lerp(1.10, 1.25, u)), (.03, 1.3, 1.12), 22, roll=lerp(.05, -.03, u))
        return {}
    return anim


def s_nobody(S, T):
    """Nobody. There was no cook on Earth, not even a fish. Outside the kitchen window: bare copper hills and jade water; Ziad opens the window, a bubble rises in the still sea: that is all."""
    P.kitchen(.8, win=.35, look="dusk27")
    sea = P.Sea(-.55, col=K.pbr("o_sea1", (.010, .15, .095), .06, coat=1., sss=.1))
    q = random.Random(5)
    rk = K.pbr("o_hil", (.36, .16, .06), .95, bump=1.2, bscale=4, col2=(.24, .10, .035), cscale=2)
    for i in range(16):
        x = -9 + 1.25 * i + q.uniform(-.4, .4)
        K.prim("ico_sphere", "hil", rk, None, loc=(x, q.uniform(10, 15), -.8), scale=(q.uniform(1.0, 2.2), 1.2, q.uniform(1.4, 3.2)), subdivisions=5)
    z = P.ziad((-.42, 1.55, 0), -.5 + PI * .80)
    bb = CO.Bub(12, .9, .06, .5, 3)

    def anim(t, lt, u):
        sea.set(t, .12, .1)
        bb.set(t, (.55, 5.2, .55), 1.)
        zi(T, t, z, (.30, -.30, 1.08, -.4, .4), (-.30, -.24, 1.02, -.3, .4), 1, yaw=lerp(.5, -.45, ease(seg(u, .35, .6))), pitch=.0, brows=.3, blink=lt - 1.2)
        cam((lerp(.75, .25, u), lerp(-1.05, -.50, ease(u)), lerp(1.45, 1.55, u)), (lerp(.10, .25, u), 2.2, 1.45), 23, roll=lerp(.05, -.04, u))
        return {}
    return anim


def s_ghost(S, T):
    """A pot without fire, and a kitchen without a cook?! An empty chef's hat floats over the pot, a spoon stirs all by itself; Burghi hides behind his own bow tie."""
    P.kitchen(.55, win=None)
    U.stove((.55, 1.85, 0))
    p = U.Pot((.55, 1.82, .89), 1., lid=False)
    iv = K.pbr("o_chf", (.84, .76, .58), .85, bump=.15, bscale=30, sss=.1)
    H = K.empty("hat", (0, 0, 0))
    V.lathe("och", [(.20, 0), (.21, .01), (.21, .14), (.20, .15), (.19, .14), (.19, .01)], iv, H, n=80)
    for i in range(9):
        a = 2 * PI * i / 9
        K.prim("ico_sphere", "och", iv, H, loc=(.125 * math.cos(a), .125 * math.sin(a), .22), scale=(.10, .10, .11), subdivisions=4)
    K.prim("ico_sphere", "och", iv, H, loc=(0, 0, .27), scale=(.14, .14, .10), subdivisions=4)
    sp = K.empty("spn", (0, 0, 0))
    K.tube("spn", [(0, 0, 0), (0, 0, .62)], .016, O.WOOD(1), sp)
    b = U.burghi("plain")

    def anim(t, lt, u):
        p.set(t, 1.)
        a = 4.2 * t
        sp.location, sp.rotation_euler = (.55 + .10 * math.cos(a), 1.82 + .10 * math.sin(a), 1.10), (.20 * math.sin(a), .20 * math.cos(a), 0)
        H.location, H.rotation_euler = (.55 + .04 * math.sin(1.7 * t), 1.82, 1.82 + .04 * math.sin(2.3 * t)), (.1, .12 * math.sin(1.7 * t), .3)
        k = seg(u, .5, .72)
        bu(T, t, lt, b, lerp(-.62, -.80, k), 1.25, .5, look=(.8, .4), wide=.8, brow=-1, tilt=-.10 * k, arms=(1.0 + .5 * k, 1.5 + .4 * k), blink=lt - .9)
        cam((lerp(.45, -.25, u), lerp(-1.15, -.90, u), lerp(1.55, 1.40, u)), (lerp(.05, -.05, u), 1.6, 1.28), 20, roll=lerp(-.06, .06, u))
        return {}
    return anim


def s_theft(S, T):
    """And its story began with a theft. Ziad very near, a spoon catches the light; behind him the shadow of a hand takes a raisin from the cake on the table."""
    P.kitchen(.5, win=None)
    z = P.ziad((-.28, 1.35, 0), .12)
    P.table(.75, 1.75, .63, .55)
    c = U.Cake(.26, .13, 22, (.75, 1.70, .665))
    c.glow(.6)
    dk = K.pbr("o_shd", (.010, .016, .011), .95)
    h = K.empty("shh", (0, 0, 0))
    K.tube("shh", [(1.2, .3, .7), (.6, .15, .42), (.16, 0, .16)], .055, dk, h, [1.5, 1.2, .9])
    K.prim("ico_sphere", "shh", dk, h, loc=(.09, 0, .12), scale=(.10, .07, .07), subdivisions=4)
    for a in (-.05, .0, .05):
        K.tube("shh", [(.04, a, .10), (-.05, a, .07), (-.07, a * .5, -.02)], .020, dk, h, [1, .9, .6])
    r = K.prim("ico_sphere", "rsn", K.pbr("o_rz9", (.4, .11, .015), .35, emit=U.AMB, es=1.2), h, loc=(-.06, 0, -.04), scale=(.030, .022, .020), subdivisions=3)

    def anim(t, lt, u):
        k = ease(seg(u, .15, .45)) * (1 - ease(seg(u, .62, .90)))
        h.location = (lerp(1.75, .72, k), 1.62, lerp(1.30, .88, k))
        r.scale = (.030, .022, .020) if u > .53 else (.0001,) * 3
        zi(T, t, z, None, (-.26, -.40, 1.18, -.6, .3), 1, yaw=lerp(-.05, .08, u), brows=.5, blink=lt - .9)
        cam((lerp(-.10, .28, u), lerp(-.55, -.25, u), 1.42), (lerp(-.10, .10, u), 1.4, 1.32), 23, roll=lerp(.03, -.04, u))
        return {}
    return anim


def s_coat(S, T):
    """A theft?! Where is my coat? Things fly out of a cupboard: a sock, a boot, an umbrella, the duck; then the hat lands on his head."""
    P.kitchen(.85, win=None)
    K.prim("cube", "cpb", O.WOOD(1), None, loc=(.78, 2.15, 1.0), scale=(.50, .32, 1.0), size=2, bevel=.02)
    K.prim("cube", "cpb", G.INK(), None, loc=(.78, 1.86, 1.0), scale=(.42, .05, .90), size=2)
    for s in (-1, 1):
        d = K.empty("cpd", (.78 + s * .48, 1.82, 0))
        K.prim("cube", "cpb", mat("g_dgr", (.030, .20, .13), .4, coat=.7), d, loc=(-s * .23, -.02, 1.0), scale=(.23, .02, .92), size=2, bevel=.012)
        d.rotation_euler.z = s * 1.9
    b = U.burghi("sleuth")
    hat = bpy.data.objects["oht"]
    hs = [o for o in bpy.data.objects if o.name.startswith("oht")]
    base = [o.location.copy() for o in hs]
    d = O.duck(.9)
    th = [d]
    so = K.empty("sck", (0, 0, 0))
    K.tube("sck", [(0, 0, .22), (0, 0, .02), (.03, -.06, -.04), (.05, -.16, -.05)], .055, G.SAFF(), so, [1.05, 1, 1.05, .8])
    bo = K.empty("bot", (0, 0, 0))
    K.tube("bot", [(0, 0, .30), (0, 0, .05), (.0, -.07, -.02), (0, -.20, -.03)], .075, O.WOOD(1), bo, [1.1, 1, 1.05, .85])
    pn = U.plate(None, (0, 0, 0), 1.)
    th += [so, bo, pn]

    def anim(t, lt, u):
        for i, o in enumerate(th):
            f = seg(u, .06 + .13 * i, .50 + .13 * i)
            s = (-1) ** i
            o.location = (.78 + s * (.15 + 1.5 * f) - .45 * f, 1.75 - 1.25 * f, 1.0 + 1.6 * f - 2.4 * f * f)
            o.rotation_euler = (5 * f + i, 3 * f * s, 4 * f)
            o.scale = (.0001,) * 3 if f <= 0 else ((.9,) * 3 if i == 0 else (1,) * 3)
        k = seg(u, .66, .82)
        for o, p in zip(hs, base):
            o.location = p + Vector((0, 0, .9 * (1 - k * k) + .05 * math.sin(PI * seg(u, .82, .92))))
        bu(T, t, lt, b, -.42, 1.40, lerp(.7, .0, seg(u, .55, .75)), look=(lerp(.7, .0, seg(u, .55, .75)), .15), wide=.3, brow=lerp(-.3, .9, seg(u, .7, .85)), tilt=.06 * math.sin(9 * lt), arms=(1.2 + .3 * math.sin(11 * lt), 1.5 + .3 * math.cos(11 * lt)), blink=lt - .8)
        cam((lerp(.35, -.30, u), lerp(-1.35, -.85, ease(u)), 1.30), (lerp(.18, -.25, ease(u)), 1.5, lerp(1.10, 1.28, u)), 20, roll=lerp(.06, -.05, u))
        return {}
    return anim
