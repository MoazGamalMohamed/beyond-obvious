"""FILM 15, scene 11: found out.

Lines: 0 B Ziad... my sixth leg has fallen off! | 1 Z don't move! they are all looking at us | 2 B and who is this one, wearing armour? | 3 Z a warrior of another kind; her armour is crystals like rock! | 4 B an ant that wears rock?! | 5 Z nobody knew the like of it in any insect before her | 6 B she is coming towards us! let us flee! | (chase: down, left, right, on a rolling seed) |
7 B where do we go? right or left? | 8 Z we have seven thousand doors! any door! | 9 B this door! there is no guard at it! | 10 Z because nobody wants to go in
"""
import math
import random

try:
    import ants as A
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
SOURCES = [(3, 7, "Nature Communications 2020"), (5, 6, "National Geographic")]


def shots(T):
    w = T.w
    a, b = T.we(6) + .15, w(7) - .3
    return [dict(t0=0, f=live(s_leg)), dict(t0=w(1) - .3, f=live(s_eyes)), dict(t0=w(2) - .3, f=live(s_who)), dict(t0=w(3) - .3, f=live(s_armour)), dict(t0=w(4) - .3, f=live(s_rock)), dict(t0=w(5) - .3, f=live(s_first)), dict(t0=w(6) - .3, f=live(s_comes)),
            dict(t0=a, f=live(s_run)), dict(t0=(a + b) / 2, f=live(s_roll)), dict(t0=b, f=live(s_fork)), dict(t0=w(8) - .3, f=live(s_doors)), dict(t0=w(9) - .3, f=live(s_door)), dict(t0=w(10) - .3, f=live(s_in))]


def s_leg(S, T):
    """My sixth leg has fallen off! Clack: a cardboard leg lies on the ground and turns like a coin; Burghi looks down, up into the lens, down."""
    fh, GD, tick = A.garden(seed=61)
    b = A.burghi()
    lg = bpy.data.objects["sleg.3"]
    lg.parent = None

    def anim(t, lt, u):
        tick(t)
        d = seg(u, .08, .22)
        a = lt * 9 * (1 - seg(u, .2, .8)) ** 1.5
        dn = 1 - ease(seg(u, .5, .6)) * (1 - ease(seg(u, .85, .93)))
        bu(T, t, lt, b, -.15, -.25, .15, z=fh(-.1, -.2) + .02, look=(.45 * dn, -.8 * dn), wide=.6 + .4 * (1 - dn), brow=-.7, nod=.16 * dn - .02, arms=(1.2, 1.2), blink=9)
        A.jiggle(t, .7)
        lg.location = (.55 + .15 * d, -.62, lerp(.72, fh(.6, -.6) + .06, d * d) + .10 * abs(math.sin(PI * seg(u, .22, .34) * 2)) * (1 - seg(u, .22, .34)))
        lg.rotation_euler = (PI / 2 * d, .15 * math.sin(a * 2) * (1 - seg(u, .3, .8)), a)
        cam((lerp(1.2, -.2, ease(u)), lerp(-3.3, -2.8, u), lerp(.8, 1.3, u)), (.15, 0, lerp(.66, .84, u)), 25, roll=lerp(-.07, .05, u))
        return {}
    return anim


def s_eyes(S, T):
    """Do not move! They are all looking at us. A slow turn round the two, stiff as statues; behind them, wherever we look, eyes: a ring of ants, all heads towards them."""
    fh, GD, tick = A.garden([(-3.6, 4.2, 0, 1.5), (3.6, 4.4, 0, 1.6), (0, 6.2, 0, 2.2)], seed=62)
    b, z = A.burghi(), A.ziad((-.45, -.35, fh(-.4, -.3)), .1)
    A0 = A.Ant(.85)
    AN = [A0] + [A.clone(A0) for _ in range(8)]

    def anim(t, lt, u):
        tick(t)
        for i, a in enumerate(AN):
            q = lerp(.06, .94, i / 8) * PI
            x, y = 2.5 * math.cos(q), -.2 + 2.3 * math.sin(q)
            a.put(x, y, fh(x, y) + (.0 if i % 2 else .35), math.atan2(-.3 - y, -x))
            k = ease(seg(u, .02 + .03 * i, .12 + .03 * i))
            a.set(t, 0, yaw=(1 - k) * (.9 if i % 2 else -.9), pitch=-.08, feel=1.5, brow=-.5, wide=.3 * k, blink=9 if i % 4 else lt - 1.7)
        s = .02 * math.sin(lt * 34)
        zi(T, t, z, (.20, -.34, 1.02, -1., .3), (-.22, -.34, 1.02, -1., .3), 1., brows=-.6, yaw=.5 * math.sin(lt * 1.2), blink=lt - 1.3)
        bu(T, t, lt, b, .52 + s, -.35, -.1, z=fh(.5, -.3) + .02, look=(.8 * math.sin(lt * 2.2), 0), wide=1., brow=-1., arms=(1.0, 1.0), blink=9)
        A.jiggle(t, .3)
        an = lerp(-.45, .45, ease(u))
        cam((4.1 * math.sin(an), -4.0 * math.cos(an), lerp(1.3, 1.7, u)), (0, .3, 1.05), 26, roll=lerp(.06, -.06, u))
        return {}
    return anim


def s_who(S, T):
    """And who is this one who wears armour? The ring opens; out of the dust, head low, comes one as pale as limestone, glittering with crystals; one step: dust jumps."""
    fh, GD, tick = A.garden([(-3.4, 3.2, 0, 1.6), (3.4, 3.4, 0, 1.6)], seed=63, dust=260)
    w = A.Ant(1.5, "stone")
    a, c = A.Ant(.9), A.Ant(.9)
    b = A.burghi()
    bk = K.light("AREA", (.4, 5.0, 2.8), 420, (1, .66, .26), 1.2, (0, 0, .8))
    bk.visible_glossy = False

    def anim(t, lt, u):
        tick(t)
        e = ease(seg(u, .05, .9))
        y = lerp(3.6, 1.15, e)
        w.put(.25, y, fh(.2, y), -PI / 2 + .10 * math.sin(lt * 2))
        w.set(t, .8, pitch=.10, jaw=.35, brow=-1., feel=.8, blink=9)
        k = ease(seg(u, .1, .4))
        for s, q in ((-1, a), (1, c)):
            q.put(.2 + s * lerp(.75, 2.0, k), 1.1, fh(0, 1), -PI / 2 + s * lerp(0, .8, k))
            q.set(t, .8 * (1 - seg(u, .4, .5)), brow=.3, wide=.5, blink=lt - 2)
        bu(T, t, lt, b, -.85, -.95, PI - .55, z=fh(-.8, -.9) + .02, look=(.4, .1), wide=1., brow=-.8, arms=(1.1, 1.6), blink=9)
        A.jiggle(t, .6)
        cam((lerp(-1.7, -.1, ease(u)), lerp(-3.8, -3.3, u), lerp(1.1, 1.5, u)), (.1, 0, 1.0), 27, roll=lerp(-.06, .05, u))
        return {}
    return anim


def s_armour(S, T):
    """A warrior of another kind. Along her flank, near: crystals like a coast of rock, light breaks in them; then her eye turns towards us under a brow of stone."""
    fh, GD, tick = A.garden([(-3.4, 3.8, 0, 1.6), (3.4, 3.8, 0, 1.6), (0, 5.8, 0, 2.2)], seed=64)
    w = A.Ant(2.6, "stone")
    K.light("AREA", (-1.8, -3.2, 2.8), 150, (1, .84, .52), .5, (0, 0, 1.1)).visible_glossy = True
    q = random.Random(4)
    sp = K.pbr("spk", (1, .95, .75), .1, emit=(1, .92, .65), es=9.)
    SP = [K.prim("ico_sphere", "spk", sp, None, radius=.02, subdivisions=2) for _ in range(26)]
    PT = A.stick

    st = {}

    def anim(t, lt, u):
        tick(t)
        w.put(.35, .55, fh(.3, .5), PI + .55)
        w.set(t, 0, pitch=.05 + .03 * math.sin(lt * 1.5), yaw=.35 * ease(seg(u, .55, .7)), jaw=.2 + .1 * math.sin(lt * 3), brow=-1., feel=.9, look=(.5 * ease(seg(u, .6, .7)), 0), blink=lt - .82 * lt / max(u, .01) if u > .82 else 9)
        if not st:
            bpy.context.view_layer.update()
            st["p"] = [p + n * .012 for p, n, _ in A.stick((-.3, -3.4, 1.5), (.2, 0, 1.15), .75, 26, 5)]
        for i, (o, p) in enumerate(zip(SP, st["p"])):
            o.location = p
            o.scale = (max(1e-3, math.sin(lt * 3.2 + i * 1.7) ** 9 if math.sin(lt * 3.2 + i * 1.7) > 0 else 1e-3),) * 3
        cam((lerp(2.0, -1.4, ease(u)), lerp(-2.8, -3.2, u), lerp(1.9, 1.75, u)), (lerp(1.2, -.45, ease(u)), 0, lerp(1.5, 1.45, u)), 28, roll=lerp(.08, -.05, u))
        return {}
    return anim


def s_rock(S, T):
    """An ant that wears rock?! Burghi knocks on her shoulder with a claw: tock tock; his claw bends; she turns her head very slowly."""
    fh, GD, tick = A.garden(seed=65)
    w = A.Ant(1.7, "stone")
    b = A.burghi()

    def anim(t, lt, u):
        tick(t)
        kn = max(0, math.sin(lt * 11)) * (seg(u, .05, .1) - seg(u, .5, .55))
        w.put(1.0, .20, fh(1, .2), PI + .35)
        w.set(t, 0, yaw=.55 * ease(seg(u, .6, .85)), pitch=.02 + .04 * kn, brow=-1., look=(-.5 + .3 * u, .2), jaw=.1 + .5 * seg(u, .85, 1), blink=9)
        bu(T, t, lt, b, -.72, -.38, .85, z=fh(-.7, -.3) + .02, look=(.6, .1 + .3 * seg(u, .7, .8)), wide=.5 + .5 * seg(u, .7, .75), brow=lerp(.6, -1., seg(u, .7, .75)), tilt=.08, arms=(1.2, 1.55 + .35 * kn), blink=lt - .6)
        A.jiggle(t, .6 + 2 * seg(u, .75, .8))
        cam((lerp(-1.4, .5, ease(u)), lerp(-3.4, -3.0, u), lerp(1.3, 1.4, u)), (.08, 0, 1.12), 29, roll=lerp(-.05, .06, u))
        return {}
    return anim


def s_first(S, T):
    """Nobody knew the like of it in any insect before her. A cabinet of the insects: under glass bells a beetle-shield, a wasp, a mosquito, all in soft shells; the last bell, with her in it, cracks: her armour strikes sparks."""
    K.world((.030, .022, .010), 1)
    K.light("AREA", (-3, -4, 5), 520, (1, .82, .5), 1.6, (0, 0, .8)).visible_glossy = False
    K.light("AREA", (4, 2, 4), 380, (.45, 1, .55), 1.6, (0, 0, .8)).visible_glossy = False
    K.prim("plane", "tbl", R.mat("tbl", (.26, .10, .022), .35, coat=.6, bump=.4, bscale=5, col2=(.14, .05, .012), cscale=2), None, size=40)
    K.prim("plane", "wal", R.mat("wal", (.05, .16, .07), .9, bump=.3, bscale=3), None, loc=(0, 6, 5), rot=(PI / 2, 0, 0), size=40)
    gl = K.pbr("bll", (.86, .95, .80), .02, coat=1., alpha=.16)
    br = K.pbr("gol", (.95, .62, .12), .2, 1.)
    X = (-3.0, -1.0, 1.35)
    for i, x in enumerate(X):
        r = (.80, .80, 1.22)[i]
        V.lathe("bas", [(0, 0), (r * 1.08, 0), (r * 1.08, .06), (r * 1.0, .11), (0, .11)], R.mat("wod", (.42, .19, .035), .6, coat=.4), None, n=60).location = (x, .2, 0)
        if i < 2:
            V.lathe("bll", [(r * .96, .11), (r * .96, r * 1.2), (r * .7, r * 1.75), (r * .3, r * 1.98), (0, r * 2.02)], gl, None, n=80).location = (x, .2, 0)
            K.prim("uv_sphere", "knb", br, None, loc=(x, .2, r * 2.08), radius=.08, segments=30, ring_count=18)
    bt = K.empty("btl", (X[0], .2, .32))                                                # the beetle
    gr = K.pbr("bgr", (.05, .30, .07), .15, .3, coat=1.)
    for s in (-1, 1):
        K.prim("uv_sphere", "btl", gr, bt, loc=(0, s * .13, .14), scale=(.38, .19, .22), segments=40, ring_count=24)
        for j in range(3):
            K.tube("btl", [(-.18 + .2 * j, s * .2, .06), (-.24 + .26 * j, s * .42, .12), (-.28 + .32 * j, s * .52, -.18)], .022, Q.BLACK(), bt)
    K.prim("uv_sphere", "btl", gr, bt, loc=(.40, 0, .12), scale=(.16, .18, .14), segments=30, ring_count=18)
    ws = K.empty("wsp", (X[1], .2, .62))                                                 # the wasp
    ye, bl = R.mat("wsy", (.88, .52, .02), .3, coat=.7), Q.BLACK()
    for j in range(6):
        K.prim("uv_sphere", "wsp", ye if j % 2 == 0 else bl, ws, loc=(-.10 - .085 * j, 0, -.02 * j), scale=(.075, .17 * math.sin(.7 + j * .38), .16 * math.sin(.7 + j * .38)), segments=30, ring_count=18)
    K.prim("uv_sphere", "wsp", bl, ws, loc=(.10, 0, .04), radius=.13, segments=30, ring_count=18)
    K.prim("uv_sphere", "wsp", ye, ws, loc=(.29, 0, .05), radius=.10, segments=30, ring_count=18)
    wg = K.pbr("wng", (.95, .85, .55), .1, coat=1., alpha=.35)
    WG = []
    for s in (-1, 1):
        e = K.empty("wng", (.08, s * .06, .15), ws)
        K.prim("uv_sphere", "wng", wg, e, loc=(-.20, s * .28, .03), rot=(0, 0, s * -.6), scale=(.12, .34, .008), segments=30, ring_count=16)
        WG.append((e, s))
    w = A.Ant(1.15, "stone")
    q = np.random.default_rng(4)
    n = 90
    D = W.Dots(n, (1, .72, .20), 7., "spk")
    v0 = q.normal(0, 1, (n, 3)) * (1.2, .8, 1.) + (0, -.6, 1.4)
    b0 = q.integers(0, 4, n) / 4 + q.uniform(0, .04, n)
    SH = []
    for i in range(16):                                                                # splinters of her bell
        a = 2 * PI * i / 16
        o = K.mesh("spl", [(0, 0, 0), (.30, .05, .0), (.12, .0, .42)], [(0, 1, 2)], gl)
        o.modifiers.new("t", "SOLIDIFY").thickness = .012
        SH.append((o, a))

    def anim(t, lt, u):
        bt.rotation_euler = (0, 0, -.9 + .3 * math.sin(lt))
        ws.location.z = .72 + .05 * math.sin(lt * 5)
        ws.rotation_euler = (0, .1, -.6 + .3 * math.sin(lt * .8))
        for e, s in WG:
            e.rotation_euler.x = s * .7 * math.sin(lt * 60)
        k = ease(seg(u, .25, .4))
        w.put(X[2] - .05, .15, .11, -2.1)
        w.set(t, 0, pitch=-.25 * k, jaw=.1 + .5 * k, brow=-1., feel=.8 + .5 * k, blink=9)
        f = (lt * .9 + b0) % 1
        p = np.array((X[2] - .3, -.5, 1.0)) + v0 * f[:, None] - np.array((0, 0, 2.6)) * f[:, None] ** 2
        p[:, 2] = np.maximum(p[:, 2], .03)
        D.set(p, .012 * (1 - f) * (u > .3) + 1e-5)
        g = seg(u, .28, .75)
        for i, (o, a) in enumerate(SH):
            r = 1.15 + 1.6 * g
            o.location = (X[2] + r * math.cos(a), .2 + r * math.sin(a), max(.03, .5 + .9 * (i % 3) * .6 + 2.2 * g - 4.6 * g * g))
            o.rotation_euler = (g * 9 + i, g * 6, a + PI / 2)
            o.hide_render = u < .28
        cam((lerp(-3.4, .9, ease(u)), lerp(-4.4, -3.9, u), lerp(1.4, 1.7, u)), (lerp(-2.0, .85, ease(seg(u, .05, .6))), 0, .92), 27, roll=lerp(-.06, .06, u))
        return {}
    return anim


def way(s):
    return (1.5 * math.sin(s * .30) - .2 * math.sin(.1 * s), s, .30 * s + .5 * math.sin(s * .24))


def s_comes(S, T):
    """She is coming towards us! She fills the passage, stones roll under her, we back away before her; Burghi in front of the lens, arms up, and the other ants flatten themselves against the wall."""
    fl = A.tunnel(way, -4, 26, 1.9, 2.6, seed=1)
    w = A.Ant(1.9, "stone")
    b = A.burghi()
    AN = [A.Ant(.6)]
    AN += [A.clone(AN[0]) for _ in range(3)]

    def anim(t, lt, u):
        s = 9 - 4.5 * u
        gp = lerp(5.0, 2.6, ease(u))
        p = fl(s + gp)
        d = fl(s + gp - .5) - p
        w.put(p.x, p.y, p.z + .04 * abs(math.sin(lt * 12)), math.atan2(d.y, d.x))
        w.set(t * 1.5, 2.2, jaw=.5 + .3 * math.sin(lt * 9), brow=-1., pitch=.05, blink=9)
        q = fl(s, -.95)
        bu(T, t, lt, b, q.x, q.y, .1 + .3 * math.sin(lt * 3), z=q.z + .03, look=(.5 * math.sin(lt * 5), .3), wide=1., brow=-1., tilt=.10 * math.sin(lt * 9), arms=(2.7 + .3 * math.sin(lt * 14), 2.7 - .3 * math.sin(lt * 14)), blink=9)
        A.jiggle(t, 2.2)
        for i, a in enumerate(AN):
            r = fl(7.2 + 1.5 * i, (-1) ** i * 1.35)
            a.put(r.x, r.y, r.z + .25, -PI / 2 + (-1) ** i * .9)
            a.set(t + i, 0, wide=1., brow=.4, blink=9)
        c = fl(s - 2.9, .25)
        cam((c.x, c.y, c.z + lerp(1.4, .95, u)), (lerp(p.x, q.x, .45), q.y, q.z + 1.10), 23, roll=.07 * math.sin(lt * 4))
        return {}
    return anim


def s_run(S, T):
    """The chase, one: legs, wheel, dust; the two race down the passage towards us, curve after curve, the pale one three steps behind, her jaws snap: clack."""
    fl = A.tunnel(way, -30, 26, 1.9, 2.6, seed=2)
    w = A.Ant(1.9, "stone")
    b, z = A.burghi(), A.ziad()
    n = 120
    D = W.Dots(n, (.75, .48, .18), .3, "dst")
    q = np.random.default_rng(3)
    j0 = np.column_stack([q.uniform(-1, 1, n), q.uniform(0, 1, n), q.uniform(0, 1, n)])

    def anim(t, lt, u):
        s = 6 - 7.5 * lt
        P = [fl(s, -.95), fl(s + .35, .95), fl(s + 2.6 - .7 * math.sin(PI * u), .05)]
        hd = lambda s_: math.atan2(*(fl(s_ - .4) - fl(s_)).yx)
        bu(T, t, lt, b, P[0].x, P[0].y, hd(s) + PI / 2, z=P[0].z + .05 + .05 * abs(math.sin(lt * 16)), look=(.6 * math.sin(lt * 7), .2), wide=1., brow=-1., nod=.14, tilt=.10 * math.sin(lt * 13), arms=(2.0 + .9 * math.sin(lt * 15), 2.0 - .9 * math.sin(lt * 15)), blink=9)
        A.jiggle(t, 2.8, 1.)
        r = math.sin(lt * 13)
        z.location, z.rotation_euler = (P[1].x, P[1].y, P[1].z + .06 + .07 * abs(r)), (0, 0, hd(s + .5) + PI / 2)
        zi(T, t, z, (.26, -.30 - .22 * r, 1.10 + .12 * r, -1.4, .2), (-.26, -.30 + .22 * r, 1.10 - .12 * r, -1.4, .2), 1., brows=.8, lean=.26, yaw=.35 * math.sin(lt * 2), blink=9)
        a = hd(s + 2.9)
        w.put(P[2].x, P[2].y, P[2].z + .05 * abs(math.sin(lt * 14)), a)
        w.set(t * 1.8, 2.4, jaw=.55 + .45 * math.sin(lt * 14), brow=-1., pitch=-.08, blink=9)
        f = (j0[:, 1] + lt * 1.3) % 1
        pts = np.array([tuple(fl(s + .2 + 3.2 * g, x * 1.1) + Vector((0, 0, .1 + .8 * g * h))) for x, g, h in zip(j0[:, 0], f, j0[:, 2])])
        D.set(pts, .022 * np.sin(PI * f) + 1e-5)
        c = fl(s - 3.3, -.5 + 1.0 * u)
        m = fl(s + .6)
        cam((c.x, c.y, c.z + lerp(.8, 1.7, u)), (m.x, m.y, m.z + 1.0), 22, roll=.12 * math.sin(lt * 3))
        return {}
    return anim


def s_roll(S, T):
    """The chase, two: on a big round seed they run like acrobats on a ball; it rolls faster than she does; bump, all in the air, bump; she stops and looks after them."""
    fl = A.tunnel(way, -30, 30, 2.1, 2.6, seed=3)
    b, z = A.burghi(), A.ziad()
    SB = A.seedball(.62)
    w = A.Ant(1.5, "stone")

    def anim(t, lt, u):
        s = 8 - 7.0 * lt
        hd = math.atan2(*(fl(s - .4) - fl(s)).yx)
        h = .30 * abs(math.sin(lt * 5.2)) ** 1.4
        c0 = fl(s) + Vector((0, 0, .64 + h))
        SB.location, SB.rotation_mode, SB.rotation_euler = c0, "ZXY", (7.0 * lt / .62, 0, hd + PI / 2)
        R_ = Matrix.Rotation(hd + PI / 2, 3, "Z")
        up = .60 + .16 * abs(math.sin(lt * 5.2 - .5))
        p, q = c0 + R_ @ Vector((-.30, 0, up - .04)), c0 + R_ @ Vector((.28, .02, up - .08))
        r = math.sin(lt * 15)
        bu(T, t, lt, b, p.x, p.y, hd + PI / 2 + .2 * math.sin(lt * 4), z=p.z, look=(.6 * math.sin(lt * 6), -.3), wide=1., brow=-.8, tilt=.16 * math.sin(lt * 6), arms=(2.3 + .6 * math.sin(lt * 9), 2.3 - .6 * math.sin(lt * 9)), blink=9)
        A.jiggle(t, 3., 1.)
        z.location, z.rotation_euler = q, (0, .10 * math.sin(lt * 6), hd + PI / 2)
        zi(T, t, z, (.55, -.12, 1.38 + .12 * r, -1.6, .3), (-.55, -.12, 1.38 - .12 * r, -1.6, .3), 1., brows=1., yaw=.3 * math.sin(lt * 3), pitch=.12, blink=9)
        g = s + 2.4 + 5.0 * ease(seg(u, .3, 1.))
        f = fl(g)
        w.put(f.x, f.y, f.z, math.atan2(*(fl(g - .4) - fl(g)).yx))
        w.set(t * 1.5, 2.2, jaw=.4, brow=-1., blink=9)
        k = fl(s - 3.9, .9 - 1.6 * u)
        cam((k.x, k.y, k.z + lerp(1.0, 2.0, u)), (c0.x, c0.y, c0.z + .55 - h * .5), 21, roll=-.14 * math.sin(lt * 3))
        return {}
    return anim


def wall(D_, seed=1, y=1.8, x=(-7, 7), z=(-.35, 6.), depth=1.3, watt=26, lamps=60):
    """A wall of earth full of round doors, lit from inside. D_ = [(x, z, r)]."""
    fh = A.hall((9, 14, 9), (0, 5, 0), seed=seed, k=1.0, roots=0, fill=(.45, 1, .55))
    return fh, A.Cut(D_, [], x, z, 260, seed, lamps, False, y, False, depth, watt)


def s_fork(S, T):
    """Where do we go? Right or left? Two round doors, one honey, one green; he runs a step left, a step right, his two spoons point in two directions."""
    fh, CU = wall([(-1.75, 1.05, 1.05), (1.75, 1.05, 1.05)], 71, 1.5, watt=30)
    CU.L[1][1].data.color = (.45, 1, .30)
    b = A.burghi()
    F = {s: bpy.data.objects["sfeel.%d" % s] for s in (-1, 1)}

    def anim(t, lt, u):
        CU.set(t)
        s = math.sin(lt * 4.2)
        bu(T, t, lt, b, .42 * s, -.45, .75 * math.cos(lt * 4.2 + .5), z=fh(0, -.4) + .02 + .03 * abs(s), look=(.8 * math.cos(lt * 4.2), 0), wide=1., brow=-.6, tilt=.15 * s, arms=(1.55 + .6 * max(0, -s), 1.55 + .6 * max(0, s)), blink=lt - 1.3)
        A.jiggle(t, 1.5, 1.)
        for q, e in F.items():
            e.rotation_euler = (0, q * .55 + .1 * math.sin(lt * 9 + q), 0)
        cam((lerp(-.9, .9, ease(u)), lerp(-4.2, -3.7, u), lerp(1.1, 1.5, u)), (0, 0, 1.15), 27, roll=.06 * s)
        return {}
    return anim


def s_doors(S, T):
    """We have seven thousand doors! The lens flies back: the wall is full of round lit doors, door over door, right up into the dark; two tiny figures before it."""
    q = random.Random(7)
    D_ = []
    for j in range(8):
        for i in range(14):
            if q.random() > .10:
                D_.append((-6.6 + 1.0 * i + .5 * (j % 2) + q.uniform(-.17, .17), .50 + .82 * j + q.uniform(-.16, .16), q.uniform(.19, .36)))
    fh, CU = wall(D_, 72, 2.6, (-7.6, 7.6), (-.35, 7.2), 1.2, 7, 34)
    GM = [R.mat("dor%d" % i, c, .8, emit=c, es=e, bump=.6, bscale=5) for i, (c, e) in enumerate((((.95, .42, .04), .75), ((.80, .58, .08), .8), ((.42, .62, .06), .6)))]
    DD = [(K.prim("uv_sphere", "dor", GM[q.choice((0, 0, 1, 1, 2))], None, loc=(x, 2.6 + min(1, r * 1.6) * 1.0, z_), scale=(r * .95, .10, r * .80), segments=30, ring_count=18), z_, r) for x, z_, r in D_]
    b, z = A.burghi(), A.ziad((-.35, .55, fh(-.3, .5)), .1)

    def anim(t, lt, u):
        CU.set(t, lambda i: ease(seg(u, .10 + .3 * D_[i][1] / 7, .28 + .3 * D_[i][1] / 7)) * 1.6 + .05)
        for o, z_, r in DD:
            k = ease(seg(u, .10 + .3 * z_ / 7, .28 + .3 * z_ / 7))
            o.scale = (r * .95 * k + 1e-3, .10, r * .80 * k + 1e-3)
        zi(T, t, z, (.55, -.20, 1.60, -1.7, .3), (-.55, -.20, 1.60, -1.7, .3), ease(seg(u, .05, .2)), brows=1., yaw=.3 * math.sin(lt * 2), pitch=-.1, blink=lt - 1.6)
        bu(T, t, lt, b, .55, .50, .3 * math.sin(lt * 3), z=fh(.5, .5) + .02, look=(.6 * math.sin(lt * 4), .7), wide=1., brow=.3, nod=-.1, arms=(1.8, 1.8), blink=lt - 1.1)
        A.jiggle(t, 1.)
        e = ease(u)
        cam((lerp(.5, -1.6, e), lerp(-2.3, -7.6, e), lerp(1.4, 2.9, e)), (0, 1, lerp(1.25, 2.55, e)), lerp(28, 25, e), roll=lerp(.06, -.04, u))
        return {}
    return anim


def s_door(S, T):
    """This door! Three doors in a row: left and right a guard's great head fits in like a cork and looks grim; the middle one is quite free, a little green breath comes out; he shows it like a prize."""
    fh, CU = wall([(-2.45, 1.0, 1.0), (.55, 1.1, 1.1), (3.4, 1.0, 1.0)], 73, 1.4, watt=26)
    CU.L[0][1].data.color = (.40, 1, .22)
    g = [A.Ant(2.1, "guard") for _ in range(2)]
    b = A.burghi()
    MS = L.Mist(14, (.40, .75, .22), .25, .05, 3)
    for x in (-2.45, 3.4):
        K.light("AREA", (x * .8, -1.6, 2.6), 130, (1, .70, .34), .8, (x, 1.8, 1.0)).visible_glossy = False

    def anim(t, lt, u):
        CU.set(t)
        for i, a in enumerate(g):
            a.put((-2.45, 3.4)[i], 2.75, .15, -PI / 2)
            a.set(t + i, 0, pitch=.02 * math.sin(lt * 2 + i), brow=-1., jaw=.15 + .1 * math.sin(lt * 4 + i), look=(.4 * (1, -1)[i], 0), blink=(lt + i) % 2.6)
        MS.set([(.55 + .5 * math.sin(i * 2.2 + lt * .4), 1.5 - 1.5 * ((lt * .3 + i / 14) % 1), .25 + .3 * ((lt * .3 + i / 14) % 1) + .1 * math.sin(i)) for i in range(14)], [.15 + .30 * math.sin(PI * ((lt * .3 + i / 14) % 1)) for i in range(14)], .35)
        s = math.sin(lt * 5)
        bu(T, t, lt, b, -.55, -.35, .55 + .15 * s, z=fh(-.5, -.3) + .02 + .03 * abs(s), look=(.6, .2), wide=.7, brow=1., tilt=.1 * s, arms=(1.5 + .2 * s, 2.0 + .2 * s), blink=lt - 1.)
        A.jiggle(t, 1.6)
        cam((lerp(-1.6, .7, ease(u)), lerp(-4.4, -3.8, u), lerp(1.2, 1.5, u)), (.3, 0, 1.12), 26, roll=lerp(-.05, .06, u))
        return {}
    return anim


def s_in(S, T):
    """Because nobody wants to go in. From inside, out of the green dark: the two stand as cut-outs in the round light; Ziad holds a nose, a fly falls from the air; then something behind makes them jump in after all."""
    CV = lambda s: (0, s, 0)
    fl = A.tunnel(CV, -9.5, 0, 1.75, .25, 3.4, 5, cool=(.35, 1, .2), warm=(.6, 1, .25))
    K.world((.012, .022, .006), 1)
    K.light("AREA", (0, 3.2, 1.0), 900, (1, .66, .26), 1.6, (0, -4, 0)).visible_glossy = False
    K.prim("plane", "out", K.pbr("out", (1, .62, .2), 1., emit=(1, .50, .10), es=.62), None, loc=(0, 5, 0), rot=(PI / 2, 0, 0), size=14)
    kl = K.light("AREA", (.8, -5.2, 1.4), 90, (.55, 1, .32), .8, (0, -1, 0))
    kl.visible_glossy = False
    b, z = A.burghi(), A.ziad()
    MS = L.Mist(26, (.40, .75, .22), .10, .03, 4)
    F = A.Fly(.16)

    def anim(t, lt, u):
        j = ease(seg(u, .80, .97))
        p, q = fl(-.6 - 1.6 * j, -.52), fl(-.55 - 1.7 * j, .55)
        hp = .5 * math.sin(PI * j)
        z.location, z.rotation_euler = p + Vector((0, 0, hp)), (0, 0, .15)
        h = ease(seg(u, .2, .35))
        zi(T, t, z, (.04, -.30, lerp(1.0, 1.56, h), -1.9, .2), (-.26, -.28, 1.02, -1.1, .3), 1., brows=-.7, lean=-.05 + .2 * j, yaw=.2 * math.sin(lt * 1.2), blink=lt - 1.2)
        bu(T, t, lt, b, q.x, q.y, -.2, z=q.z + .02 + hp, look=(-.4, .1), wide=.6 + .4 * h, brow=lerp(.8, -.9, h), arms=(1.4 + 1.2 * j, 1.4 + 1.2 * j), blink=lt - 1.6)
        A.jiggle(t, .8 + 2 * j)
        MS.set([(1.3 * math.sin(i * 2.2 + lt * .25), -4.6 + 4.4 * ((i * .37 + lt * .04) % 1), -1.0 + .5 * math.sin(i * 1.3 + lt * .3) ** 2) for i in range(26)], [.30 + .22 * math.sin(i * 3.1) ** 2 for i in range(26)], .30)
        if F:
            d = seg(u, .25, .55)
            F.E.location = (.05 + .15 * math.sin(lt * 7) * (1 - d), -1.9, lerp(.75, -1.18, d * d))
            F.E.rotation_euler = (PI * d, 0, lt * 2 * (1 - d))
        cam((lerp(.8, -.6, ease(u)), lerp(-5.4, -4.6, u), lerp(-.5, .1, u)), (0, 0, -.22), 26, roll=lerp(.07, -.06, u))
        return {}
    return anim
