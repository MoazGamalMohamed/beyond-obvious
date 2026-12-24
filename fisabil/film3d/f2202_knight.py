"""FILM 22, scene 2: the knight arrives.

Lines: (a horn, out of tune; pans rattle) 0 B I am the knight Burghi! And this is my sword! | 1 Z this is a spoon... for soup | 2 B and this is my armour! | 3 Z this is the lid of a pot. And the pot is on your head | 4 B do not mock. Where is the dragon? | 5 Z in front of you. Look at the wall (a lamp turns; row after row of plates light up) |
6 B armour upon armour! And two spikes on the shoulders! | 7 Z and a face... and a closed eye | 8 B does it breathe fire? | 9 Z no. This is a dinosaur. And nobody ever saw one like it before! | 10 B then... do not wake it!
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
SOURCES = [(9, 9, "Current Biology 2017")]


def shots(T):
    w, e = T.w, T.we
    return [dict(t0=0, f=live(s_ride)), dict(t0=w(0) - .3, f=live(s_sword)), dict(t0=w(1) - .3, f=live(s_soup)), dict(t0=w(2) - .3, f=live(s_armour)), dict(t0=w(3) - .3, f=live(s_lid)), dict(t0=w(4) - .3, f=live(s_where)), dict(t0=w(5) - .3, f=live(s_look)),
            dict(t0=e(5) + .1, f=live(s_rows)), dict(t0=w(6) - .3, f=live(s_spikes)), dict(t0=w(7) - .3, f=live(s_face)), dict(t0=w(8) - .3, f=live(s_fire)), dict(t0=w(9) - .3, f=live(s_new)), dict(t0=w(10) - .3, f=live(s_hush))]


def cave(k=1.):
    """The mouth of the mine at blue hour: a rock face with a wide opening like jaws; timber props as teeth; warm light inside; a path with small flags."""
    A.air("eve", 1.35 * k)
    n, m = 190, 100
    v = []
    for i in range(n):
        x = -17 + 34 * i / (n - 1)
        for j in range(m):
            z = (5.6 + 1.5 * K.fbm(x * .35, 2, 9, 4) + .9 * math.exp(-(x / 3.5) ** 2)) * (j / (m - 1)) ** 1.1 - .2
            r = math.hypot(x / 1.85, (z - .35) / 1.9)
            hole = 1 - seg(r, .82, 1.12)
            y = 4.2 + .22 * z + .9 * K.fbm(x * .45, z * .6, 4, 5) + .18 * K.fbm(x * 2.4, z * 2.4, 6, 4) - .75 * math.exp(-((r - 1.25) / .32) ** 2) + 9 * ease(hole)
            v.append((x, y, z))
    K.mesh("cv", v, [(i * m + j, (i + 1) * m + j, (i + 1) * m + j + 1, i * m + j + 1) for i in range(n - 1) for j in range(m - 1)], Y.ROCK(), None)
    g = mat("cv_g", (.10, .080, .045), .95, bump=1., bscale=5, col2=(.055, .060, .034), cscale=.9)
    A.ground((60, 50), 4, .14, 4, g)
    for i, x in enumerate((-1.25, -.75, -.25, .25, .75, 1.25)):                  # teeth
        h = .42 + .10 * ((i * 7) % 3)
        K.prim("cone", "cv", Y.ROCK(), None, loc=(x * 1.05, 3.55, 2.33 - .22 * abs(x) - h / 2), rot=(PI, 0, .7 * i), radius1=.15, radius2=.012, depth=h, vertices=9)
    K.light("POINT", (0, 6.6, 1.3), 260, (1, .52, .16), .5)
    K.light("AREA", (0, 4.8, .4), 60, (1, .50, .14), 1.4, (0, 2, 1.5)).visible_glossy = False
    for q in (-1, 1):                                                            # eyes: two lanterns over the mouth
        E, _ = Y.lamp(None, 2.6, 60)
        E.location = (q * 1.05, 3.1, 3.55)


def s_ride(S, T):
    """A horn, out of tune: before the mouth of the mine that looks like the jaws of a dragon, the knight rides up on his wheel over a hill, spoon raised; at every bump the pots rattle."""
    cave()
    b = Y.burghi()
    LI, SP = Y.lid(), Y.spoon()

    def anim(t, lt, u):
        y = lerp(-2.6, 1.0, ease(u))
        j = abs(math.sin(lt * 11))
        bu(T, t, lt, b, lerp(-1.1, -.1, u), y, PI - .3, z=.05 * j, look=(0, .2), wide=.2, tilt=.06 * math.sin(lt * 11), arms=(1.4, 2.6 + .2 * j), blink=9)
        bpy.data.objects["kpot"].rotation_euler = (-.08 + .08 * j, .07 + .06 * math.sin(lt * 23), 0)
        Y.arm(b, LI, SP, tip=.15 * j)
        cam((lerp(-2.4, -1.5, ease(u)), lerp(-4.6, -3.6, u), lerp(.45, .9, u)), (lerp(-.4, .0, u), 2.0, lerp(1.6, 1.75, u)), 22, roll=lerp(-.09, .03, u))
        return {}
    return anim


def s_sword(S, T):
    """I am the knight Burghi! And this is my sword! He turns to us, draws the spoon from behind his back; the bowl flashes in the evening."""
    cave()
    b = Y.burghi()
    LI, SP = Y.lid(), Y.spoon()
    A.key(1.4, (0, 0, 1.1))

    def anim(t, lt, u):
        k = 1 - (1 - seg(u, .46, .62)) ** 3
        s = math.sin(lt * 4)
        bu(T, t, lt, b, 0, .1, lerp(-.35, .20, k) + .04 * s, z=.03 * abs(s), look=(lerp(.0, .5, k), lerp(.1, .5, k)), wide=.3, brow=-.6, tilt=.05 * s, nod=-.05, arms=(1.3, lerp(.6, 2.75, k)), blink=lt - 1.2)
        Y.arm(b, LI, SP, tip=lerp(-1.6, .05, k), sway=.12 * s * k)
        cam((lerp(.9, -.45, ease(u)), lerp(-2.2, -1.75, u), lerp(.55, 1.0, u)), (lerp(.05, .08, u), .1, lerp(1.0, 1.22, u)), 24, roll=lerp(.08, -.05, u))
        return {}
    return anim


def s_soup(S, T):
    """This is a spoon... for soup. Ziad comes with a bowl, dips the sword in, tastes."""
    cave()
    z, b = Y.ziad((0, 0, 0), 0), Y.burghi()
    LI, SP = Y.lid(), Y.spoon()
    BW = K.empty("bw", (0, 0, 0))
    V.lathe("bw", [(0, 0), (.06, 0), (.12, .035), (.14, .09), (.132, .09), (.11, .04), (0, .018)], Y.ENAM(), BW, n=60)
    K.prim("cylinder", "bw", mat("sp_s", (.60, .20, .02), .2, coat=1.), BW, loc=(0, 0, .066), radius=.126, depth=.006, vertices=50)
    A.key(1.4, (0, .1, 1.2))

    def anim(t, lt, u):
        d = math.sin(PI * seg(u, .15, .50))
        g = math.sin(lt * 2.2)
        z.location, z.rotation_euler = (-.42, .12, 0), (0, 0, .55)
        h = Vector((-.16, -.42, 1.16 + .01 * g))
        zi(T, t, z, (.16, -.42, lerp(1.24, 1.36, seg(u, .5, .7)), -.3, .7), (h.x, h.y, h.z, .9, .5), 1, yaw=.22, pitch=lerp(.22, .02, seg(u, .5, .65)), brows=.6, blink=lt - 1.6)
        BW.location, BW.rotation_euler = z.matrix_basis @ (h + Vector((.03, -.05, .02))), (.05 * g, 0, 0)
        bu(T, t, lt, b, .62, .20, -.70, look=(-.6, lerp(.0, -.3, d)), wide=.6, brow=lerp(-.4, .8, seg(u, .5, .7)), tilt=-.06, arms=(1.0, 1.6), blink=lt - .7)
        Y.arm(b, LI, None)
        c = z.matrix_basis @ Vector((.10, -.46, lerp(1.34, 1.52, seg(u, .5, .7))))
        SP.location, SP.rotation_euler = (c.x + .10, c.y, c.z + .06 - .12 * d + .22), (0, lerp(PI + .35, PI - .6, seg(u, .5, .7)), 0)
        cam((lerp(.8, -.35, ease(u)), lerp(-1.85, -1.5, u), lerp(1.25, 1.4, u)), (.05, .1, lerp(1.18, 1.24, u)), 25, roll=lerp(-.06, .05, u))
        return {}
    return anim


def s_armour(S, T):
    """And this is my armour! He drums with his claws on the colander; from every hole a little jet of dust; inside a ladle falls."""
    cave()
    b = Y.burghi()
    LI = Y.lid()
    LI.location, LI.rotation_euler = (-.62, .0, .26), (.25, 0, .3)
    A.key(1.5, (0, 0, .9))
    n = 160
    D_ = W.Dots(n, (.70, .56, .32), .12, "du")
    q = np.random.default_rng(2)
    a, th, ph = q.uniform(0, 6.28, n), q.uniform(.1, 1.0, n), q.random(n)

    def anim(t, lt, u):
        s = math.sin(lt * 16)
        r = seg(u, .1, .2) * (1 - seg(u, .85, .95))
        bu(T, t, lt, b, 0, .05, .05 * s, look=(.0, -.4), wide=.2, brow=-.5, tilt=.04 * s, nod=.06, arms=(.95 + .25 * s * r, .95 - .25 * s * r), blink=lt - 1.1)
        f = (ph + lt * 1.6) % 1
        rr = .285 * np.sin(th) + .25 * f * np.sin(th)
        D_.set(np.column_stack([rr * np.cos(a), -.21 - .28 * np.cos(th) - .35 * f, .64 + rr * np.sin(a) - .10 * f ** 2]), .0048 * r * np.sin(PI * f) + 1e-4)
        cam((lerp(-.7, .45, ease(u)), lerp(-2.0, -1.7, u), lerp(.75, .95, u)), (0, .0, lerp(.98, 1.04, u)), 25, roll=lerp(.06, -.06, u))
        return {}
    return anim


def s_lid(S, T):
    """This is the lid of a pot. And the pot is on your head. Ziad knocks with a knuckle on the pot: it rings, the handle turns to the front like a nose."""
    cave()
    z, b = Y.ziad((0, 0, 0), 0), Y.burghi()
    LI, SP = Y.lid(), Y.spoon()
    PT = bpy.data.objects["kpot"]
    A.key(1.4, (0, .1, 1.2))

    def anim(t, lt, u):
        k = ease(seg(u, .40, .52))
        kn = abs(math.sin(lt * 9)) * seg(u, .52, .55) * (1 - seg(u, .74, .78))
        z.location, z.rotation_euler = (-.55, .40, 0), (0, 0, .75)
        zi(T, t, z, (lerp(.24, .42, k), lerp(-.32, -.44, k), lerp(1.06, 1.36, k) + .05 * kn, -.3, .7), (-.24, -.30, 1.08, .3, .3), 1, yaw=.25, pitch=.12, brows=.7, blink=lt - 2.)
        sp = ease(seg(u, .60, .95))
        s = math.sin(lt * 30) * kn
        bu(T, t, lt, b, .32, .25, -.30, look=(-.5, .5 - .9 * sp), wide=.5, brow=lerp(-.4, .9, seg(u, .4, .6)), tilt=.02 * s, arms=(1.2, 1.0), blink=lt - .9)
        PT.rotation_euler = (-.08, .07 + .04 * s, 2.7 * sp)
        Y.arm(b, LI, SP, tip=.2)
        cam((lerp(-.6, .55, ease(u)), lerp(-1.8, -1.45, u), lerp(1.45, 1.35, u)), (.0, .25, lerp(1.10, 1.18, u)), 25, roll=lerp(.05, -.05, u))
        return {}
    return anim


def s_where(S, T):
    """Do not mock. Where is the dragon? In the gallery: Burghi fences left and right with his own shadow, which stands huge on the wall."""
    N = Y.mine(.5, sleeper=False)
    b = Y.burghi()
    LI, SP = Y.lid(), Y.spoon()
    K.light("SPOT", (.6, -2.2, .25), 900, (1, .74, .38), .03, (-.3, 2.6, 1.7)).data.spot_size = 1.3
    A.key(.7, (0, .4, 1.))

    def anim(t, lt, u):
        s = math.sin(lt * 4.2)
        bu(T, t, lt, b, .10 * s, .55, .7 * s, look=(.6 * s, .1), wide=.4, brow=-.8, tilt=-.10 * s, arms=(1.5, 1.7 + .6 * math.sin(lt * 8.4)), blink=lt - 1.5)
        Y.arm(b, LI, SP, tip=.7 + .5 * math.sin(lt * 8.4))
        cam((lerp(-1.4, -.6, ease(u)), lerp(-2.0, -2.2, u), lerp(1.7, 1.35, u)), (lerp(-.1, -.25, u), 1.2, lerp(1.25, 1.35, u)), 22, roll=lerp(-.08, .05, u))
        return {}
    return anim


def s_look(S, T):
    """In front of you. Look at the wall. Ziad turns him by the pot towards the wall and lifts the lantern; Burghi has been leaning on the sleeper's nose the whole time."""
    N = Y.mine(.85)
    z, b = Y.ziad((0, 0, 0), 0), Y.burghi()
    LI, SP = Y.lid(), Y.spoon()
    LA, L_ = Y.lamp(None, 1., 90)
    A.key(.9, (-1.4, 1., 1.1))

    def anim(t, lt, u):
        k = ease(seg(u, .25, .60))
        z.location, z.rotation_euler = (-2.55, .95, 0), (0, 0, PI - .9 - .2)
        g = math.sin(lt * 3)
        h = Vector((-.22, -.34, lerp(1.10, 1.62, k)))
        zi(T, t, z, (.36, -.34, 1.18, -.4, .3), (h.x, h.y, h.z, .1, .8), 1, yaw=-.55, pitch=.0, brows=.5, blink=lt - 1.9)
        LA.location = z.matrix_basis @ (h + Vector((0, -.03, -.03)))
        bu(T, t, lt, b, -1.62, 1.30, lerp(.25, PI - .5, ease(seg(u, .55, .85))), look=(lerp(-.5, 0, k), .2), wide=lerp(.1, 1.1, seg(u, .7, .8)), brow=lerp(-.5, 1, seg(u, .7, .8)), tilt=.05 * g, arms=(1.1, .8), blink=lt - .9)
        Y.arm(b, LI, SP, tip=-.3)
        cam((lerp(-1.1, -1.9, ease(u)), lerp(-1.5, -1.1, u), lerp(1.5, 1.3, u)), (lerp(-2.0, -1.75, u), 1.6, lerp(1.05, .92, u)), 24, roll=lerp(.06, -.05, u))
        return {}
    return anim


def s_rows(S, T):
    """A lamp turns; row after row of plates light up out of the black, as if someone lit street lamps on a hill."""
    N = Y.mine(.10)
    LS = [K.light("SPOT", (-1.45 + .55 * i, .9, 1.55), 0, (1, .72, .34), .06, (-1.45 + .55 * i, 2.45, .55)) for i in range(5)]
    for l in LS:
        l.data.spot_size, l.data.spot_blend = .75, .5

    def anim(t, lt, u):
        for i, l in enumerate(LS):
            k = seg(u, .06 + .17 * i, .10 + .17 * i)
            l.data.energy = 190 * k * (1 + .8 * math.exp(-6 * max(0, u - .10 - .17 * i)))
        cam((lerp(-2.3, 1.1, ease(u)), lerp(.30, -.30, u), lerp(.95, 1.15, u)), (lerp(-1.4, .15, ease(u)), 2.35, lerp(.55, .55, u)), 24, roll=lerp(-.08, .05, u))
        return {}
    return anim


def s_spikes(S, T):
    """Armour upon armour! And two spikes on the shoulders! Burghi climbs up a ladder beside the shoulder; measures the spike with the spoon: spoon too short."""
    N = Y.mine(1.15)
    b = Y.burghi()
    LI, SP = Y.lid(), Y.spoon()
    A.key(1.0, (-.6, 1.2, 1.0))

    def anim(t, lt, u):
        s = math.sin(lt * 5)
        k = ease(seg(u, .40, .60))
        bu(T, t, lt, b, lerp(.95, .42, ease(seg(u, .05, .45))), 1.05, lerp(-1.4, -PI / 2 - .35, k), z=.03 * abs(s) * (1 - k), look=(-.4, lerp(.2, -.3, k)), wide=1, brow=1, tilt=.06 * s, arms=(lerp(1.0, 1.5, k), 1.0), blink=lt - 1.9)
        Y.arm(b, LI, None)
        c = Vector((lerp(-1.2, -.42, k), lerp(1.0, 1.42, k), lerp(.9, .80 + .02 * s, k)))
        SP.location, SP.rotation_euler = c, (.2, lerp(.3, 1.45, k), 0)
        cam((lerp(-1.5, -.55, ease(u)), lerp(-1.2, -.95, u), lerp(1.75, 1.4, u)), (lerp(-.35, .0, u), 1.6, lerp(.88, .92, u)), 24, roll=lerp(.08, -.05, u))
        return {}
    return anim


def s_face(S, T):
    """And a face... and a closed eye. Ziad kneels with the lantern right at the head; the warm light slides over beak, cheek horn, eyelid."""
    N = Y.mine(.55)
    z = Y.ziad((0, 0, 0), 0)
    LA, L_ = Y.lamp(None, .9, 46)
    A.key(.45, (-2., 1.6, .8))

    def anim(t, lt, u):
        g = math.sin(lt * 1.8)
        k = ease(seg(u, .1, .8))
        z.location, z.rotation_euler = (-2.62, 1.32, -.42), (0, 0, PI - 1.9)
        h = Vector((-.10 - .08 * k, -.46, 1.10 + .015 * g))
        zi(T, t, z, (.26, -.30, 1.08, -.2, .5), (h.x, h.y, h.z, .1, .8), 1, yaw=.10, pitch=.26, brows=.8, blink=lt - 2.1)
        LA.location, LA.rotation_euler = z.matrix_basis @ (h + Vector((0, -.03, -.03))), (.05 * g, .05 * g, 0)
        cam((lerp(-1.0, -1.40, ease(u)), lerp(-.35, .35, u), lerp(1.05, .80, u)), (lerp(-2.15, -1.85, u), 1.8, lerp(.72, .52, u)), 25, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_fire(S, T):
    """Does it breathe fire? Burghi holds a corn cob on the spoon before the nostril and waits for popcorn."""
    N = Y.mine(1.0)
    b = Y.burghi()
    LI, SP = Y.lid(), Y.spoon()
    CB = K.empty("cb", (0, 0, 0))
    K.prim("uv_sphere", "cb", mat("cb_c", (.78, .46, .03), .5), CB, scale=(.034, .034, .11), segments=24, ring_count=16)
    for i in range(9):
        for j in range(10):
            a, h = j * PI / 5 + .3 * (i % 2), -.085 + .021 * i
            r = .034 * math.sqrt(max(0, 1 - (h / .11) ** 2))
            K.prim("uv_sphere", "cb", mat("cb_c", (.78, .46, .03), .5), CB, loc=(r * math.cos(a), r * math.sin(a), h), radius=.0125, segments=10, ring_count=8)
    for q in (-1, 1):
        K.tube("cb", [(0, 0, -.10), (q * .05, .01, -.05), (q * .085, 0, .02)], .018, mat("cb_l", (.10, .24, .04), .7), CB, [1, 1, .1])
    A.key(1.0, (-2.0, 1.2, .9))

    def anim(t, lt, u):
        s = math.sin(lt * 2.5)
        bu(T, t, lt, b, -2.55, 1.05, -1.95 - .6, look=(.3, lerp(-.2, -.5, u)), wide=.6, brow=.6, tilt=.08, nod=.10, arms=(.9, 1.35), blink=lt - 1.)
        c = Vector((-2.02, 1.62 + .01 * s, .30))
        SP.location, SP.rotation_euler = c + Vector((-.30, -.44, .10)), (1.42, 0, -.62)
        CB.location, CB.rotation_euler = c + Vector((.02, .0, .16)), (0, PI / 2 - .2, .5)
        Y.arm(b, LI, None)
        cam((lerp(-1.3, -1.8, ease(u)), lerp(-1.0, -.8, u), lerp(1.05, .95, u)), (lerp(-2.2, -2.15, u), 1.4, lerp(.90, .88, u)), 24, roll=lerp(.06, -.05, u))
        return {}
    return anim


def s_new(S, T):
    """No. This is a dinosaur. And nobody ever saw one like it before! Ziad opens a great book with the pictures of the armoured ones: one page is empty; the outline of the sleeper draws itself in gold."""
    Y.mine(.9)
    z = Y.ziad((0, 0, 0), 0)
    BK = K.empty("bo", (.42, .55, 1.12))
    BK.rotation_euler = (.12, 0, -.10)
    BK.scale = (1.15,) * 3
    for q in (-1, 1):
        v = [(q * .62 * i / 14, -.05 * math.sin(PI * (i / 14) ** .7), -.42 + .84 * j) for i in range(15) for j in range(2)]
        K.mesh("bo", v, [(2 * i, 2 * i + 2, 2 * i + 3, 2 * i + 1) for i in range(14)], Y.PAPER(), BK).modifiers.new("s", "SOLIDIFY").thickness = .03
        K.prim("cube", "bo", mat("bo_l", (.055, .10, .055), .7, bump=.5, bscale=40), BK, loc=(q * .33, .045, 0), rot=(0, 0, 0), scale=(.335, .012, .46), size=2, bevel=.01)

    def outline(cx, cz, s, kind):
        """A small side view of an armoured one."""
        P = [(-.9, .02), (-.75, .13), (-.5, .17), (-.2, .33), (.2, .36), (.5, .26), (.95, .06), (.5, .04), (.42, -.15), (.30, -.15), (.26, .0), (-.25, .0), (-.30, -.15), (-.42, -.15), (-.42, .02), (-.7, -.03), (-.9, .02)]
        if kind == 1:
            P[6] = (1.0, .16)
        return [(cx + s * x, -.085, cz + s * y) for x, y in P]
    for k, (cx, cz) in enumerate(((-.32, .22), (-.32, -.02), (-.32, -.26))):
        K.tube("bo", outline(cx, cz, .19, k % 2), .0055, Y.INK(), BK)
        for j in range(5):
            K.prim("cone", "bo", Y.INK(), BK, loc=(cx - .06 + .035 * j, -.085, cz + .072 - .003 * (j - 2) ** 2), radius1=.010, radius2=.001, depth=.030, vertices=8)
    G = K.tube("bo", outline(.32, -.02, .27, 0), .0085, K.pbr("bo_g", (1, .50, .08), .3, emit=(1, .42, .05), es=1.6), BK)
    SP = [K.prim("cone", "bo", K.pbr("bo_g", (1, .50, .08), .3, emit=(1, .42, .05), es=1.6), BK, loc=(.32 - .13 + .035 * j, -.085, .088 - .002 * (j - 3) ** 2), radius1=.013, radius2=.001, depth=.044, vertices=10) for j in range(8)]
    A.key(1.2, (0, .3, 1.2))

    def anim(t, lt, u):
        g = math.sin(lt * 2.4)
        z.location, z.rotation_euler = (-.55, .55, 0), (0, 0, .35)
        k = ease(seg(u, .35, .45))
        zi(T, t, z, (lerp(.30, .52, k), -.42, lerp(1.10, 1.22 + .04 * g, k), -.7, .1), (-.26, -.30, 1.06 + .02 * g, .3, .3), 1, yaw=lerp(.3, .1, k), pitch=.05, brows=.8, blink=lt - 2.4)
        G.data.bevel_factor_end = max(.001, ease(seg(u, .40, .80)))
        for j, o in enumerate(SP):
            o.scale = (1, 1, seg(u, .66 + .025 * j, .72 + .025 * j) + 1e-3)
        cam((lerp(-.9, .55, ease(u)), lerp(-1.75, -1.25, u), lerp(1.35, 1.25, u)), (lerp(.0, .38, u), .5, lerp(1.18, 1.13, u)), 25, roll=lerp(-.06, .05, u))
        return {}
    return anim


def s_hush(S, T):
    """Then... do not wake it! Burghi rolls away backwards on tiptoe; every pan rings; he holds one after the other fast; the last one slowly tips over."""
    N = Y.mine(1.05)
    b = Y.burghi()
    LI, SP = Y.lid(), Y.spoon()
    A.key(1.0, (-.6, .7, 1.))

    def anim(t, lt, u):
        s = math.sin(lt * 26) * .012
        x = lerp(-1.15, .30, ease(u))
        bu(T, t, lt, b, x, .62, .55, z=.035 + s * .3, look=(-.5, lerp(-.2, .3, seg(u, .6, .7))), wide=1, brow=1, tilt=.07 + s * 3, arms=(lerp(1.2, 2.1, seg(u, .15, .3)), 1.3), shake=.6, blink=9)
        bpy.data.objects["kpot"].rotation_euler = (-.08, .07 + 4 * s + .35 * seg(u, .7, 1.), 0)
        Y.arm(b, None, SP, tip=-.4)
        LI.location, LI.rotation_euler = (x - .05, .38, .70 + s), (.1, 4 * s, .55)
        cam((lerp(-1.9, .1, ease(u)), lerp(-1.6, -1.35, u), lerp(1.0, 1.35, u)), (lerp(-1.1, .05, ease(u)), 1.0, lerp(.90, 1.02, u)), 24, roll=lerp(-.07, .06, u))
        return {}
    return anim
