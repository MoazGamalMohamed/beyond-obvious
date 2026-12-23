"""FILM 14, scene 12: the raft. January 2001.

Lines: 0 Z January of the year two thousand and one; a small raft on a dangerous lake | 1 B Ziad, my hand is trembling! | 2 Z mine too | 3 B what if we wake up all of it at once? | 4 Z that is why they measure her water all the time |
5 B I will count! Three... two... one! | (he turns the wheel: nothing; two drops) 6 B nothing happened... | (deep below it rumbles, comes nearer; the fountain takes his helmet) 7 B Ziad! It is flying! |
8 Z about forty-five metres! With the speed of a fast train! | 9 B she is breathing!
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
SOURCES = [(0, 0, "Smithsonian Magazine"), (4, 4, "PNAS 2005"), (8, 8, "Smithsonian Magazine")]
BLU = (.006, .19, .17)
RZ = .30                                                                               # the deck over the water (raft scale 1.45)


def shots(T):
    w = T.w
    return [dict(t0=0, f=live(s_raft)), dict(t0=w(1) - .3, f=live(s_claw)), dict(t0=w(2) - .3, f=live(s_mine)), dict(t0=w(3) - .3, f=live(s_below)), dict(t0=w(4) - .3, f=live(s_probe)), dict(t0=w(5) - .3, f=live(s_count)),
            dict(t0=T.we(5) + .1, f=live(s_drops)), dict(t0=w(6) - .3, f=live(s_look)), dict(t0=T.we(6) + .25, f=live(s_burst)), dict(t0=w(7) - .3, f=live(s_flies)), dict(t0=w(8) - .3, f=live(s_high)), dict(t0=w(9) - .3, f=live(s_breathes))]


def scene(look="day", at=(0, 1.0), **a):
    """The blue lake with the raft in the middle. Returns (country, raft, wheel, top of the pipe in the world)."""
    a = dict(dict(c=(0, 9), r=(15, 13), seed=17., grass=0, trees=34, bush=30, amp=1.6, clear=((-3, 3), (-9, 1)), k=1.05), **a)
    W_ = L.Country(look, BLU, **a)
    RF, WH, tp = L.raft((at[0], at[1], 0), 1.45)
    return W_, RF, WH, Vector((at[0], at[1] + .25 * 1.45, 1.45))


def s_raft(S, T):
    """January of the year two thousand and one. A small raft on a dangerous lake. From high above: the dark blue eye of the crater in its green ring, in the middle a splinter of wood; we sink down to it."""
    W_, RF, WH, tp = scene("dawn", (0, 10.5), c=(0, 11), r=(9.4, 8.4), k=1.15)
    b, z = L.burghi(), L.ziad((.62, 10.25, RZ), -.5)

    def anim(t, lt, u):
        W_.wave(t=t)
        bob = .02 * math.sin(lt * 1.6)
        RF.location.z, RF.rotation_euler = bob, (.015 * math.sin(lt * 1.3), .02 * math.sin(lt * 1.1), .15)
        bu(T, t, lt, b, -.55, 10.2, .5, z=RZ + bob, look=(.2, -.3), wide=.5, arms=(1.4, 1.4), blink=9)
        L.visor(0)
        z.location.z = RZ + bob
        zi(T, t, z, (.34, -.36, 1.05, -.8, .3), None, 1, brows=.2, blink=9)
        e = ease(u)
        cam((lerp(-4.5, 1.6, e), lerp(-2.0, 5.0, e), lerp(11.5, 2.5, e)), (0, lerp(11.5, 10.5, e), lerp(-.5, .95, e)), lerp(27, 30, e), roll=lerp(-.12, .04, e))
        return {}
    return anim


def s_claw(S, T):
    """Ziad, my hand is trembling! Near: his claw on the orange wheel, the wheel rattles; behind it his eyes, first on the wheel, then on Ziad."""
    W_, RF, WH, tp = scene(at=(.1, 1.0))
    b = L.burghi()

    def anim(t, lt, u):
        W_.wave(t=t)
        tr = .05 * math.sin(lt * 43)
        WH.rotation_euler.y = tr * 1.4
        k = seg(u, .35, .5)
        bu(T, t, lt, b, -.42, .92, .75 - .3 * k, z=RZ, look=(lerp(.6, -.2, k), lerp(-.3, .25, k)), wide=.8, brow=.9, shake=.5, arms=(1.0, 1.55 + tr), tilt=.03 * math.sin(lt * 31), blink=lt - 1.)
        L.visor(0)
        cam((lerp(1.1, .3, u), lerp(-1.7, -1.35, u), lerp(1.35, 1.5, u)), (-.15, .9, lerp(1.22, 1.36, u)), 31, roll=lerp(-.05, .05, u) + .006 * math.sin(lt * 37))
        return {}
    return anim


def s_mine(S, T):
    """Mine too. Ziad holds up his hand: the fingers shake; he takes it with the other one, now both shake; a short crooked smile."""
    W_, RF, WH, tp = scene(at=(-.5, 1.4), seed=18.)
    z = L.ziad((.0, .75, RZ), .05)

    def anim(t, lt, u):
        W_.wave(t=t)
        q = .020 * math.sin(lt * 39)
        k = ease(seg(u, .40, .60))
        zi(T, t, z, (lerp(.24, .10, k) + q, lerp(-.46, -.42, k), 1.34 + q, -1.35, .5), (lerp(-.34, -.10, k) - q * k, lerp(-.30, -.44, k), lerp(1.0, 1.24, k) + q * k, -1.1, .4), 1, brows=.5, pitch=lerp(.12, .0, seg(u, .6, .75)), yaw=.05, blink=lt - .8)
        cam((lerp(-.5, .35, u), lerp(-1.65, -1.45, u), 1.75), (.02, .6, RZ + 1.36), 32, roll=lerp(.04, -.04, u))
        return {}
    return anim


def s_below(S, T):
    """What if we wake up all of it at once? From the deep up: high in the bright skin the tiny dark raft; under it, over the whole floor to the horizon, a sea of golden sleepers that breathes."""
    from f1406_inside import Sleeper
    L.under(k=1.1, far=90)
    H_.gradient((0, 40, -14), (130, 60), [(0, (.001, .012, .012)), (.35, (.006, .08, .06)), (.62, (.03, .30, .21)), (.85, (.30, .70, .46)), (1, (.55, .85, .55))], 1.)
    K.light("AREA", (-3, -3.4, 3.4), 210, (1, .74, .38), 2., (0, 1, .4)).visible_glossy = False
    K.light("AREA", (3.5, -1.4, 2.0), 110, (.40, 1, .74), 2., (0, 1, .4)).visible_glossy = False
    RF, WH, tp = L.raft((0, 9, 7.2), .9)
    PI_ = K.prim("cylinder", "pip", L.STEEL(), None, loc=(0, 9.2, 3.0), radius=.085, depth=8.4, vertices=24)
    R_ = K.beam_mat("ray", (.65, 1, .65), .16, 2.)
    for i in range(6):
        K.prim("cone", "ray", R_, None, loc=(-5 + 2 * i, 11, 4), rot=(0, .30 - .11 * i, 0), radius1=1.2, radius2=.3, depth=12, vertices=36).visible_shadow = False
    q = random.Random(6)
    SL = []
    for j in range(13):
        for i in range(-3 - j, 4 + j):
            if len(SL) < 150:
                y = -.2 + .72 * j + q.uniform(-.2, .2)
                x = i * .62 + q.uniform(-.2, .2)
                SL.append(Sleeper((x, y, .05 + .10 * q.random()), q.uniform(.17, .26), len(SL)))
    fl = K.prim("plane", "lfl", K.pbr("lfl", (.10, .075, .035), .95, bump=.8, bscale=8, col2=(.05, .06, .03), cscale=1.2), None, loc=(0, 10, -.18), size=60)

    def anim(t, lt, u):
        for i, s in enumerate(SL):
            s.set(t * .8)
            s.E.location.z += .05 * math.sin(lt * 1.6 - s.p.y * .8)
        RF.rotation_euler = (.03 * math.sin(lt), .04 * math.sin(lt * 1.3), .3)
        cam((lerp(-1.3, 1.0, u), lerp(-3.6, -3.0, u), lerp(1.0, .7, u)), (0, 6, lerp(3.2, 2.6, u)), 24, roll=lerp(-.06, .05, u))
        return {}
    return anim


def s_probe(S, T):
    """That is why they measure her water all the time. A long string goes down past us with small glass eyes; from the top to the depth one after the other lights up green: quiet, quiet, quiet; each paints a ring of gold dust round it."""
    L.under(k=1., far=90)
    H_.gradient((0, 30, -34), (110, 76), [(0, (.001, .010, .010)), (.55, (.004, .06, .048)), (.85, (.03, .30, .21)), (1, (.30, .70, .46))], 1.)
    K.light("AREA", (-2.2, -2.8, 1.6), 60, (.8, 1, .8), 1.4, (0, 0, 0)).visible_glossy = False
    n = 9
    PR = []
    br = L.mat("ltb", (.62, .36, .07), .3, .9, bump=.2, bscale=20)
    K.tube("lin", [(0, 0, 6), (.02, 0, 0), (0, 0, -30)], .012, L.ROPE())
    for i in range(n):
        E = K.empty("prb", (0, 0, 1.6 - 2.5 * i))
        K.prim("cylinder", "pb", br, E, loc=(0, 0, .19), radius=.085, depth=.10, vertices=36, bevel=.015)
        K.prim("cylinder", "pb", br, E, loc=(0, 0, -.19), radius=.085, depth=.10, vertices=36, bevel=.015)
        K.prim("uv_sphere", "pg", L.mat("fgl", (.80, .92, .70), .02, coat=1., alpha=.14), E, scale=(.155, .155, .175), segments=44, ring_count=30).visible_shadow = False
        m = K.pbr("pl%d" % i, (.2, .8, .2), .5, emit=(.30, 1, .22), es=.1)
        K.prim("uv_sphere", "pl", m, E, radius=.075, segments=30, ring_count=20)
        LI = K.light("POINT", (0, -.3, 1.6 - 2.5 * i), 0, (.45, 1, .35), .1)
        LI.visible_glossy = False
        PR.append((E, m, LI))
    N = 900
    D = W.Dots(N, (1, .70, .22), 2.4, "dus")
    q = np.random.default_rng(3)
    i_, a, r, h = q.integers(0, n, N), q.uniform(0, 6.3, N), q.uniform(.35, 1.7, N), q.normal(0, .16, N)

    def anim(t, lt, u):
        c = lerp(1.7, -15.5, ease(seg(u, .06, .98)))
        L_ = []
        for i, (E, m, LI) in enumerate(PR):
            z = 1.6 - 2.5 * i
            k = seg(z - c, -.9, .1)
            f = k * (1 + .8 * math.exp(-max(0, z - c) * 1.6) * (k > 0))
            m.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"].default_value = .06 + 3.2 * f
            LI.data.energy = 16 * f
            E.rotation_euler = (0, .05 * math.sin(lt * 1.4 + i), lt * .3)
            L_.append(min(1, f))
        g = np.array(L_)[i_]
        D.set(np.stack([r * np.cos(a + lt * .3), .2 + r * np.sin(a + lt * .3), 1.6 - 2.5 * i_ + h], 1), .013 * g + 1e-5)
        cam((lerp(-1.4, 1.2, u), lerp(-3.0, -3.4, u), c + lerp(.5, .9, u)), (0, 0, c - .1), 29, roll=lerp(-.08, .06, u))
        return {}
    return anim


def s_count(S, T):
    """I will count! Three: he shuts the visor. Two: opens it again, breathes. One: shuts it, both claws to the wheel, pulls the head in."""
    W_, RF, WH, tp = scene(at=(.35, 1.2), seed=17.)
    b = L.burghi()
    z = L.ziad((1.15, .95, RZ), -.9)

    def anim(t, lt, u):
        W_.wave(t=t)
        bob = .015 * math.sin(lt * 1.6)
        RF.location.z = bob
        v = seg(u, .16, .20) - seg(u, .46, .50) + seg(u, .72, .76)
        bu(T, t, lt, b, -.25, .55, .45, z=RZ + bob, look=(.4, lerp(.1, -.3, seg(u, .6, .7))), wide=.8, brow=.8, nod=.10 * seg(u, .74, .84), arms=(lerp(2.6, 1.55, seg(u, .60, .72)) - .9 * seg(u, .30, .36) * (1 - seg(u, .42, .48)), 1.55), shake=.3 + .5 * u, blink=9)
        L.visor(v)
        WH.rotation_euler.y = .05 * math.sin(lt * 37) * u
        z.location.z = RZ + bob
        zi(T, t, z, (.20, -.24, 1.42, -1.3, .4), (-.20, -.24, 1.42, -1.3, .4), ease(seg(u, .55, .75)), brows=.8, lean=-.06, blink=lt - 1.4)
        cam((lerp(-1.3, .1, u), lerp(-3.1, -2.2, ease(u)), lerp(1.5, 1.6, u)), (lerp(.25, .0, u), .6, lerp(1.35, 1.48, u)), 30, roll=lerp(.05, -.04, u))
        return {}
    return anim


def s_drops(S, T):
    """The wheel turns, squeaking, round and round. Then: silence. Out of the steel mouth of the pipe comes one drop. And one more."""
    W_, RF, WH, tp = scene(at=(0, 1.0))
    b = L.burghi()
    D = [K.prim("ico_sphere", "drb", K.pbr("drb", (.35, .75, .55), .03, coat=1., alpha=.75, emit=(.4, .9, .6), es=.12), None, radius=.034, subdivisions=4) for _ in range(2)]

    def anim(t, lt, u):
        W_.wave(t=t)
        WH.rotation_euler.y = -7.5 * ease(seg(u, .0, .42))
        bu(T, t, lt, b, -.72, .85, 1.0, z=RZ, look=(.4, .3), wide=1., brow=.8, arms=(1.2, 1.55 + .25 * math.sin(lt * 15) * (1 - seg(u, .38, .42))), blink=9)
        L.visor(1)
        for i, o in enumerate(D):
            k = max(0, (u - (.48 + .25 * i)) * lt / max(u, 1e-3))
            g = seg(k, 0, .35)
            f = max(0, k - .45)
            o.location = (tp.x + .165, tp.y - .10, tp.z - .02 - .03 * g - 4.9 * f * f)
            o.scale = (max(1e-3, g), max(1e-3, g), max(1e-3, g * (1.3 if f <= 0 else 1.6)))
            o.hide_render = o.location.z < RZ
        cam((lerp(1.0, .55, u), lerp(-1.4, -1.0, u), lerp(1.5, 1.72, u)), (.03, 1.1, lerp(1.20, 1.36, u)), 31, roll=lerp(-.04, .04, u))
        return {}
    return anim


def s_look(S, T):
    """Nothing happened... From INSIDE the pipe up: a round piece of sky; his helmet comes over the rim like a moon, one big eye, then the other; far below, behind our back, a hum."""
    K.world((.16, .42, .36), 1.3)
    n, m = 70, 26
    gm = K.pbr("pin3", (.20, .24, .19), .38, .7, bump=.5, bscale=8, col2=(.24, .12, .04), cscale=2.)
    v = [(.62 * (1 + .012 * math.sin(j * 3.)) * math.cos(2 * PI * i / n), .62 * (1 + .012 * math.sin(j * 3.)) * math.sin(2 * PI * i / n), 4.6 * j / (m - 1)) for j in range(m) for i in range(n)]
    K.mesh("pin3", v, [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for j in range(m - 1) for i in range(n)], gm)
    for j in range(6):
        K.prim("torus", "pin3", gm, None, loc=(0, 0, .75 * j + .4), major_radius=.62, minor_radius=.022, major_segments=70)
    K.light("SUN", (1.2, -.8, 6), 3., (1, .88, .60), .05, (0, 0, 0))
    K.light("AREA", (0, .0, 3.9), 40, (.7, 1, .8), .9, (0, 0, 6)).visible_glossy = False
    b = L.burghi()
    b.scale = (1.15,) * 3
    LI = K.light("AREA", (0, 0, .2), 14, (1, .62, .22), .5, (0, 0, 5))
    LI.visible_glossy = False
    n2 = 90
    D = W.Dots(n2, (1, .74, .30), .9, "fz")
    q = np.random.default_rng(4)
    a, r, p = q.uniform(0, 6.3, n2), q.uniform(.2, .58, n2), q.uniform(0, 1, n2)

    def anim(t, lt, u):
        k = ease(seg(u, .02, .30))
        bu(T, t, lt, b, look=(.25 * math.sin(lt * 1.8), .1 + .2 * math.sin(lt * 1.2)), wide=.8, brow=.6, arms=(.6, .6), blink=lt - 1.2)
        L.visor(0)
        w = .12 * math.sin(lt * 1.5)
        b.rotation_euler = (PI / 2 + .02, 0, w)                                             # face down, looks into the pipe
        b.location = (lerp(1.6, .0, k) - 1.32 * 1.15 * math.sin(w), lerp(1.4, 1.30 * 1.15, k), 5.40 - .15 * k)
        LI.data.energy = 10 + 60 * seg(u, .7, 1.) ** 2
        zz = (p + lt * .35) % 1 * 4
        D.set(np.stack([r * np.cos(a), r * np.sin(a), zz], 1), .010 * seg(u, .55, 1.) * np.ones(n2) + 1e-5)
        cam((.10 * math.sin(lt), .06, lerp(.0, 1.1, u)), (0, .02, 5), 26, roll=lerp(-.12, .12, u) + .01 * seg(u, .7, 1.) * math.sin(lt * 40))
        return {}
    return anim


def s_burst(S, T):
    """He still hangs over the pipe. The raft begins to hum; rings run over the water; the planks jump; he lifts his head slowly... and the white fist comes out: the helmet flies, he sits down on his wheel, everything is foam."""
    W_, RF, WH, tp = scene(at=(0, 1.2), k=1.1)
    b = L.burghi()
    z = L.ziad((1.05, .95, RZ), -.8)
    HT = bpy.data.objects["lhat"]
    HD = HT.parent
    FO = L.Fountain((tp.x, tp.y, tp.z), 2600, .040, .13, 3)

    def anim(t, lt, u):
        t0 = .60
        k = max(0, (u - t0) * lt / max(u, 1e-3))
        on = u > t0
        r = seg(u, .12, t0) * (1 - .6 * on)
        j = .022 * r * math.sin(lt * 61)
        W_.wave(lambda X, Y: .008 * np.sin(X * 2 + t) + (.030 * r + .05 * on) * np.sin(9 * np.hypot(X, Y - 1.2) - lt * 16) * np.exp(-.55 * np.hypot(X, Y - 1.2)))
        RF.location.z, RF.rotation_euler = j - .06 * on * math.exp(-k * 3), (.4 * j, .5 * j, 0)
        lk = 1 - ease(seg(u, .42, .56))
        bk = ease(seg(k, 0, .35))
        bu(T, t, lt, b, lerp(-.50, -.98, bk), lerp(1.05, .80, bk), 1.2 - .7 * bk, z=RZ + j + .14 * math.sin(PI * seg(k, 0, .4)), look=(.5, lerp(-.5, .9, bk)), wide=1., brow=.9, nod=lerp(.35 * lk, -.25, bk), tilt=.10 * lk, arms=(lerp(1.2, 2.6, bk), lerp(1.4, 2.6, bk)), blink=9)
        if on:
            bpy.context.view_layer.update()
            HT.parent = None
            HT.location = (lerp(-.35, tp.x + .02, seg(k, 0, .15)), tp.y - .05, 1.75 + 5.2 * (1 - math.exp(-2.2 * k)))
            HT.rotation_euler = (3 * k, 5 * k, 2 * k)
        else:
            HT.parent = HD
            HT.location, HT.rotation_euler = (0, .02, .215), (0, 0, 0)
        L.visor(0)
        FO.set(t, 6.5 * (1 - math.exp(-2.4 * k)) if on else 0.001, .02)
        z.location.z = RZ + j
        zi(T, t, z, (.34, -.40, lerp(1.0, 1.46, bk), -1.2, .4), (-.34, -.40, lerp(1.0, 1.46, bk), -1.2, .4), ease(seg(u, .3, .45)), brows=.8, lean=-.12 * bk, pitch=-.15 * bk, blink=lt - 1.)
        cam((lerp(-.9, .3, u), lerp(-2.9, -3.6, seg(u, .55, .8)), lerp(1.55, 1.25, seg(u, .55, .8))), (0, 1, lerp(1.35, 2.15, ease(seg(u, .58, .85)))), 27, roll=lerp(-.05, .05, u) + .02 * on * math.exp(-k * 2) * math.sin(lt * 47) + .3 * j)
        return {}
    return anim


def s_flies(S, T):
    """Ziad! It is flying! At the top of the fountain, as high as the hills, his yellow helmet dances like a ball on the water; far below, very small, he stands with his claws up."""
    W_, RF, WH, tp = scene(at=(0, 9), c=(0, 12), r=(10, 9), k=1.1, trees=44)
    H0 = 7.2
    b = L.burghi()
    HT = bpy.data.objects["lhat"]
    HT.parent = None
    z = L.ziad((1.05, 8.75, RZ), -.8)
    FO = L.Fountain((tp.x, tp.y, tp.z), 3000, .045, .13, 3)

    def anim(t, lt, u):
        W_.wave(lambda X, Y: .03 * np.sin(5 * np.hypot(X, Y - 9) - lt * 9) * np.exp(-.3 * np.hypot(X, Y - 9)))
        FO.set(t, H0, .05 * math.sin(lt))
        HT.location = (.12 * math.sin(lt * 2.3), 9.3, 1.45 + H0 * .93 + .22 * math.sin(lt * 5))
        HT.rotation_euler = (.5 * math.sin(lt * 3), .5 * math.cos(lt * 2.6), lt * 4)
        HT.scale = (1.15,) * 3
        bu(T, t, lt, b, -1.05, 8.7, .2, z=RZ, look=(.3, .9), wide=1., brow=.9, nod=-.30, arms=(2.7 + .2 * math.sin(lt * 9), 2.7 - .2 * math.sin(lt * 9)), blink=9)
        zi(T, t, z, (.40, -.34, 1.40, -1.2, .4), (-.40, -.34, 1.40, -1.2, .4), 1, brows=.8, pitch=-.2, blink=9)
        cam((lerp(-1.9, 1.3, u), lerp(4.8, 4.4, u), lerp(9.6, 9.9, u)), (0, 9.2, lerp(7.3, 6.9, u)), 23, roll=lerp(-.10, .08, u))
        return {}
    return anim


def s_high(S, T):
    """About forty-five metres! With the speed of a fast train! From the shore: the thin white tree stands in the blue eye of the lake, twice as high as the trees; the camera shoots up along it, over the crown, sees the whole green country."""
    W_, RF, WH, tp = scene(at=(0, 11), c=(0, 12), r=(9.5, 8.4), k=1.15, trees=60, bush=50)
    FO = L.Fountain((tp.x, tp.y, tp.z), 3400, .050, .15, 3)
    q = random.Random(8)
    BD = []
    for i in range(6):
        E = K.empty("brd", (0, 0, 0))
        wg = [K.mesh("bw", [(0, -.05, 0), (s * .26, 0, .02), (s * .10, .07, 0), (0, .06, 0)], [(0, 1, 2, 3)], L.CREAM(), E, False) for s in (-1, 1)]
        K.prim("uv_sphere", "bb", L.CREAM(), E, scale=(.035, .11, .035), segments=16, ring_count=10)
        BD.append((E, wg, q.uniform(0, 6.3), q.uniform(2.2, 3.6), q.uniform(6.5, 9)))

    def anim(t, lt, u):
        W_.wave(lambda X, Y: .03 * np.sin(4 * np.hypot(X, Y - 11) - lt * 9) * np.exp(-.25 * np.hypot(X, Y - 11)))
        FO.set(t, 9.2, .06 * math.sin(lt * .8))
        for i, (E, wg, a, r, z) in enumerate(BD):
            x = a + lt * .8
            E.location, E.rotation_euler = (r * math.cos(x), 11.3 + r * math.sin(x), z), (0, .3, x + PI)
            for o, s in zip(wg, (-1, 1)):
                o.rotation_euler.y = -s * (.15 + .55 * math.sin(lt * 10 + i))
        e = ease(seg(u, .25, .95))
        cam((lerp(-3.4, 2.4, ease(u)), lerp(-1.2, 1.6, e), lerp(1.2, 12.6, e)), (0, 11.3, lerp(4.4, 7.2, e)), 26, roll=lerp(.07, -.08, u))
        return {}
    return anim


def s_breathes(S, T):
    """She is breathing! Bare-headed in the rain of drops he turns with open claws, wet and shining, the low sun makes every drop gold; Ziad behind him laughs, arms up."""
    W_, RF, WH, tp = scene("dusk", (0, 1.8), k=2.1)
    b = L.burghi()
    HT = bpy.data.objects["lhat"]
    HT.hide_render = True
    for o in HT.children_recursive:
        o.hide_render = True
    z = L.ziad((.95, 1.05, RZ), -.35)
    FO = L.Fountain((tp.x, tp.y, tp.z), 2200, .035, .16, 3, (1, .92, .62), .55)
    n = 420
    D = W.Dots(n, (1, .84, .45), 1.1, "ran")
    q = np.random.default_rng(3)
    X = q.uniform((-3, -1.6, 0), (3, 2.4, 3.6), (n, 3))
    s = q.uniform(.004, .009, n)

    def anim(t, lt, u):
        W_.wave(lambda X_, Y_: .012 * np.sin(X_ * 14 + lt * 9) * np.sin(Y_ * 13 - lt * 8) + .02 * np.sin(6 * np.hypot(X_, Y_ - 1.8) - lt * 9) * np.exp(-.5 * np.hypot(X_, Y_ - 1.8)))
        FO.set(t, 5.5, .05)
        P = X.copy()
        P[:, 2] = .02 + (X[:, 2] - lt * 3.1) % 3.6
        D.set(P, s)
        bu(T, t, lt, b, -.35, .65, .25 + .5 * math.sin(lt * 1.7), z=RZ + .05 * abs(math.sin(lt * 5)), look=(.2 * math.sin(lt * 2), .5), wide=.6, brow=.6, tilt=.14 * math.sin(lt * 2.5), nod=-.14, arms=(2.5 + .25 * math.sin(lt * 5), 2.5 - .25 * math.sin(lt * 5)), blink=lt - 1.5)
        zi(T, t, z, (.50, -.20, 1.62 + .05 * math.sin(lt * 6), -1.3, .3), (-.50, -.20, 1.62 - .05 * math.sin(lt * 6), -1.3, .3), ease(seg(lt, 0, .4)), brows=.6, pitch=-.12, blink=lt - 1.)
        cam((lerp(-1.3, .9, u), lerp(-3.0, -2.6, u), lerp(1.25, 1.55, u)), (.15, .9, lerp(1.42, 1.50, u)), 28, roll=lerp(-.06, .06, u))
        return {}
    return anim
