"""FILM 22, scene 1: a wall with a skin.

Lines: (an engine, a shovel bites into rock; a dull clang; stones roll) 0 Z a worker digs in a mine and hits something harder than any rock | 1 B did he find a treasure? | 2 Z no. The stone fell... and behind it appeared a skin! | 3 B whose skin? | 4 Z the skin of an armoured beast that has been sleeping here for a hundred and ten million years! (one deep breath in the dark) |
5 B a dragon! It is a dragon! Bring a knight! | 6 Z and who is the knight? (clatter: a pan falls on a head and stays there) | 7 B me! Who else?
"""
import math
import random

try:
    import bpy
    import cast as C
    import clinic as M
    import scute as Y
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
SOURCES = [(0, 0, "National Geographic"), (4, 4, "Current Biology 2017")]


def shots(T):
    w, e = T.w, T.we
    return [dict(t0=0, f=live(s_dig)), dict(t0=1.25, f=live(s_clang)), dict(t0=w(0) - .3, f=live(s_cab)), dict(t0=w(1) - .3, f=live(s_treasure)), dict(t0=w(2) - .3, f=live(s_skin)), dict(t0=w(3) - .3, f=live(s_whose)), dict(t0=w(4) - .3, f=live(s_beast)),
            dict(t0=e(4) + .15, f=live(s_breath)), dict(t0=w(5) - .3, f=live(s_dragon)), dict(t0=w(6) - .3, f=live(s_who)), dict(t0=e(6) + .1, f=live(s_pan)), dict(t0=w(7) - .3, f=live(s_me))]


def pit(k=1., dark=.6):
    """The mine by night: a wall of rock in steps, lamps, dust."""
    A.air("dusk", .16 * k)
    K.world((.018, .022, .018), 1)
    n, m = 170, 90
    v = []
    for i in range(n):
        x = -17 + 34 * i / (n - 1)
        for j in range(m):
            u = j / (m - 1)
            z = 9.5 * u
            s = math.floor(z / 2.4)
            y = 3.2 + 1.5 * s + .5 * seg(z / 2.4 % 1, .8, 1) * 2
            r = .55 * K.fbm(x * .55, z * .7, 3, 5) + .12 * K.fbm(x * 3, z * 3, 5, 3)
            v.append((x, y + r, z - .1))
    K.mesh("pw", v, [(i * m + j, (i + 1) * m + j, (i + 1) * m + j + 1, i * m + j + 1) for i in range(n - 1) for j in range(m - 1)], Y.ROCK(), None)
    A.ground((50, 40), -8, .16, 4, Y.ROCK())
    K.light("AREA", (-7, -4, 8), 900 * k, (1, .72, .38), 2.5, (0, 3, 1)).visible_glossy = False
    K.light("AREA", (8, -6, 9), 950 * k, (.30, 1, .72), 3., (0, 3, 1)).visible_glossy = False


def s_dig(S, T):
    """A pit by night: the shovel of a mine, high as a house, swings its bucket with a roar through the light of its own lamps into the wall; stones fly past the lens."""
    pit()
    SH = Y.Shovel((.6, -4.6, 0), PI, .95)
    BR = Y.Burst((.2, 2.7, 1.6), 34, 3, (2.2, 3.6), (.05, .22))
    DU = Y.dust(700, (.2, 2.3, 1.4), (1.6, .8, 1.0))

    def anim(t, lt, u):
        k = ease(seg(lt, .0, .75))
        SH.E.location.y = lerp(-5.0, -2.6, k)
        SH.dig(k, seg(lt, .6, .8), t)
        BR.set(lt - .72)
        DU(lt - .72)
        q = .03 * seg(lt, .7, .75) * math.sin(lt * 70)
        cam((lerp(-4.6, -3.2, ease(u)), lerp(-6.6, -4.6, u), lerp(.7, 1.3, u) + q), (lerp(-.2, .0, u), lerp(-.6, 1.0, u), lerp(2.0, 1.8, u) + q), 21, roll=lerp(.10, -.04, u))
        return {}
    return anim


def s_clang(S, T):
    """Close: the steel teeth hit a curved plate in the rock: a dull clang, sparks; one tooth of the bucket breaks off."""
    pit(.9)
    SH = Y.Shovel((.1, -1.9, .1), PI, .95, lamps=120)
    N = Y.Nodo((.1, 3.75, .45), -PI / 2, 1.25, "stone", front=True, legs=False)
    N.set(0, lid=1., breathe=0)
    BR = Y.Burst((.1, 2.5, 1.5), 40, 5, (1.6, 3.2), (.03, .15))
    SP = Y.Burst((.1, 2.4, 1.55), 46, 8, (3., 5.), (.007, .016), m=K.pbr("d_spk", (1, .62, .16), .4, emit=(1, .50, .10), es=9.), spread=1.8)
    DU = Y.dust(500, (.1, 2.3, 1.2), (1.4, .7, .8), 4)

    def anim(t, lt, u):
        b = math.exp(-5 * max(0, lt - .10)) * (lt > .10)
        SH.dig(1 - .22 * b * abs(math.sin(lt * 14)), b, t)
        SP.set(lt - .10), BR.set(lt - .14), DU(lt - .14, .8)
        cam((lerp(-1.7, -1.1, ease(u)), lerp(.1, .4, u), lerp(1.0, 1.35, u) + .05 * b * math.sin(lt * 80)), (lerp(.2, .1, u), 2.6, lerp(1.45, 1.30, u)), 24, roll=lerp(-.09, .05, u) + .03 * b * math.sin(lt * 60))
        return {}
    return anim


def s_cab(S, T):
    """A worker digs in a mine. The driver jumps from the cab, lamp on the helmet, lifts a lump, taps it with the knuckles; on the lump a round scale shines."""
    pit(1.1)
    SH = Y.Shovel((2.6, -1.2, 0), PI - .5, .9, lamps=80)
    SH.dig(.55)
    m = Y.worker((-.3, .5, 0), .25, beam=160)
    LP = K.empty("lp", (0, 0, 0))
    Y.stone((0, 0, 0), .17, 4, par=LP)
    for i, a in enumerate((-.7, 0, .7)):
        K.prim("uv_sphere", "lp", Y.HORN(), LP, loc=(.075 * a, -.125 + .02 * a * a, .055 - .02 * abs(a)), scale=(.036, .022, .042), segments=26, ring_count=16)
    BR = Y.Burst((0, 2.6, .5), 20, 6, (.4, 1.), (.05, .2))
    BR.set(9)
    A.key(1.2, (-.3, .3, 1.2))

    def anim(t, lt, u):
        k = ease(seg(u, .10, .35))
        tp = abs(math.sin(lt * 7)) * seg(u, .5, .56) * (1 - seg(u, .78, .84))
        h = Vector((-.18, -.42, lerp(.55, 1.18, k)))
        m.arm(-1, tuple(h))
        m.arm(1, (.14 - .10 * tp, -.44, lerp(.7, 1.30, k) - .03 * tp))
        LP.location = m.E.matrix_basis @ (h + Vector((.08, -.06, .07)))
        LP.rotation_euler = (.2, 0, .3 + .5 * u)
        m.look(lerp(-.4, .1, k), lerp(-.8, -.2, k), 1.2 if u > .7 else 1, .6 * (u > .75))
        m.E.location.z = .10 * abs(math.sin(PI * seg(u, 0, .10)))
        cam((lerp(.9, -.65, ease(u)), lerp(-1.9, -1.35, u), lerp(1.1, 1.45, u)), (lerp(.0, -.28, u), .5, lerp(1.10, 1.27, u)), 26, roll=lerp(.06, -.05, u))
        return {}
    return anim


def s_treasure(S, T):
    """Did he find a treasure? Burghi pops up from a heap of rubble behind the driver, a sieve before his eyes, both eyes behind the holes like coins."""
    pit(1.1)
    b = Y.burghi(pot=False, colander=False)
    for i in range(34):
        q = random.Random(i)
        a, r = q.uniform(0, 6.28), q.uniform(.25, 1.0)
        Y.stone((r * math.cos(a), .55 + .6 * r * math.sin(a), .10 * (1.1 - r)), q.uniform(.10, .26), i)
    SV = K.empty("sv", (0, 0, 0))
    K.prim("torus", "sv", Y.WALN(), SV, rot=(PI / 2, 0, 0), major_radius=.20, minor_radius=.022, major_segments=70)
    for i in range(-5, 6):
        l = math.sqrt(max(.001, .2 ** 2 - (i * .036) ** 2))
        K.tube("sv", [(i * .036, 0, -l), (i * .036, 0, l)], .0035, Y.BRASS(), SV)
        K.tube("sv", [(-l, .004, i * .036), (l, .004, i * .036)], .0035, Y.BRASS(), SV)
    A.key(1.3, (0, .4, 1.2))

    def anim(t, lt, u):
        k = 1 - (1 - seg(u, .0, .22)) ** 3
        s = math.sin(lt * 9)
        bu(T, t, lt, b, .0, .55, .10 * math.sin(lt * 3), z=lerp(-1.1, .12, k) + .05 * abs(s) * (u > .5), look=(.4 * math.sin(lt * 5), -.1), wide=1, brow=1, tilt=.08 * s, arms=(2.0, 1.0), blink=9)
        bpy.context.view_layer.update()
        H = bpy.data.objects["b_head"].matrix_world
        f = ease(seg(u, .45, .7))
        SV.location = H @ Vector((lerp(-.02, -.30, f), -.42, lerp(.26, .10, f)))
        SV.rotation_euler = (.1, .3 * s * .3 + .7 * f, .15)
        cam((lerp(-.8, .45, ease(u)), lerp(-1.5, -1.2, u), lerp(.8, 1.2, u)), (0, .5, lerp(.95, 1.15, u)), 25, roll=lerp(-.07, .06, u))
        return {}
    return anim


def s_skin(S, T):
    """No. The stone fell... and behind it appeared a skin! Slabs slide off the wall one after the other; Ziad's lantern passes over plates in rows, scales as fine as beads."""
    N = Y.mine(1.1)
    z = Y.ziad((0, 0, 0), 0)
    LA, L_ = Y.lamp(None, 1., 60)
    q = random.Random(3)
    SB = []
    for i in range(22):
        o = Y.stone((0, 0, 0), q.uniform(.20, .40), i, flat=1.)
        SB.append((o, -2.0 + 3.9 * i / 21 + q.uniform(-.1, .1), q.uniform(.15, 1.05), .05 + .33 * i / 22 + q.uniform(0, .08), q.uniform(-3, 3)))
    A.key(.9, (0, 1., 1.))

    def anim(t, lt, u):
        for o, x, zz, d, a in SB:
            f = seg(u, d, d + .16)
            o.location = (x + .06 * a * f, 1.72 - .75 * f, lerp(zz, .08, f * f))
            o.rotation_euler = (a * f, a * .5 * f, a)
        x = lerp(-1.3, 1.45, ease(seg(u, .10, .95)))
        g = math.sin(lt * 5)
        z.location, z.rotation_euler = (x, .55, 0), (0, 0, PI - .35)
        h = Vector((-.22, -.42, 1.30 + .02 * g))
        zi(T, t, z, (.30, -.30, 1.10 + .03 * g, 0, .1), (h.x, h.y, h.z, .1, .8), 1, yaw=.45, pitch=.12, brows=.9, blink=lt - 1.7)
        LA.location, LA.rotation_euler = z.matrix_basis @ (h + Vector((0, -.03, -.03))), (.08 * g, .05 * g, 0)
        cam((lerp(-2.3, -.6, ease(u)), lerp(-2.3, -1.75, u), lerp(1.15, 1.45, u)), (lerp(-1.0, .05, ease(u)), 1.9, lerp(.95, .85, u)), 23, roll=lerp(-.07, .06, u))
        return {}
    return anim


def s_whose(S, T):
    """Whose skin? Burghi's face very close to the wall, nose to nose with a scale; a claw knocks; dust falls on his screw."""
    N = Y.mine(1.05)
    b = Y.burghi(pot=False, colander=False)
    K.light("POINT", (-.6, .1, 1.5), 34, (1, .72, .38), .12)

    def anim(t, lt, u):
        k = abs(math.sin(lt * 8)) * seg(u, .1, .15) * (1 - seg(u, .5, .55))
        s = math.sin(lt * 30) * .010 * seg(u, .6, .65)
        bu(T, t, lt, b, .55 + s, 1.12, -PI / 2 - .30, z=.0, look=(-.3, -.5), wide=.8, brow=.9, tilt=.12, nod=.12, arms=(1.5 + .35 * k, .8), blink=lt - .8)
        cam((lerp(-.9, -.35, ease(u)), lerp(-.95, -.65, u), lerp(1.25, 1.1, u)), (lerp(.25, .30, u), 1.35, lerp(.95, .95, u)), 26, roll=lerp(.07, -.05, u))
        return {}
    return anim


def s_beast(S, T):
    """The skin of an armoured beast that has been sleeping here for a hundred and ten million years! The camera glides along the whole giant from the broken end over plates and the great spike to the head with the closed eye; small in front Ziad with the lantern."""
    N = Y.mine(1.15)
    z = Y.ziad((0, 0, 0), 0)
    LA, L_ = Y.lamp(None, 1., 80)
    A.key(.8, (-.5, 1.2, 1.))

    def anim(t, lt, u):
        k = ease(seg(u, .02, .82))
        x = lerp(1.2, -2.75, k)
        g = math.sin(lt * 6)
        z.location, z.rotation_euler = (x, .85, .012 * abs(g)), (0, 0, PI - .9 + .5 * k)
        h = Vector((-.26, -.36, 1.22 + .02 * g))
        zi(T, t, z, (.28, -.26, 1.06 - .03 * g, 0, .2), (h.x, h.y, h.z, .1, .8), 1, yaw=.35, pitch=.18, brows=.8, blink=lt - 2.3)
        LA.location, LA.rotation_euler = z.matrix_basis @ (h + Vector((0, -.03, -.03))), (.08 * g, .05 * g, 0)
        cam((lerp(1.9, -.75, k), lerp(-2.5, -1.15, k), lerp(1.75, 1.0, k)), (lerp(.5, -1.45, k), 2.1, lerp(.85, .60, k)), lerp(22, 25, u), roll=lerp(.07, -.04, u))
        return {}
    return anim


def s_breath(S, T):
    """One deep breath in the dark: only the head in the last light; dust before the nostril is drawn in... and blown out. Did it breathe?"""
    N = Y.mine(.42)
    K.light("SPOT", (-2.3, .4, 1.7), 170, (1, .70, .34), .2, (-1.6, 2.2, .45)).data.spot_size = .7
    n = 420
    D_ = W.Dots(n, (1, .72, .36), .5, "du")
    q = np.random.default_rng(4)
    P = np.column_stack([q.uniform(-.7, .1, n), q.normal(0, .16, n), q.normal(0, .14, n)])

    def anim(t, lt, u):
        s = math.sin(PI * 2 * seg(u, .05, 1.))
        N.set(t, lid=1., breathe=0, look=(0, .02 * s))
        x = P[:, 0] + .28 * s * np.exp(P[:, 0])
        D_.set(np.column_stack([-1.95 + x, 1.95 + P[:, 1] * (1 - x) + .02 * np.sin(t + 9 * P[:, 1]), .45 + P[:, 2] * (1 - x)]), .0026)
        cam((lerp(-2.5, -2.15, ease(u)), lerp(.75, .95, u), lerp(.75, .62, u)), (lerp(-1.55, -1.62, u), 2.05, lerp(.42, .43, u)), 32, roll=lerp(.05, -.03, u))
        return {}
    return anim


def s_dragon(S, T):
    """A dragon! It is a dragon! Bring a knight! Burghi shoots backwards on his wheel past three workers and turns them like skittles; helmets fly."""
    pit(1.25)
    b = Y.burghi(pot=False, colander=False)
    MN = [Y.worker((x, 1.1 + .25 * i, 0), .3 * (-1) ** i, .92, ((.46, .22, .05), (.05, .16, .10), (.40, .10, .03))[i], ((.10, .05, .02), None, (.40, .36, .28))[i]) for i, x in enumerate((-1.25, .15, 1.35))]
    A.key(1.3, (0, .4, 1.1))

    def anim(t, lt, u):
        k = seg(u, .0, .75)
        x = lerp(-2.0, 1.25, ease(k))
        s = math.sin(lt * 12)
        bu(T, t, lt, b, x, .25 + .25 * math.sin(k * 6), .9 * math.sin(lt * 4), z=.05 * abs(s), look=(-.3 * s, .2), wide=1.2, brow=1, tilt=-.20 + .10 * s, arms=(2.5 + .3 * s, 2.5 - .3 * s), blink=9, shake=.5)
        for i, m in enumerate(MN):
            f = ease(seg(k, .18 + .27 * i, .42 + .27 * i))
            m.E.rotation_euler.z = .3 * (-1) ** i + 6.28 * f
            m.E.location.z = .16 * math.sin(PI * f)
            m.arm(-1, (-.42, -.18, .85 + .75 * f)), m.arm(1, (.42, -.18, .85 + .75 * f))
            m.look(.5 * s * f, .2, 1.3 if f > .1 else 1, .9 * (f > .1))
        cam((lerp(-1.2, .9, ease(u)), lerp(-2.5, -2.2, u), lerp(1.0, 1.45, u)), (lerp(-.6, .55, ease(u)), .6, lerp(1.0, 1.05, u)), 22, roll=lerp(-.08, .07, u))
        return {}
    return anim


def s_who(S, T):
    """And who is the knight? Ziad looks round, a hand over the eyes; behind him, out of sight for him, a tower of pans on a shelf of the canteen begins to lean."""
    pit(1.15)
    z = Y.ziad((0, 0, 0), 0)
    K.prim("cube", "tb", Y.WALN(), None, loc=(.95, 1.35, .72), scale=(.55, .28, .03), size=2, bevel=.01)
    for x in (.50, 1.40):
        K.prim("cube", "tb", Y.WALN(), None, loc=(x, 1.35, .35), scale=(.03, .25, .35), size=2, bevel=.01)
    PN = []
    for i, r in enumerate((.26, .24, .22, .19, .16)):
        E = K.empty("pn", (.95, 1.35, .75 + .17 * i))
        V.lathe("pn", [(0, 0), (r * .92, 0), (r, .02), (r, .15), (r + .02, .155), (r + .02, .165), (r - .01, .165), (r - .012, .02), (0, .018)], (Y.COPPER, Y.TIN, Y.ENAM, Y.COPPER, Y.TIN)[i](), E, n=70)
        K.tube("pn", [(r, 0, .12), (r + .16, 0, .15), (r + .28, 0, .16)], .018, Y.INK(), E, [1, 1, .8])
        E.rotation_euler.z = i * 1.3
        PN.append(E)
    A.key(1.3, (.2, .4, 1.2))

    def anim(t, lt, u):
        g = math.sin(lt * 2.4)
        z.location, z.rotation_euler = (-.35, .35, 0), (0, 0, -.1 + .3 * g)
        zi(T, t, z, (.30, -.19, .98, 1.05, .35), (-.10, -.30, 1.60, .4, .1), 1, yaw=.5 * g, pitch=-.03, brows=.6, blink=lt - .9)
        k = ease(seg(u, .35, 1.))
        for i, E in enumerate(PN):
            E.location.x = .95 - .035 * i * i * k - .02 * math.sin(lt * 5 + i * .6) * k * i
            E.rotation_euler.y = -.05 * i * k
        cam((lerp(-.9, .35, ease(u)), lerp(-1.9, -1.6, u), lerp(1.35, 1.5, u)), (lerp(.0, .28, u), .6, lerp(1.20, 1.18, u)), 25, roll=lerp(-.05, .06, u))
        return {}
    return anim


def s_pan(S, T):
    """Clatter: from above falls the biggest pot; it lands on Burghi's head and rings; his eyes turn round once; it stays."""
    pit(1.2)
    b = Y.burghi(colander=False)
    PT = bpy.data.objects["kpot"]
    L0 = PT.location.copy()
    LI = Y.lid()
    SP = Y.spoon()
    A.key(1.4, (0, .2, 1.1))

    def anim(t, lt, u):
        f = seg(lt, .05, .34)
        a = math.exp(-5 * max(0, lt - .34)) * (lt > .34)
        PT.location = L0 + Vector((0, 0, 1.5 * (1 - f * f)))
        PT.rotation_euler = (-.08 + .5 * (1 - f), .07 + .22 * a * math.sin(lt * 26), 0)
        r = 6.28 * ease(seg(lt, .40, 1.0))
        bu(T, t, lt, b, 0, .35, 0, z=-.10 * a * abs(math.cos(lt * 18)), look=(.8 * math.sin(r), .8 * math.cos(r) - .8 * (1 - seg(lt, .3, .5))), wide=lerp(.2, 1.1, seg(lt, .3, .38)), brow=.6, tilt=.12 * a * math.sin(lt * 22), arms=(.6 + 1.2 * a, .6 + 1.2 * a), blink=9)
        for O, x, w in ((LI, -.75, .55), (SP, .75, .75)):
            g = seg(lt, w - .35, w)
            q = math.exp(-4 * max(0, lt - w)) * (lt > w)
            O.location = (x, .1, lerp(2.6, .10 if O is LI else .06, g * g) + .16 * q * abs(math.sin(lt * 11)))
            O.rotation_euler = (-PI / 2 + .3 * q * math.sin(lt * 20), 0, 3 * (1 - g))
        cam((lerp(.7, -.35, ease(u)), lerp(-2.0, -1.6, u), lerp(.95, 1.25, u)), (0, .3, lerp(1.10, 1.15, u)), 25, roll=lerp(.07, -.05, u))
        return {}
    return anim


def s_me(S, T):
    """Me! Who else? Burghi strikes a pose: pot, colander, lid and spoon; the shovel's lamps light him from behind like a hero; the spoon droops."""
    pit(1.1)
    SH = Y.Shovel((2.5, 3.2, 0), -.35, 1., lamps=160)
    SH.dig(.2)
    b = Y.burghi()
    LI, SP = Y.lid(), Y.spoon()
    for x in (-1.0, 1.4):
        K.prim("cone", "bm", K.pbr("d_bm", (1, .74, .36), 1., alpha=.018, emit=(1, .62, .24), es=.25), None, loc=(x * .9, 1.9, 1.5), rot=(PI / 2 + .10, 0, x * .12), radius1=.75, radius2=.10, depth=4.4, vertices=60)
    A.key(1.4, (0, .0, 1.1))

    def anim(t, lt, u):
        k = 1 - (1 - seg(u, .0, .22)) ** 3
        s = math.sin(lt * 3)
        dr = ease(seg(u, .62, .85))
        bu(T, t, lt, b, 0, .15, lerp(-2.6, .12, k), z=.10 * math.sin(PI * seg(u, 0, .2)), look=(.0, .1), wide=.4, brow=-.5 + 1.2 * dr, tilt=.05 * s, nod=-.08, arms=(1.3, lerp(2.7, 2.35, dr)), blink=lt - 1.3)
        Y.arm(b, LI, SP, tip=lerp(.0, 1.1, dr))
        cam((lerp(-.9, .5, ease(u)), lerp(-1.9, -1.65, u), lerp(.45, .95, u)), (0, .2, lerp(1.05, 1.12, u)), 24, roll=lerp(-.09, .05, u))
        return {}
    return anim
