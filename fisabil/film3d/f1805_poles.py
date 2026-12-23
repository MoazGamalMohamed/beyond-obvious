"""FILM 18, scene 5: the ones standing in the middle.

Lines: 0 Z then he climbed a hill, and looked... | (the camera goes over the hill; silence) | 1 B all the trees are asleep! and all of them point outwards! | 2 Z yes; as if they ran away from one point | 3 B then we walk against them, and reach the culprit! I am a brilliant investigator! | 4 Z and that is what Kulik did; and he reached the middle |
5 B and there he found the hole! | 6 Z no; he found trees... standing! | 7 B standing?! in the middle of the blast? | 8 Z yes; without branches, without leaves, like telephone poles | 9 B Ziad... why does the far one fall, and the near one stand? | 10 Z do not forget this question; in it is the solution of the case
"""
import math
import random

try:
    import bpy
    import cast as C
    import clinic as M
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
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
from f1804_years import kulik

SOURCES = [(2, 2, "APS News 2018"), (6, 6, "APS News 2018"), (8, 8, "Scientific American")]


def shots(T):
    w, e = T.w, T.we
    return [dict(t0=0, f=live(s_climb)), dict(t0=e(0) + .1, f=live(s_view)), dict(t0=w(1) - .2, f=live(s_comb)), dict(t0=w(2) - .3, f=live(s_star)), dict(t0=w(3) - .3, f=live(s_against)), dict(t0=w(4) - .3, f=live(s_walk)),
            dict(t0=w(5) - .3, f=live(s_dive)), dict(t0=w(6) - .3, f=live(s_poles)), dict(t0=w(7) - .3, f=live(s_knock)), dict(t0=w(8) - .3, f=live(s_phone)), dict(t0=w(9) - .3, f=live(s_why)), dict(t0=w(10) - .3, f=live(s_knot))]


def s_climb(S, T):
    """He climbed a hill. Boots, hands, breath: Kulik pulls himself up the last rock, straightens his glasses; behind his back only sky; his mouth opens."""
    A.air("dawn")
    A.ground((90, 90), 34, .4, 3)
    q = random.Random(4)
    for i in range(26):
        M.chunk(None, q.uniform(.25, .6), i, A.STONE() if i % 3 else A.MOSS(), .7, 4).location = (q.uniform(-2.6, 2.6), q.uniform(1.0, 2.4), .15 + .55 * q.random())
    M.chunk(None, 1.1, 40, A.STONE(), .55, 5).location = (0, 2.0, .45)
    P = kulik((0, 0, 0), 0)
    K.prim("cube", "rk", R.mat("ruk", (.18, .15, .05), .9, bump=.6, bscale=30), P.E, loc=(0, .26, 1.02), scale=(.20, .12, .25), size=2, bevel=.06)
    A.key(1.2, (0, 1.6, 1.7))

    def anim(t, lt, u):
        k = ease(seg(u, .02, .55))
        s = math.sin(lt * 7) * (1 - k)
        P.E.location = (.04 * s, 2.35 - .15 * k, lerp(-.55, .62, k))
        P.walk(lt * 6, 1 - k)
        P.E.location.z += lerp(-.55, .62, k)
        P.arm(-1, (-.30, -.34, lerp(1.35, .95, k)))
        a = ease(seg(u, .60, .72)) * (1 - ease(seg(u, .82, .92)))
        P.arm(1, (lerp(.32, .12, a), lerp(-.34, -.24, a), lerp(lerp(1.30, .92, k), 1.52, a)))
        P.look(.0, -.1, .3 if u < .3 else 1.25, seg(u, .72, .9))
        P.H.rotation_euler = (-.12 * (1 - k), .10 * s, 0)
        cam((lerp(-1.3, .15, ease(u)), lerp(-1.2, -.35, u), lerp(1.0, 1.75, ease(u))), (.02, 2.2, lerp(1.35, 1.98, ease(u))), 24, roll=lerp(.10, -.04, u))
        return {}
    return anim


def s_view(S, T):
    """Only the wind. The camera goes over the edge past the two small figures: down there lies the wood, combed to the horizon."""
    A.fallen(21, 900, "dawn", -4, 90, 1., (0, -26), .6, .5)
    A.Wood(520, 9, (-60, 60, 60, 110), "bare", (3.4, 5.4), slim=1.5).fall(A.ring((0, -26), 900), 0)
    HL = K.prim("uv_sphere", "hl", A.MOSS(), None, loc=(0, -13, -3.0), scale=(16, 8, 10.4), segments=160, ring_count=80)
    P = kulik((-1.25, -10.6, 7.25), PI)
    b = A.burghi()
    K.light("AREA", (-3, -16, 11), 500, (1, .76, .42), 2, (0, -11, 8.4)).visible_glossy = False

    def anim(t, lt, u):
        bu(T, t, lt, b, 1.15, -10.6, PI - .1, z=7.27, look=(0, 0), wide=1., brow=-.6, tilt=.04 * math.sin(lt * 2), arms=(.5, .5), blink=9)
        P.H.rotation_euler.x = .10
        P.E.location.z = 7.25
        k = ease(seg(u, .10, 1))
        cam((lerp(.2, 0, k), lerp(-15.2, -9.6, k), lerp(9.0, 10.3, k)), (0, lerp(-6, 12, k), lerp(8.0, 2.0, k)), lerp(26, 20, k), roll=lerp(-.04, .05, u))
        return {}
    return anim


def s_comb(S, T):
    """All the trees are asleep! And all of them point outwards! Burghi runs along a trunk as on a railway, arrives at the crown, the next trunk, the next: all the same way; he falls off the last."""
    h = A.fallen(23, 330, "dawn", 3.4, 44, 1., (0, 90))
    TR = [K.tube("bt", [(-2.6 + 2.3 * i, 1.55 + .25 * (i % 2), .32), (-1.6 + 2.3 * i, 1.55 + .25 * (i % 2), .36), (-.55 + 2.3 * i, 1.55 + .25 * (i % 2), .30)], .17, A.BARE(), None, [1.25, 1, .55]) for i in range(3)]
    for i in range(3):
        for j in range(9):
            a = j * 2.4
            x = -1.9 + 2.3 * i + .14 * j
            y = 1.55 + .25 * (i % 2)
            K.tube("bb", [(x, y, .34), (x + .14, y + .30 * math.cos(a), .34 + .30 * abs(math.sin(a)) + .02)], .018, A.BARE(), None, [1.2, .4])
    b = A.burghi()
    A.key(1.2, (0, 1.5, 1.2))

    def anim(t, lt, u):
        k = seg(u, 0, .84)
        x = lerp(-2.3, 1.95, k)
        s = math.sin(lt * 12)
        f = seg(u, .84, .97)
        hop = sum(math.sin(PI * seg(x, a, a + .55)) for a in (-.70, 1.60)) * .32
        bu(T, t, lt, b, x + .35 * f, lerp(1.62, 1.35, f), 1.05 - .8 * seg(u, .7, .84), z=.50 + .03 * abs(s) + hop - .42 * f * f, look=(.4 * s, -.3), wide=.9, brow=.4 - 1.2 * f, tilt=.10 * s + 1.1 * f, arms=(2.0 + .3 * s, 2.0 - .3 * s), blink=lt - 1.6)
        cam((x * .72 + lerp(1.0, -.5, u), lerp(-1.5, -1.8, u), lerp(1.25, 1.55, u)), (x * .82, 1.7, 1.02), 22, roll=lerp(-.09, .07, u))
        return {}
    return anim


def s_star(S, T):
    """As if they ran away from one point. High above: the fallen trees form a huge star with rays; small feet grow under the trunks and they run outwards for a moment."""
    A.air("dawn", .95)
    A.ground((170, 170), 0, .12, 6)
    q = random.Random(3)
    P = []
    while len(P) < 800:
        r, a = 3 + 27 * math.sqrt(q.random()), q.uniform(0, 6.3)
        P.append((r * math.cos(a), r * math.sin(a)))
    WD = A.Wood(P, 4, kind="bare", h=(2.6, 4.0), slim=1.9)
    WD.fall(A.ring((0, 0), 900), 0)
    B0 = [o.location.copy() for o in WD.T]
    DU = W.Dots(700, (.60, .40, .16), .15, "du")
    d = np.random.default_rng(3).random((700, 4))
    K.light("POINT", (0, 0, 4), 900, (1, .70, .28), .5)

    def anim(t, lt, u):
        k = ease(seg(u, .30, .80))
        for i, (o, p) in enumerate(zip(WD.T, P)):
            r = math.hypot(*p)
            f = k * (2.4 + .5 * math.sin(i * 7.))
            o.location = (B0[i].x + p[0] / r * f, B0[i].y + p[1] / r * f, B0[i].z + .22 * abs(math.sin(lt * 16 + i)) * (0 < k < 1))
        g = np.clip((u - .30) * 2 * (.6 + .5 * d[:, 0]), 0, 1)
        r, a = 3 + 27 * np.sqrt(d[:, 1]), 6.283 * d[:, 2]
        DU.set(np.column_stack([r * np.cos(a), r * np.sin(a), .1 + .8 * g]), .15 * d[:, 3] * (g > 0) * (1 - g) + 1e-5)
        a = lerp(-1.9, -1.2, u)
        cam((lerp(15, 5, ease(u)) * math.cos(a), lerp(17, 9, ease(u)) * math.sin(a), lerp(13, 25, ease(u))), (0, lerp(1, 0, u), 0), 24, roll=lerp(.15, -.12, u))
        return {}
    return anim


def s_against(S, T):
    """Then we walk against them and reach the culprit! I am a brilliant investigator! He turns a lying trunk with its roots into a compass needle, polishes his badge, marches off the wrong way, comes back into the picture and marches the right way."""
    A.fallen(25, 300, "dawn", 3.2, 44, 1., (0, 90))
    b = A.burghi()
    LN = K.empty("ln", (0, 0, 0))
    K.prim("torus", "ln", A.BRASS(), LN, rot=(PI / 2, 0, 0), major_radius=.17, minor_radius=.018, major_segments=70)
    K.prim("uv_sphere", "ln", K.pbr("lng", (.9, 1, .8), .02, coat=1., alpha=.12), LN, scale=(.165, .02, .165), segments=50, ring_count=24)
    K.tube("ln", [(0, 0, -.18), (0, 0, -.42)], .022, A.WOOD(), LN)
    BE = K.empty("bge", (0, 0, 0))
    K.prim("uv_sphere", "bge", K.pbr("bgw", (.80, .78, .60), .05, coat=1.), BE, scale=(.150, .05, .165), segments=40, ring_count=24)
    PU = K.prim("uv_sphere", "bge", A.BLACK(), BE, loc=(0, -.045, 0), scale=(.070, .012, .078), segments=30, ring_count=18)
    A.key(1.2, (0, 1.2, 1.2))

    def anim(t, lt, u):
        s = math.sin(lt * 8)
        a, b_ = ease(seg(u, .46, .60)), ease(seg(u, .68, .97))
        x = lerp(lerp(0, 1.9, a), -.35, b_)
        y = lerp(1.25, 2.2, b_)
        rz = .1 + 1.25 * seg(u, .44, .50) - 2.9 * seg(u, .64, .74) - .6 * seg(u, .80, .9)
        bu(T, t, lt, b, x, y, rz, z=.03 * abs(s) * (u > .46), look=(.3 * math.sin(lt * 3), 0), wide=.7, brow=.7, tilt=.07 * s, arms=(lerp(2.1, 1.4, a), 1.5 + .3 * s), blink=9)
        bpy.context.view_layer.update()
        H = bpy.data.objects["b_head"].matrix_world
        f = 1 - a
        LN.location = H @ Vector((-.115, -.50, .27)) if f > .01 else (0, -50, 0)
        LN.rotation_euler = (0, .10, rz)
        BE.location = H @ Vector((-.115, -.45, .27)) if f > .01 else (0, -50, 0)
        PU.location.x = .05 * math.sin(lt * 3)
        cam((lerp(-1.0, .6, ease(u)), lerp(-1.3, -1.9, u), lerp(1.45, 1.35, u)), (.05, 1.4, 1.18), 23, roll=lerp(.08, -.06, u))
        return {}
    return anim


def s_walk(S, T):
    """And that is what Kulik did. In time lapse they walk over a sea of trunks against the arrows: day, night, day; the shadows swing; far ahead thin lines stand up out of the haze."""
    h = A.fallen(27, 520, "dawn", -1, 40, .6, (0, 66), .7)
    A.Wood(230, 4, (-34, 34, 46, 72), "bare", (4.5, 8.), slim=1.1)
    P = kulik((0, 0, 0), PI, "cap")
    K.prim("cube", "rk", R.mat("ruk", (.18, .15, .05), .9, bump=.6, bscale=30), P.E, loc=(0, .26, 1.02), scale=(.20, .12, .25), size=2, bevel=.06)
    HU = A.Man((0, 0, 0), PI, coat=(.28, .15, .045), hat="ear", beard=None, skin=(.50, .27, .12))
    b = A.burghi()
    sn = K.light("SUN", (0, 0, 9), 3, (1, .74, .36), .03, (0, 8, 0))
    A.key(.6, (0, 4, 1.4))

    def anim(t, lt, u):
        y = lerp(2.2, 7.5, u)
        st = lt * 7
        for i, (Q, x, o) in enumerate(((HU, -.9, 1.3), (P, .05, .6))):
            Q.E.location = (x + .15 * math.sin(lt * 1.3 + i), y + o, .10)
            Q.walk(st + i, 1.1)
            Q.E.location.z += .12 * abs(math.sin(st * .5 + i))
            Q.E.rotation_euler = (0, .08 * math.sin(st + i), PI)
            for s in (-1, 1):
                Q.arm(s, (s * .32, -.16 * s * math.sin(st + i), .85))
        bu(T, t, lt, b, .95, y + .1, PI, z=.10 + .10 * abs(math.sin(st * .7)), look=(0, 0), wide=.5, tilt=.12 * math.sin(st * .7), arms=(1.8, 1.8), blink=9)
        a = u * 4 * PI + .7
        sn.location = (12 * math.cos(a), 8, 9 * max(.05, abs(math.sin(a))))
        sn.rotation_euler = (Vector((0, 8, 0)) - sn.location).to_track_quat("-Z", "Y").to_euler()
        sn.data.energy = 4.2 * max(0, math.sin(a)) + .25
        cam((lerp(-1.6, 1.3, ease(u)), y - lerp(3.6, 4.4, u), lerp(1.7, 2.4, u)), (0, y + 6, lerp(1.35, 1.75, u)), 22, roll=lerp(-.07, .06, u))
        return {}
    return anim


def middle(seed=31, n=130, look="dawn", k=1., clear=2.6, far=34):
    """The middle: bare poles, upright, on wet moss; far behind the first fallen ones."""
    A.air(look, k)
    h = A.ground((160, 160), 45, .10, seed)
    A.Wood(n, seed, (-15, 15, clear, far), "bare", (4.6, 7.2), slim=1.1)
    return h


def s_dive(S, T):
    """And there he found the hole! Burghi in swimming goggles jumps from a trunk head first into the hole he expects; flat moss: he sticks with his head in it, the wheel turns in the air."""
    middle(33, 120)
    K.tube("bt", [(-2.4, 1.6, .55), (-1.2, 1.5, .62), (-.35, 1.45, .66)], .17, A.BARE(), None, [1.2, 1, .7])
    b = A.burghi()
    MS = W.Dots(200, (.12, .20, .03), .05, "ms")
    q = np.random.default_rng(3).random((200, 4))
    A.key(1.2, (0, 1.4, 1.1))

    def anim(t, lt, u):
        f = seg(u, .34, .58)
        s = math.sin(lt * 6)
        crouch = math.sin(PI * seg(u, .18, .34))
        x = lerp(-.62, .42, f)
        z_ = .84 - .10 * crouch + 1.0 * math.sin(PI * f) * (1 - f) - .12 * f
        bu(T, t, lt, b, x, 1.40, .45, z=z_, look=(.5, -.2), wide=.8, brow=.2, tilt=0, arms=(1.5 + 1.6 * f + .3 * s * (f >= 1), 1.5 + 1.6 * f - .3 * s * (f >= 1)), blink=9)
        # head first: turn round the middle of the body
        g = ease(f)
        c = Vector((0, 0, .70))
        Q = Matrix.Rotation(PI * .97 * g, 4, "Y")
        b.rotation_mode = "XYZ"
        b.location = Vector((x, 1.40, z_ + (.28 if f >= 1 else .28 * g))) + c - (Q.to_3x3() @ c)
        b.rotation_euler = (Q @ Matrix.Rotation(.45, 4, "Z")).to_euler()
        k = np.clip((u - .57) * 3.4 * (.5 + q[:, 0]), 0, 1)
        an = 2 * PI * q[:, 1]
        MS.set(np.column_stack([.42 + (.15 + .9 * k) * np.cos(an), 1.4 + (.15 + .6 * k) * np.sin(an), .05 + 1.6 * k * (1 - k) * q[:, 2]]), (.010 + .022 * q[:, 3]) * (k > 0) * (k < 1) + 1e-5)
        cam((lerp(-1.0, .85, ease(u)), lerp(-1.55, -1.8, u), lerp(1.5, .85, u)), (lerp(-.25, .22, u), 1.5, lerp(1.35, .85, u)), 23, roll=lerp(-.08, .07, u))
        return {}
    return anim


def s_poles(S, T):
    """No. He found trees... standing! The camera lies on the moss, rises along a bare black silver trunk without end; more trunks, a cathedral of poles; Kulik very small with the hat in his hand."""
    A.air("dawn", .9)
    A.ground((160, 160), 45, .08, 35)
    A.Wood(150, 35, (-13, 13, 4.4, 34), "bare", (7.0, 10.5), slim=.95)
    for i, (x, y) in enumerate(((-1.45, 2.1), (1.35, 2.7), (-.55, 4.0))):
        K.tube("bg", [(x, y, -.1), (x + .02, y, 3), (x - .03, y + .03, 6.5), (x, y, 10)], .20, A.BARE(), None, [1.35, 1, .8, .45])
        for j in range(16):
            a = j * 2.4 + i
            z_ = .9 + .5 * j
            K.tube("bb", [(x, y, z_), (x + .32 * math.cos(a), y + .32 * math.sin(a), z_ + .05)], .032, A.BARE(), None, [1.3, .6])
    P = kulik((.25, 3.3, 0), .2)
    HT = V.lathe("ht", [(.19, .0), (.19, .02), (.12, .03), (.10, .12), (0, .13)], A.LEATH(), None, n=40)
    A.key(1.1, (0, 3, 1.2))

    def anim(t, lt, u):
        P.look(0, 1.2, 1.3, .8)
        P.H.rotation_euler = (-.22, 0, .15 * math.sin(lt * 1.2))
        P.arm(1, (.20, -.30, 1.0))
        P.arm(-1, (-.34, -.14, .82))
        HT.location = P.E.matrix_basis @ Vector((.18, -.36, 1.0))
        HT.rotation_euler = (1.2, 0, .3)
        k = ease(u)
        cam((lerp(-.5, .55, k), lerp(-.7, -.9, u), lerp(.35, 1.2, k)), (lerp(-.1, 0, u), 3.4, lerp(.9, 3.3, k)), 19, roll=lerp(-.10, .06, u))
        return {}
    return anim


def s_knock(S, T):
    """Standing?! In the middle of the blast? Burghi knocks on a pole like on a door; listens; a wood pecker looks out of a hole above him and knocks back on his bowler."""
    middle(37, 110)
    K.tube("bg", [(.55, 1.35, -.1), (.56, 1.35, 1.2), (.54, 1.36, 2.6), (.55, 1.35, 5)], .19, A.BARE(), None, [1.3, 1.05, 1, .8])
    K.prim("uv_sphere", "ho", A.BLACK(), None, loc=(.45, 1.19, 1.98), scale=(.085, .05, .10), segments=30, ring_count=18)
    b = A.burghi()
    E = K.empty("wp", (.45, 1.17, 1.97))
    g = R.mat("wpg", (.10, .22, .05), .9, bump=.6, bscale=30)
    K.prim("uv_sphere", "wp", g, E, scale=(.060, .075, .060), segments=34, ring_count=20)
    K.prim("uv_sphere", "wp", A.REDB(), E, loc=(0, .015, .040), scale=(.045, .060, .034), segments=30, ring_count=16)
    K.prim("cone", "wp", A.BRASS(), E, loc=(0, -.115, -.005), rot=(PI / 2, 0, 0), radius1=.018, radius2=.002, depth=.12, vertices=16)
    for s in (-1, 1):
        K.prim("uv_sphere", "wp", A.CREAM(), E, loc=(s * .040, -.045, .015), radius=.018, segments=18, ring_count=12)
        K.prim("uv_sphere", "wp", A.BLACK(), E, loc=(s * .046, -.058, .015), radius=.009, segments=14, ring_count=10)
    A.key(1.2, (.1, 1.2, 1.3))

    def anim(t, lt, u):
        kn = max(0, math.sin(lt * 17)) * (.08 < u < .36)
        pk = max(0, math.sin(lt * 24)) * (u > .70)
        o = ease(seg(u, .52, .62))
        E.location = (.45 - .16 * o - .03 * pk, 1.17 - .16 * o, 1.97 - .05 * pk)
        E.rotation_euler = (.55 * o + .5 * pk, 0, -.9 * o)
        li = ease(seg(u, .36, .46)) * (1 - ease(seg(u, .66, .72)))
        bu(T, t, lt, b, lerp(-.02, .10, li), 1.18, .55 * li + .35, z=.0 - .04 * pk, look=(.6, .2 + .8 * (u > .7)), wide=.7 + .4 * (u > .68), brow=.1 - .6 * (u > .68), tilt=.20 * li, arms=(1.2, 1.9 + .30 * kn), blink=lt - 2.0)
        cam((lerp(.95, -.65, ease(u)), lerp(-1.25, -1.05, u), lerp(1.05, 1.55, u)), (.20, 1.2, lerp(1.18, 1.45, u)), 25, roll=lerp(.08, -.06, u))
        return {}
    return anim


def s_phone(S, T):
    """Without branches, without leaves, like telephone poles. Ziad hangs a wire from trunk to trunk; it hums; on it sits the small amber bird from the first morning; Burghi holds a receiver to a trunk: nobody answers."""
    middle(39, 90, "dawn", 1., 5)
    XS = [(-2.3, 2.0), (-.75, 2.35), (.95, 2.1), (2.7, 2.5)]
    for x, y in XS:
        K.tube("bg", [(x, y, -.1), (x, y, 1.5), (x, y, 3.6)], .10, A.BARE(), None, [1.3, 1, .7])
        K.prim("cube", "ca", A.WOOD(), None, loc=(x, y - .08, 2.62), scale=(.30, .035, .035), size=2, bevel=.008)
        for s in (-.24, .24):
            V.lathe("in", [(.03, 0), (.045, .03), (.03, .06), (.04, .09), (0, .11)], R.mat("ins", (.10, .30, .12), .1, coat=1.), None, n=24).location = (x + s, y - .08, 2.65)
    WR = [(K.tube("wr", [(0, 0, 0)] * 7, .010, A.BLACK(), None), i, s) for i in range(3) for s in (-.24, .24)]
    from f1801_claim import bird
    BE, bact = bird((0, 0, 0), .95, .3)
    b = A.burghi()
    z = A.ziad((.62, 1.45, 0), .15)
    HS = K.empty("hs", (0, 0, 0))
    K.tube("hs", [(0, 0, -.10), (.02, .03, 0), (0, 0, .10)], .022, A.BLACK(), HS)
    for s in (-1, 1):
        V.lathe("hs", [(.030, 0), (.052, .03), (.052, .04), (0, .04)], A.BLACK(), HS, n=30).location = (0, -.02, s * .10 - .02 * (s > 0))
    A.key(1.2, (0, 1.6, 1.4))

    def anim(t, lt, u):
        for c, i, s in WR:
            a, b_ = Vector((XS[i][0] + s, XS[i][1] - .08, 2.75)), Vector((XS[i + 1][0] + s, XS[i + 1][1] - .08, 2.75))
            k = ease(seg(u, .02 + .10 * i, .16 + .10 * i))
            A.pts(c, [a.lerp(b_, k * j / 6) - Vector((0, 0, (.22 + .02 * math.sin(lt * 9 + i)) * math.sin(PI * j / 6) * k)) for j in range(7)])
        BE.location = (.10, 2.13, 2.555 + .02 * math.sin(lt * 9 + 1) + 1.4 * (1 - ease(seg(u, .36, .50))))
        bact(lt, abs(math.sin(lt * 15)) * (u > .55), .5 * math.sin(lt * 2), 1. * (u < .5))
        s = math.sin(lt * 3)
        bu(T, t, lt, b, -.80, 1.62, -.12, z=.0, look=(.4 * s, .5), wide=.6, brow=-.4, tilt=.10 * s, arms=(2.15, 1.2), blink=lt - 1.4)
        bpy.context.view_layer.update()
        H = bpy.data.objects["b_head"].matrix_world
        HS.location = H @ Vector((-.40, -.06, .20))
        HS.rotation_euler = (.2, .15, 0)
        zi(T, t, z, (.42, -.30, 1.62 + .03 * s, -2.2, .3), (-.30, -.24, .98, -.8, .4), 1., brows=.4, yaw=-.25 + .1 * s, pitch=-.20, blink=lt - 2.4)
        cam((lerp(1.5, -.75, ease(u)), lerp(-1.9, -1.7, u), lerp(1.1, 1.6, u)), (.02, 1.8, lerp(1.55, 1.75, u)), 21, roll=lerp(-.07, .06, u))
        return {}
    return anim


def s_why(S, T):
    """Why does the far one fall, and the near one stand? For once quite quiet: Burghi builds it with matches on a trunk: three stand in the middle, all round them lie; he looks at us, one pupil large, one small."""
    middle(41, 90)
    K.prim("cylinder", "st", A.BARK(), None, loc=(0, .95, .32), radius=.62, depth=.64, vertices=70, bevel=.03)
    K.prim("cylinder", "st", R.mat("spl", (.62, .36, .12), .8, bump=.6, bscale=30), None, loc=(0, .95, .645), radius=.58, depth=.02, vertices=70)
    for r in (.14, .25, .36, .47):
        K.prim("torus", "st", R.mat("spd", (.36, .18, .05), .8), None, loc=(0, .95, .655), major_radius=r, minor_radius=.004, major_segments=70)
    LM = []
    for i in range(16):
        a = i * 2 * PI / 16
        LM.append((A.match(None, (0, 0, 0), .20, i % 3 == 0), a, .25 + .09 * (i % 2)))
    SM = [A.match(None, (.055 * math.cos(a), .95 + .055 * math.sin(a), .655), .20, True) for a in (0, 2.1, 4.2)]
    b = A.burghi()
    A.key(1.2, (0, 1.1, 1.1))

    def anim(t, lt, u):
        for i, (o, a, r) in enumerate(LM):
            f = ease(seg(u, .06 + .024 * i, .16 + .024 * i))
            o.location = (r * math.cos(a), .95 + r * math.sin(a), .672 + .35 * (1 - f))
            o.rotation_euler = (0, PI / 2 * f, a) if f > 0 else (0, 0, 0)
            o.scale = (max(1e-3, min(1, f * 4)),) * 3
        s = math.sin(lt * 2)
        up = ease(seg(u, .55, .68))
        bu(T, t, lt, b, .02, 1.75, .04 * s, z=.05, look=(.2 * s * (1 - up), -.9 * (1 - up)), wide=.4 + .4 * up, brow=-.4, nod=.16 * (1 - up), tilt=.12 * up + .04 * s, arms=(1.5, 1.5 + .15 * math.sin(lt * 7) * (1 - up)), blink=lt - 1.9)
        cam((lerp(-.75, .30, ease(u)), lerp(-.75, -.45, u), lerp(1.75, 1.25, u)), (0, 1.25, lerp(.82, 1.05, u)), 25, roll=lerp(.09, -.05, u))
        return {}
    return anim


def s_knot(S, T):
    """Do not forget this question. In it is the solution of the case. Ziad ties a red thread as a knot round Burghi's finger; the thread runs up between the bare trunks into the sky, to a point where nothing is."""
    middle(43, 120, "dusk", 1.3)
    b = A.burghi()
    z = A.ziad((.62, 1.35, 0), -.75)
    TH = K.tube("th", [(0, 0, 0)] * 9, .008, K.pbr("thr", (.80, .06, .015), .5, emit=(1, .10, .02), es=.8), None)
    KN = K.prim("torus", "kn", A.REDB(), None, major_radius=.045, minor_radius=.012, major_segments=30)
    top = Vector((-.2, 9, 15))
    A.key(1.1, (.1, 1.3, 1.3))

    def anim(t, lt, u):
        s = math.sin(lt * 2.5)
        up = ease(seg(u, .45, .75))
        bu(T, t, lt, b, -.42, 1.35, .55 - .3 * up, z=.12, look=(.4 - .3 * up, -.4 + 1.3 * up), wide=.7 + .3 * up, brow=-.3, tilt=.05 * s, nod=-.18 * up, arms=(1.2, 2.0), blink=lt - 1.7)
        bpy.context.view_layer.update()
        h = bpy.data.objects["b_hand.1"].matrix_world.translation.copy()
        KN.location, KN.rotation_euler = h, (.5, .4, 0)
        p = ease(seg(u, .30, .85))
        A.pts(TH, [h.lerp(top, p * i / 8) + Vector((.10 * math.sin(i * .9 + lt) * (i / 8), 0, -.5 * math.sin(PI * i / 8) * (1 - .6 * p) * p)) for i in range(9)])
        zi(T, t, z, None, A.grip(z, h + Vector((.10, -.04, .03 + .02 * s)), -1.5, .8), 1., brows=.25, yaw=-.15 * (1 - up), pitch=.16 - .40 * up, lean=.05, blink=lt - 2.0)
        k = ease(seg(u, .40, 1))
        cam((lerp(.35, -.55, ease(u)), lerp(-1.05, -1.55, k), lerp(1.45, .55, k)), (lerp(-.05, -.02, u), 1.6, lerp(1.28, 1.95, k)), lerp(26, 20, k), roll=lerp(-.08, .07, u))
        return {}
    return anim
