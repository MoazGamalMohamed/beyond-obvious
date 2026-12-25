"""FILM 30, scene 15: and who is ticking in my soup?

Lines: 0 B but... who is ticking in my soup? | 1 Z this is your watch, Burghi! | 2 B I was washing it! | 3 Z I shall buy you a washing machine | 4 B and the little scholar? | 5 Z he was not little. His name was lost... and his box stayed | 6 Z and you, what do you put into a box, for people to find after two thousand years? | 7 B I put my spoon! and the electricity bill! | 8 Z follow us; for in the next film... a wave as high as a house, they said it was a lie! | 9 B a wave? here? in the kitchen? | 10 B Ziad... why is the soup rising?!"""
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
    import oklo as OK
    import bronze as Z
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
R1, R2 = (.30, -.20, .95, -.2, .6), (-.30, -.20, .95, -.2, .6)      # hands at rest
from f3001_soup import SOUP, Rings  # noqa: E402
SOURCES = []


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f
    return [dict(t0=0, f=live(s_back)), dict(t0=w(0) - .3, f=live(s_who)), dict(t0=w(1) - .3, f=live(s_watch)), dict(t0=w(2) - .3, f=live(s_wash)), dict(t0=w(3) - .3, f=live(s_buy)), dict(t0=w(4) - .3, f=live(s_little)),
            dict(t0=w(5) - .3, f=live(s_name)), dict(t0=g(5, .55), f=live(s_box)), dict(t0=w(6) - .3, f=live(s_you)), dict(t0=w(7) - .3, f=live(s_spoon)), dict(t0=w(8) - .3, f=live(s_follow)), dict(t0=g(8, .42), f=live(s_wave)),
            dict(t0=w(9) - .3, f=live(s_here)), dict(t0=w(10) - .3, f=live(s_rise))]


def watch(s=1., par=None):
    """A round steel... gold wrist watch, dial to -y. Returns (E, set(t))."""
    E = K.empty("wat", (0, 0, 0), par)
    E.scale = (s,) * 3
    K.prim("cylinder", "wat", O.GOLD(), E, rot=(PI / 2, 0, 0), radius=.10, depth=.035, vertices=80, bevel=.008)
    K.prim("cylinder", "wat", O.IVOR(), E, loc=(0, -.018, 0), rot=(PI / 2, 0, 0), radius=.086, depth=.006, vertices=80)
    for i in range(12):
        a = 2 * PI * i / 12
        K.prim("cube", "wat", Z.NAVY(), E, loc=(.072 * math.sin(a), -.022, .072 * math.cos(a)), rot=(0, a, 0), scale=(.003, .001, .008), size=2)
    H = []
    for l_, w_, m in ((.045, .005, Z.NAVY()), (.066, .0035, Z.NAVY()), (.072, .0018, Z.TERRA())):
        h = K.empty("wah", (0, -.024 - .002 * len(H), 0), E)
        K.prim("cube", "wah", m, h, loc=(0, 0, l_ / 2), scale=(w_, .001, l_ / 2), size=2)
        H.append(h)
    for q in (-1, 1):
        for i in range(4):
            K.prim("cube", "wat", K.pbr("z_str", (.30, .13, .05), .7, bump=.4, bscale=30), E, loc=(0, .012 + .018 * i, q * (.115 + .035 * i)), rot=(q * .35 * i, 0, 0), scale=(.038 - .003 * i, .007, .020), size=2, bevel=.004)

    def f(t):
        H[0].rotation_euler.y, H[1].rotation_euler.y = 5.2 + .01 * t, 1.1 + .1 * t
        k = t % 1
        H[2].rotation_euler.y = 2 * PI * (int(t) + min(1, 8 * k) + .05 * math.exp(-12 * k) * math.sin(60 * k)) / 60
    return E, f


def s_back(S, T):
    """Tick. Tick. The night kitchen again; now the camera comes through the steam of nothing, low over the table edge to the pot; the box stands beside it, clean, shining."""
    Z.kitchen(.8)
    P.table(0, 1.35, .63, .95)
    p = OK.Pot((.18, 1.35, .63), 1.05, lid=False, soup=SOUP, seed=30)
    r = Rings((.18, 1.35, .63), 1.05)
    x = Z.Box(.62)
    x.E.location, x.E.rotation_euler = (-.52, 1.40, .63), (0, 0, .25)

    def anim(t, lt, u):
        p.set(t, .10, 0)
        r.set(t)
        x.set(.4 + .3 * t, 2 + 2 * t, t, 0, 1)
        k = ease(u)
        cam((lerp(-1.35, .30, k), lerp(-.55, -.10, k), lerp(.80, 1.75, k)), (lerp(-.35, .10, k), 1.4, lerp(.92, .90, k)), 23, roll=lerp(.06, -.05, u))
        return {}
    return anim


def table(k=.95, x=.10, pot=1.):
    Z.kitchen(k, win=None)
    P.table(0, 1.25, .63, .90)
    p = OK.Pot((x, 1.25, .63), pot, lid=False, soup=SOUP, seed=30)
    return p, Rings((x, 1.25, .63), pot)


def s_who(S, T):
    """But... who is ticking in my soup? Burghi with a stethoscope on the pot."""
    p, r = table(1., .22)
    b = Z.burghi()
    K_ = K.tube("stt", [(.02, 1.02, .85), (-.02, 1.0, 1.0), (-.18, 1.12, 1.08), (-.30, 1.42, 1.18)], .010, G.INK(), None)
    K.prim("cylinder", "stt", O.BRASS(), None, loc=(-.075, 1.12, .84), rot=(0, PI / 2, .6), radius=.045, depth=.02, vertices=40, bevel=.005)

    def anim(t, lt, u):
        p.set(t, .10, 0)
        r.set(t)
        bu(T, t, lt, b, -.30, 1.75, .20, look=(.6, lerp(-.5, .1, seg(u, .5, .65))), wide=.6 + .3 * math.exp(-6 * (t % 1)), brow=-.6, tilt=.12, arms=(1.2, 1.6), blink=lt - .8)
        cam((lerp(.55, -.15, ease(u)), lerp(-.75, -.50, u), lerp(1.50, 1.35, u)), (-.02, 1.4, 1.02), 22, roll=lerp(-.04, .04, u))
        return {}
    return anim


def s_watch(S, T):
    """This is your watch, Burghi! Ziad lifts it out of the soup with two fingers; red drops; the hand goes tick."""
    p, r = table(1., .20)
    z = Z.ziad((-.42, 1.85, 0), .35)
    e_, w = watch(1.25)
    D = W.Dots(50, SOUP, .4, "drp")
    q = np.random.default_rng(2).random((50, 4))

    def anim(t, lt, u):
        p.set(t, .10, 0)
        k = ease(seg(u, .05, .42))
        zz = lerp(.88, 1.30, k)
        e_.location, e_.rotation_euler = (.12, 1.16, zz), (.05, .10 * math.sin(2.5 * t), .1)
        w(t)
        a = (q[:, 0] + 1.2 * t) % 1
        D.set(np.column_stack([.12 + .08 * (q[:, 1] - .5), 1.16 + .04 * (q[:, 2] - .5), zz - .15 - (zz - 1.05) * a ** 2]), .009 * (.3 + q[:, 3]) * (zz > 1.1) * (1 - .8 * u))
        zi(T, t, z, (.56, -.62, zz + .26, .2, .1), (-.30, -.19, .98, 1.05, .35), 1, yaw=lerp(.40, .05, seg(u, .55, .7)), brows=.5, tilt=.05, blink=lt - 1.)
        cam((lerp(-.35, .25, ease(u)), lerp(-.60, -.35, u), lerp(1.55, 1.42, u)), (.0, 1.5, lerp(1.10, 1.26, u)), 23, roll=lerp(.04, -.04, u))
        return {}
    return anim


def s_wash(S, T):
    """I was washing it! Burghi scrubs the watch with a dish brush in the soup, blows a bubble; the colander crooked, quite sure of himself."""
    p, r = table(1.05, .20)
    b = Z.burghi()
    e_, w = watch(1.1)
    br = K.empty("brs", (0, 0, 0))
    K.tube("brs", [(0, 0, 0), (.0, .0, .24)], .014, O.WOOD(0), br)
    for i in range(24):
        a, q = 2.4 * i, .035 * math.sqrt(i / 24)
        K.tube("brs", [(q * math.cos(a), q * math.sin(a), 0), (1.4 * q * math.cos(a), 1.4 * q * math.sin(a), -.06)], .004, Z.CREAM(), br)
    o = [K.prim("uv_sphere", "bbl", K.pbr("z_bb", (.9, .75, .35), .03, coat=1., alpha=.30), None, radius=1, segments=40, ring_count=26) for _ in range(6)]

    def anim(t, lt, u):
        p.set(t, .10, 0)
        w(t)
        s = math.sin(15 * lt)
        e_.location, e_.rotation_euler = (.22, 1.08, 1.10), (-.3, 0, .0)
        br.location, br.rotation_euler = (.24 + .05 * s, 1.02, 1.17), (.35, .25, 0)
        for i, q in enumerate(o):
            j = (i / 6 + .35 * t) % 1
            r_ = .015 + .05 * j * (.5 + .5 * ((i * 7) % 5) / 5)
            q.location, q.scale = (.25 + .35 * j * math.sin(2.4 * i), 1.15 - .2 * j, 1.05 + .75 * j), (r_, r_, r_)
        bu(T, t, lt, b, -.18, 1.72, .15, look=(lerp(.5, .0, seg(u, .5, .6)), lerp(-.4, .0, seg(u, .5, .6))), wide=.3, brow=.9, tilt=.07 * s, arms=(1.75, 1.95 + .1 * s), blink=lt - .6)
        cam((lerp(.45, -.10, u), lerp(-.65, -.45, u), lerp(1.45, 1.32, u)), (.04, 1.4, 1.12), 22, roll=lerp(-.04, .04, u))
        return {}
    return anim


def s_buy(S, T):
    """I shall buy you a washing machine. Ziad, hand on his forehead; behind the door glass in the kitchen block there is already one: in it turn plates, a shoe and the lamp."""
    Z.kitchen(1., win=None)
    z = Z.ziad((-.38, 1.75, 0), .22)
    m = K.empty("wsm", (.62, 2.05, 0))
    K.prim("cube", "wsm", Z.CREAM(), m, loc=(0, 0, .52), scale=(.40, .33, .52), size=2, bevel=.04)
    K.prim("torus", "wsm", O.BRASS(), m, loc=(0, -.34, .50), rot=(PI / 2, 0, 0), major_radius=.25, minor_radius=.028, major_segments=70)
    K.prim("cylinder", "wsm", K.pbr("z_drm", (.01, .04, .07), .2, coat=1.), m, loc=(0, -.325, .50), rot=(PI / 2, 0, 0), radius=.245, depth=.02, vertices=70)
    for i in range(3):
        K.prim("cylinder", "wsm", (Z.TERRA(), Z.NAVY(), O.GOLD())[i], m, loc=(-.24 + .13 * i, -.335, .92), rot=(PI / 2, 0, 0), radius=.032, depth=.03, vertices=30)
    d = K.empty("drm", (0, -.36, .50), m)
    K.prim("cylinder", "drm", O.IVOR(), d, loc=(.10, 0, .06), rot=(PI / 2, 0, 0), radius=.075, depth=.012, vertices=50)
    Z.gear(.07, 14, d, (-.10, 0, .05), O.GOLD(), .02, 4)
    K.prim("uv_sphere", "drm", Z.TERRA(), d, loc=(.0, 0, -.12), scale=(.11, .02, .045), segments=30, ring_count=20)

    def anim(t, lt, u):
        d.rotation_euler.y = 5 * t
        s = .008 * math.sin(40 * t)
        m.location.x = .62 + s
        k = ease(seg(u, .10, .30)) * (1 - ease(seg(u, .55, .72)))
        zi(T, t, z, (lerp(.36, .10, k), lerp(-.30, -.24, k), lerp(1.05, 1.60, k), -1., .1), (-.30, -.19, .98, 1.05, .35), 1, yaw=.12, pitch=.10 * k, tilt=.06, brows=-.3 + .9 * (1 - k), blink=lt - 1.)
        cam((lerp(-.45, .25, ease(u)), lerp(-.95, -.70, u), lerp(1.45, 1.32, u)), (.12, 1.8, 1.08), 21, roll=lerp(.04, -.04, u))
        return {}
    return anim


def s_little(S, T):
    """And the little scholar? Burghi quietly pushes a tiny chair and a tiny cup of tea in front of the open box."""
    Z.kitchen(.95, win=None)
    P.table(0, 1.25, .72, .90)
    x = Z.Box(.62)
    x.E.location, x.E.rotation_euler = (.42, 1.35, .72), (0, 0, -.2)
    b = Z.burghi()
    ch = K.empty("tch", (0, 0, 0))
    for a in (-1, 1):
        for c in (-1, 1):
            K.tube("tch", [(a * .035, c * .035, 0), (a * .035, c * .035, .08 if c < 0 else .19)], .006, O.WOOD(1), ch)
    K.prim("cube", "tch", Z.TERRA(), ch, loc=(0, 0, .085), scale=(.042, .042, .007), size=2, bevel=.003)
    K.prim("cube", "tch", O.WOOD(1), ch, loc=(0, .035, .165), scale=(.040, .004, .022), size=2, bevel=.002)
    cu = K.empty("tcp", (0, 0, 0))
    V.lathe("tcp", [(0, 0), (.016, 0), (.028, .024), (.030, .042), (.026, .042), (.022, .022), (0, .006)], O.IVOR(), cu, n=40)

    def anim(t, lt, u):
        x.set(.4 + .1 * t, 2 + t, t, 0, 1)
        k = ease(seg(u, .10, .55))
        ch.location, ch.rotation_euler = (lerp(-.05, .20, k), 1.02, .722), (0, 0, .5)
        cu.location = (lerp(-.22, .06, k), .98, .722)
        bu(T, t, lt, b, -.35, 1.72, .35, look=(.6, -.4), wide=.5, brow=-.6, tilt=.14, arms=(1.2, lerp(1.25, 1.55, k)), blink=lt - .8)
        cam((lerp(-.40, .15, ease(u)), lerp(-.60, -.30, u), lerp(1.40, 1.25, u)), (.02, 1.3, .98), 23, roll=lerp(.04, -.04, u))
        return {}
    return anim


def s_name(S, T):
    """He was not little. His name was lost... The dark shape of the scholar, as high as the night over the island; made of stars; the wind takes the stars away one by one."""
    Z.air("deep30" if False else "nav30", .7)
    se = Z.island(.8, "nav30", 9.)
    q = np.random.default_rng(12)
    P_ = []
    for (cx, cz, a, c, n) in ((0, 5.05, .62, .80, 320), (0, 4.35, .42, .55, 160), (0, 1.9, 1.75, 1.9, 900), (1.6, 2.7, .75, .28, 150)):
        r, f = np.sqrt(q.random(n)) ** .6, 2 * PI * q.random(n)
        P_.append(np.column_stack([cx + a * r * np.cos(f), 0 * r + 8., cz + c * r * np.sin(f)]))
    P_ = np.concatenate(P_)
    n = len(P_)
    r = q.random((n, 4))
    D = W.Dots(n, (1, .84, .50), 2., "scs")

    def anim(t, lt, u):
        se.set(t, 0, .3)
        k = np.clip((u - .35 - .45 * r[:, 0]) / .30, 0, 1)
        X_ = P_ + np.column_stack([3.6 * k ** 1.6 * (1 + r[:, 1]), 0 * k, 1.4 * k * r[:, 2] + .15 * np.sin(8 * k + 6 * r[:, 3])])
        D.set(X_, .030 * (.35 + r[:, 3]) * (1 - .9 * k) * (.75 + .25 * np.sin(4 * t + 30 * r[:, 1])) * min(1, 5 * u + .2))
        cam((lerp(-.9, .7, ease(u)), lerp(-3.4, -2.8, u), lerp(1.0, 1.5, u)), (.1, 8., lerp(2.9, 3.1, u)), 19, roll=lerp(-.04, .03, u))
        return {}
    return anim


def s_box(S, T):
    """...and his box stayed. On a rock by the sea under the last star the box runs; the sun hand turns; the light goes on in its front."""
    se = Z.island(.95, "nav30", 9.)
    Z.lamps(.8, (0, 2.2, 1.1), .6)
    rk = np.meshgrid(np.linspace(0, 2 * PI, 70), np.linspace(0, 1, 30))
    a, b = rk
    r = 1.1 * b ** .6 * (1 + .18 * CO.noise(3 * np.cos(a), 3 * np.sin(a), 4))
    K.mesh("rck", np.stack([r * np.cos(a), 2.3 + .7 * r * np.sin(a), .62 - .75 * b ** 3 + .04 * CO.noise(6 * a, 6 * b, 6)], -1).reshape(-1, 3), OK.grid(70, 30), K.pbr("z_rck", (.50, .30, .12), .9, bump=1.3, bscale=4, col2=(.26, .24, .11), cscale=1.1), None)
    x = Z.Box(.95)
    x.E.location = (0, 2.25, .60)
    l = K.light("POINT", (0, 1.6, 1.35), 0, Z.AMB, .08)

    def anim(t, lt, u):
        se.set(t, 0, .4)
        x.set(.4 + .5 * t, 2 + 3 * t, t, 0, ease(seg(u, .0, .4)))
        x.E.rotation_euler.z = lerp(-.35, .15, u)
        l.data.energy = 9 * seg(u, .25, .7)
        cam((lerp(.75, -.35, ease(u)), lerp(-.75, -.20, ease(u)), lerp(1.05, 1.42, u)), (0, 2.2, 1.18), 23, roll=lerp(.05, -.04, u))
        return {}
    return anim


def s_you(S, T):
    """And you, what do you put into a box, for people to find after two thousand years? Ziad kneels... stands behind an empty open box and turns it towards us; inside gold light."""
    Z.kitchen(.9)
    P.table(.15, 1.15, .72, .60)
    b_ = K.empty("ebx", (.15, 1.15, .72))
    for x, y, a, c in ((-.22, 0, .015, .16), (.22, 0, .015, .16), (0, .16, .22, .015), (0, -.16, .22, .015)):
        K.prim("cube", "ebx", Z.WD(1), b_, loc=(x, y, .12), scale=(a, c, .12), size=2, bevel=.004)
    K.prim("cube", "ebx", Z.WD(2), b_, loc=(0, 0, .01), scale=(.22, .16, .01), size=2)
    gm = K.pbr("z_gin", (1, .7, .3), .4, emit=(1, .60, .20), es=1.4)
    K.prim("cube", "ebx", gm, b_, loc=(0, 0, .025), scale=(.20, .14, .004), size=2)
    ld = K.empty("ebl", (0, .16, .24), b_)
    K.prim("cube", "ebl", Z.WD(0), ld, loc=(0, .16, .0), scale=(.235, .175, .012), size=2, bevel=.004)
    l = K.light("POINT", (.15, 1.1, .98), 7, Z.AMB, .08)
    z = Z.ziad((-.08, 1.80, 0), .05)

    def anim(t, lt, u):
        k = ease(seg(u, .05, .30))
        ld.rotation_euler.x = lerp(0, 1.9, k)
        l.data.energy = 7 * k * (1 + .1 * math.sin(5 * t))
        b_.rotation_euler.z = .10 * math.sin(.9 * t)
        zi(T, t, z, (.52, -.40, 1.02 + .02 * math.sin(2 * t), -.3, .8), (-.34, -.42, 1.02, -.3, .8), 1, yaw=0, brows=.7, blink=lt - 1.2)
        cam((lerp(-.35, .20, ease(u)), lerp(-.55, -.25, ease(u)), lerp(1.55, 1.48, u)), (.03, 1.5, 1.22), 23, roll=lerp(-.03, .03, u))
        return {}
    return anim


def s_spoon(S, T):
    """I put my spoon! and the electricity bill! Burghi throws in: ladle, a very long bill, an egg, his bow tie; presses the lid down with his behind."""
    Z.kitchen(1., win=None)
    b = Z.burghi()
    bx = K.empty("cht", (.42, 1.45, 0))
    for x, y, a, c in ((-.34, 0, .02, .26), (.34, 0, .02, .26), (0, .26, .34, .02), (0, -.26, .34, .02)):
        K.prim("cube", "cht", Z.WD(1), bx, loc=(x, y, .26), scale=(a, c, .26), size=2, bevel=.006)
    for z in (.08, .44):
        K.prim("cube", "cht", O.BRASS(), bx, loc=(0, -.285, z), scale=(.35, .006, .018), size=2, bevel=.003)
    sp = P.spoon((0, 0, 0))
    sp.scale = (1.8,) * 3
    n = 70
    a = np.linspace(0, 1, n)
    pp = K.mesh("bil", np.zeros((n * 2, 3)), OK.grid(n, 2), Z.CREAM(), None, smooth=False)
    pp.modifiers.new("t", "SOLIDIFY").thickness = .003

    def anim(t, lt, u):
        k = seg(u, .12, .36)
        sp.location = (lerp(.05, .40, k), lerp(1.15, 1.45, k), lerp(1.15, .30, k) + 1.4 * k * (1 - k))
        sp.rotation_euler = (1.2 * k, 2 * PI * k, .3)
        q = seg(u, .42, .95)
        s = a * 2.6
        x = np.where(s < 1.0, .06 + .36 * s / 1.0, .42 + .06 * np.sin(12 * s))
        z_ = np.where(s < 1.0, 1.20 + .30 * np.sin(PI * s / 1.0) - .68 * s ** 2, np.maximum(.10, .52 - .3 * (s - 1.) * .9))
        y = 1.12 + .33 * np.minimum(1, s) + .05 * np.cos(12 * s + 9 * lt)
        v = np.clip(q * 2.6 / .9, 0, 2.6)
        vis = np.minimum(s, v)
        x, y, z_ = np.interp(vis, s, x), np.interp(vis, s, y), np.interp(vis, s, z_)
        A.put(pp, np.concatenate([np.stack([x, y - .07, z_], -1), np.stack([x, y + .07, z_], -1)]))
        pp.hide_render = q <= 0
        bu(T, t, lt, b, -.30, 1.62, .35, look=(.6, -.2), wide=.5, brow=.9, tilt=.10 * math.sin(4 * lt), arms=(1.4, 2.3 - .8 * k + .4 * math.sin(12 * lt) * (q > 0)), blink=lt - .9)
        cam((lerp(-.45, .25, ease(u)), lerp(-1.0, -.75, u), lerp(1.50, 1.38, u)), (.08, 1.6, .92), 21, roll=lerp(.05, -.04, u))
        return {}
    return anim


def s_follow(S, T):
    """Follow us... Ziad at the kitchen window, a storm lamp in his hand; outside something flashes."""
    Z.kitchen(.85)
    z = Z.ziad((-.15, 1.75, 0), .10)
    lp = K.empty("slm", (0, 0, 0))
    V.lathe("slm", [(.07, 0), (.08, .02), (.05, .05), (.05, .06)], O.BRASS(), lp, n=40)
    K.prim("uv_sphere", "slm", K.pbr("z_slm2", (1, .75, .35), .3, emit=(1, .60, .20), es=2.2), lp, loc=(0, 0, .13), scale=(.045, .045, .070), segments=30, ring_count=20)
    K.tube("slm", [(-.07, 0, .05), (-.08, 0, .16), (0, 0, .27), (.08, 0, .16), (.07, 0, .05)], .005, O.BRASS(), lp)
    l = K.light("POINT", (0, 0, 1), 8, Z.AMB, .06)
    fl = K.light("AREA", (.6, 3.0, 2.2), 0, Z.SKYL, .9, (0, 1.5, 1.2))
    fl.visible_glossy = False

    def anim(t, lt, u):
        s = .04 * math.sin(2.2 * t)
        lp.location = (.42 + s, 1.22, .98)
        l.location = (.40 + s, 1.10, 1.12)
        f = max(math.exp(-((u - .45) / .03) ** 2), .7 * math.exp(-((u - .56) / .03) ** 2))
        fl.data.energy = 160 * f
        zi(T, t, z, (.56 + s, -.50, 1.28, .1, .1), (-.34, -.36, 1.20, -.6, .6), 1, yaw=lerp(.0, .35, seg(u, .6, .8)), brows=.8, blink=lt - .8)
        cam((lerp(.40, -.20, ease(u)), lerp(-.65, -.45, u), lerp(1.45, 1.40, u)), (.03, 1.7, 1.28), 23, roll=lerp(.03, -.04, u))
        return {}
    return anim


def s_wave(S, T):
    """...a wave as high as a house, they said it was a lie! A small ship climbs in the night; before it rises out of the dark a wall of water, higher, higher, its crest already white."""
    Z.air("nav30", .9)
    K.world((.012, .022, .045), 1.)
    K.light("AREA", (-7, 2, 9), 1500, (.80, .90, 1), 3., (0, 12, 2)).visible_glossy = False
    n, m = 220, 190
    a, b = np.meshgrid(np.linspace(-18, 18, n), np.linspace(-3, 30, m))
    s = K.mesh("rog", np.zeros((n * m, 3)), OK.grid(n, m), Z.AEGW(), None)
    bo = Z.Boat(1.15, pump=False)
    D = W.Dots(700, (.86, .93, .94), .3, "foa")
    q = np.random.default_rng(3).random((700, 5))

    def surf(X, Y_, t, h):
        z = .28 * np.sin(.9 * X + 1.2 * t) * np.cos(.7 * Y_ - t) + .16 * np.sin(1.9 * Y_ + 2.1 * t + .6 * X)
        c = 13.5 + .02 * X ** 2
        d = Y_ - c
        return z + h * np.exp(-np.where(d < 0, (d / 2.3) ** 2, (d / 5.) ** 2)) * (.80 + .20 * np.cos(.16 * X))

    def anim(t, lt, u):
        h = lerp(2.2, 7.2, ease(u))
        z = surf(a, b, t, h) + .06 * CO.noise(1.7 * a, 1.7 * b + t, 5)
        A.put(s, np.stack([a, b - .30 * np.clip(z - .75 * h, 0, 9) * 1.6, z], -1).reshape(-1, 3))
        x, y = -.6, 6.4
        dz = float(surf(np.array(x), np.array(y + .5), t, h) - surf(np.array(x), np.array(y - .5), t, h))
        bo.set(t, x, y, float(surf(np.array(x), np.array(y), t, h)) - .15, .9, 1.4)
        X = 26 * (q[:, 0] - .5)
        c = 13.5 + .02 * X ** 2
        j = (q[:, 1] + .5 * t) % 1
        Y_ = c - .30 * .25 * h * 1.6 - 1.6 * j * q[:, 2]
        D.set(np.column_stack([X, Y_, h * (.80 + .20 * np.cos(.16 * X)) + .15 + .5 * q[:, 3] - 1.5 * j * j]), .055 * (.3 + q[:, 4]) * (1 - j) * seg(u, .25, .8))
        cam((lerp(2.2, -.6, ease(u)), lerp(-1.6, -.4, u), lerp(1.7, 1.15, u)), (lerp(-.3, .0, u), 9., lerp(1.6, 3.3, ease(u))), 19, roll=lerp(-.10, .07, u))
        return {}
    return anim


def s_here(S, T):
    """A wave? Here? In the kitchen? Burghi laughs, waves it off with the ladle; behind him in the pot a first small wave crest looks over the edge, and ducks."""
    p, r = table(1., .40)
    b = Z.burghi()
    sp = P.spoon((0, 0, 0))
    sp.scale = (1.7,) * 3
    n, k_ = 50, 26
    a, c = np.meshgrid(np.linspace(-1, 1, n), np.linspace(-1, 1, k_))
    wv = K.mesh("wvl", np.zeros((n * k_, 3)), OK.grid(n, k_), K.pbr("z_wvl", SOUP, .08, coat=1., emit=SOUP, es=.4, sss=.3), None)

    def anim(t, lt, u):
        p.set(t, .10, 0)
        k = math.sin(PI * seg(u, .42, .85))
        h = .001 + .24 * k * np.exp(-(a / .5) ** 2) * np.exp(-((c + .25 * k) / .35) ** 2)
        A.put(wv, np.stack([.40 + .26 * a, 1.25 + .20 * c - .12 * h / .24, .885 + h], -1).reshape(-1, 3))
        wv.hide_render = k <= .01
        s = math.sin(6 * lt)
        sp.location, sp.rotation_euler = (-.62 + .05 * s, 1.35, 1.30), (0, .5 + .35 * s, 0)
        bu(T, t, lt, b, -.22, 1.60, .0, look=(-.2, .0), wide=.2, brow=1., tilt=.10 * s, arms=(2.2 + .2 * s, 1.3), blink=lt - .7)
        cam((lerp(.40, -.05, ease(u)), lerp(-.75, -.50, u), lerp(1.50, 1.42, u)), (.05, 1.4, 1.08), 22, roll=lerp(.03, -.04, u))
        return {}
    return anim


def s_rise(S, T):
    """Ziad... why is the soup rising?! Out of the pot grows a red wall with a crest, slowly, like a sea; above Burghi, above the picture; two small eyes, a very small voice; dark."""
    p, r = table(.95, .0, 1.1)
    b = Z.burghi()
    n, m = 110, 80
    a, c = np.meshgrid(np.linspace(-1, 1, n), np.linspace(0, 1, m))
    wv = K.mesh("ris", np.zeros((n * m, 3)), OK.grid(n, m), K.pbr("z_wvl", SOUP, .08, coat=1., emit=SOUP, es=.30, sss=.3), None)
    wv.modifiers.new("t", "SOLIDIFY").thickness = .05
    D = W.Dots(130, (.95, .55, .20), .5, "rsp")
    q = np.random.default_rng(3).random((130, 5))

    def anim(t, lt, u):
        p.set(t, .3, 0)
        k = ease(seg(u, .0, .92))
        h = lerp(.02, 1.75, k)
        w = lerp(.28, 1.40, k)
        cu = c * PI * .80
        y = 1.42 + .06 * np.sin(5 * a + 2 * t) - (.05 + .42 * k) * (np.clip(c - .45, 0, 1) / .55) ** 2 * (1 - .4 * a ** 2)
        z = .88 + h * (np.sin(np.minimum(cu, 2.2)) if False else c ** .85) * (1 - .35 * a ** 2) - .22 * k * (np.clip(c - .82, 0, 1) / .18) ** 2 + .02 * np.sin(9 * a - 6 * t)
        A.put(wv, np.stack([w * a * (.55 + .45 * np.minimum(1, 1.6 * c)), y, z], -1).reshape(-1, 3))
        X = 1.7 * w * (q[:, 0] - .5)
        j = (q[:, 1] + .9 * t) % 1
        D.set(np.column_stack([X, 1.0 - .12 * j, .88 + .92 * h * (1 - .35 * (X / w) ** 2) + .06 * q[:, 2] - .7 * j * j]), .016 * k * (1 - j) * (.3 + q[:, 3]))
        bu(T, t, lt, b, lerp(-.55, -.80, k), .55, lerp(.4, 2.2, ease(seg(u, .12, .38))), look=(.3, .9), wide=1, brow=.8, tilt=.03 * math.sin(26 * t) * k, z=-.10, arms=(1.2 + .5 * k, 1.2 + .5 * k), blink=9)
        cam((lerp(-.55, .10, ease(u)), lerp(-1.10, -1.55, u), lerp(1.15, .85, u)), (0, 1.3, lerp(1.05, 1.50, ease(u))), 20, roll=lerp(-.04, .05, u))
        return {}
    return anim
