"""FILM 21, scene 7: signs of slime.

Lines: 0 B and this is the second exam: memory! And here he will fail! | 1 Z they put a trap in front of him, with the food behind the wall | 2 B he will go round in his place for ever. Like me in the market! | 3 Z look behind him. What does he leave? | 4 B drool! On my carpet! |
5 Z these are his signs. They mean: I passed here, so do not come back! | 6 B a memory written on the ground! | 7 Z they tried twenty four. Twenty three got out! | 8 B and if we fill the whole ground with drool? | 9 Z the signs are lost, so only eight got out | 10 B I shall try it with my keys!
"""
import math
import random

try:
    import bpy
    import cast as C
    import clinic as M
    import slime as Y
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
SOURCES = [(1, 1, "PNAS 2012"), (5, 5, "PNAS 2012"), (7, 7, "PNAS 2012"), (9, 9, "PNAS 2012")]


def shots(T):
    w, e = T.w, T.we
    return [dict(t0=0, f=live(s_hall)), dict(t0=w(1) - .3, f=live(s_trap)), dict(t0=w(2) - .3, f=live(s_market)), dict(t0=w(3) - .3, f=live(s_behind)), dict(t0=w(4) - .3, f=live(s_drool)), dict(t0=w(5) - .3, f=live(s_signs)),
            dict(t0=w(6) - .3, f=live(s_written)), dict(t0=w(7) - .3, f=live(s_many)), dict(t0=w(8) - .3, f=live(s_fill)), dict(t0=w(9) - .3, f=live(s_lost)), dict(t0=w(10) - .3, f=live(s_keys))]


def GLOW():
    return K.pbr("y_glo", (.62, .36, .03), .12, coat=1., emit=(1, .52, .05), es=.55)


class Trail:
    """The slime trail: a flat shining ribbon along points; set(a, b) = the part that is there (0..1)."""

    def __init__(self, P, w=.12, par=None, n=160, m=None, z=.006):
        S_ = Y.Path([(p[0], p[1], 0) for p in P])
        u = np.linspace(0, 1, n)
        self.Q, D_ = S_(u), S_(u, 1)
        D_ /= np.linalg.norm(D_, axis=1)[:, None] + 1e-9
        self.N, self.u, self.w, self.S, self.z = np.column_stack([-D_[:, 1], D_[:, 0], 0 * u]), u, w, S_, z
        self.j = 5
        self.o = K.mesh("trl", np.zeros((n * 5, 3)), [(i * 5 + k, (i + 1) * 5 + k, (i + 1) * 5 + k + 1, i * 5 + k + 1) for i in range(n - 1) for k in range(4)], m or GLOW(), par)

    def set(self, a=0., b=1.):
        u = np.clip(self.u, a, max(a, b))
        q = self.S(u)
        w_ = self.w * (1 + .22 * np.sin(u * 60) + .12 * np.sin(u * 143)) * np.clip((b - a) * 30, 0, 1)
        k = np.linspace(-1, 1, 5)
        p = q[:, None] + self.N[:, None] * (k[None] * w_[:, None])[..., None]
        p[..., 2] = self.z + .020 * (1 - k[None] ** 2)
        A.put(self.o, p.reshape(-1, 3))


def trap(par=None, s=1., c=(0, 0), food=True, m=None):
    """The U of brass with its mouth to −y; the lamp of food behind it."""
    x, y = c
    B = [(x, y + 1.6 * s, .30 * s, 1.35 * s, .05 * s, .30 * s), (x - 1.35 * s, y + .75 * s, .30 * s, .05 * s, .9 * s, .30 * s), (x + 1.35 * s, y + .75 * s, .30 * s, .05 * s, .9 * s, .30 * s)]
    Y.boxes("tp", B, m or Y.GOLD(), par, 0, 1, .012 * s)
    if food:
        Y.oat(par, (x, y + 2.45 * s, .10 * s), .34 * s, 2)


def dark(k=1., food=(0, 2.5), tgt=(0, .6, .9)):
    """The hall of the second exam: black-green, a warm glow behind the wall."""
    A.air("plain", .8 * k)
    A.ground((60, 60), 10, .015, 3, Y.AGAR())
    if food:
        K.light("POINT", (food[0], food[1], 1.0), 110, (1, .62, .20), .25).visible_glossy = False
    A.key(1.05, tgt)


def s_hall(S, T):
    """The second exam: memory! Burghi drags an enormous brass U into place, steps in front of it, spreads his arms; behind the wall the food glows like a sunrise."""
    dark()
    G_ = K.empty("tr", (0, 0, 0))
    trap(G_, 1.25, (0, 1.0))
    b = Y.burghi()

    def anim(t, lt, u):
        k = ease(seg(u, 0, .22))
        G_.location = (lerp(2.6, 0, k), 0, 0)
        G_.rotation_euler.z = lerp(.5, 0, k)
        s = math.sin(lt * 3.4)
        a = ease(seg(u, .24, .36))
        bu(T, t, lt, b, lerp(1.2, -.15, k), .75, lerp(1.2, .05, a) + .12 * s * a, z=.02 * abs(math.sin(lt * 14)) * (1 - a), look=(.3 * s, .0), wide=lerp(.9, -.1, seg(u, .6, .7)), brow=lerp(1, -1, ease(seg(u, .6, .7))), tilt=lerp(-.2, .06 * s, a), arms=(lerp(1.4, 1.9, a), lerp(1.4, 1.9 - .5 * seg(u, .6, .7), a)), blink=lt - 2.3)
        cam((lerp(-1.9, .7, ease(u)), lerp(-2.1, -1.7, u), lerp(.75, 1.15, u)), (lerp(.5, -.05, ease(u)), 1.0, lerp(.75, .92, u)), 23, roll=lerp(-.09, .05, u))
        return {}
    return anim


def s_trap(S, T):
    """The trap: from above; the applicant creeps straight for the glow and bumps softly into the wall; Ziad leans over the brass from behind and holds the flake out of reach."""
    dark()
    trap(None, 1., (0, 1.0), food=False)
    B = Y.Blob((0, 0, .0), None, True, 5, 2)
    TR = Trail([(-.9, -2.6), (-.3, -1.4), (.15, -.2), (0, .9), (.0, 2.05)], .13)
    z = Y.ziad((0, 0, 0), 0)
    O = Y.oat(None, (0, 0, 0), .24, 2)

    def anim(t, lt, u):
        k = ease(seg(u, .0, .55))
        TR.set(0, k * .97)
        p = TR.S(k * .97)
        bmp = math.sin(PI * seg(u, .52, .62))
        B.E.location = (p[0], p[1] - .06 * bmp, 0)
        g = math.sin(lt * 5)
        re = seg(u, .55, .65)
        B.set(t, .25, .34 - .06 * bmp, (.04 * g * (1 - re), .06 + .08 * re), ((-.20, .14 + .26 * re, .30 + .42 * re + .03 * g), (.20, .14 + .26 * re, .30 + .42 * re - .03 * g)), .14, pw=3.)
        z.location, z.rotation_euler = (.18, 3.25, 0), (0, 0, -.05)
        zi(T, t, z, (.20, -.42, 1.10 + .03 * g, -.5, .8), (-.24, -.36, 1.02, .1, .4), 1, yaw=-.08, pitch=.28, brows=.7, blink=lt - 1.9)
        bpy.context.view_layer.update()
        O.location, O.rotation_euler = z.matrix_basis @ Vector((.15, -.55, 1.12 + .03 * g)), (.9, .1 * g, .3)
        cam((lerp(1.9, -.2, ease(u)), lerp(-1.7, -1.1, u), lerp(2.7, 2.1, u)), (lerp(-.2, .08, u), lerp(1.3, 2.5, ease(u)), lerp(.3, .80, u)), 21, roll=lerp(.10, -.04, u))
        return {}
    return anim


def s_market(S, T):
    """Like me in the market! Burghi with a full basket rolls round a lamp post between fruit stalls, passes the same melon again, again, again; faster every time."""
    A.air("dawn21", .8)
    A.ground((50, 50), 10, .02, 3, mat("y_st", (.20, .13, .065), .9, bump=.7, bscale=9))
    q = random.Random(7)
    cols = [Y.SAFF, Y.RUST, Y.GREEN, Y.OAT]
    for i in range(9):
        a = -.9 + (PI + 1.8) * i / 8
        x, y = 2.35 * math.cos(a), 1.7 + 2.35 * math.sin(a)
        E = K.empty("sl", (x, y, 0))
        E.rotation_euler.z = a + PI / 2
        Y.boxes("sl", [(0, 0, .38, .56, .34, .38)], Y.WALN(), E, 0, 1, .02)
        for r_ in range(4):
            for c_ in range(7):
                K.prim("uv_sphere", "sl", cols[(i + (r_ > 1)) % 4](), E, loc=(-.45 + .15 * c_ + q.uniform(-.01, .01), .26 - .16 * r_, .84 - .02 * r_ + .02 * q.random()), scale=(.080, .080, .074), segments=20, ring_count=12)
        for s_ in (-.52, .52):
            K.prim("cylinder", "sl", Y.GOLD(), E, loc=(s_, -.28, 1.05), radius=.018, depth=2.1, vertices=20)
        n = 21
        m_ = cols[(i + 2) % 3]()
        v = [(-.62 + 1.24 * k / (n - 1), yy, zz + .03 * math.sin(k * PI / 2.5)) for yy, zz in ((-.36, 2.14), (.10, 2.0), (.52, 1.72)) for k in range(n)]
        o = K.mesh("aw", v, [(r_ * n + k, r_ * n + k + 1, (r_ + 1) * n + k + 1, (r_ + 1) * n + k) for r_ in range(2) for k in range(n - 1)], m_, E)
        o.modifiers.new("s", "SOLIDIFY").thickness = .01
    K.prim("cylinder", "lp", Y.GREEN(), None, loc=(0, 1.7, 1.3), radius=.045, depth=2.6, vertices=30)
    K.prim("uv_sphere", "lp", Y.AMB(), None, loc=(0, 1.7, 2.7), radius=.15, segments=30, ring_count=18)
    K.light("POINT", (0, 1.7, 2.4), 160, (1, .72, .34), .15)
    ML = K.prim("uv_sphere", "ml", mat("y_ml", (.05, .22, .05), .4), None, loc=(-.78, -.30, .20), scale=(.27, .21, .20), segments=50, ring_count=30)
    b = Y.burghi()
    BK = K.empty("bk", (0, 0, 0))
    V.lathe("bk", [(0, 0), (.16, 0), (.21, .16), (.20, .16), (.15, .02), (0, .02)], mat("y_bk2", (.42, .24, .08), .9, bump=1., bscale=40), BK, n=40)
    K.tube("bk", [(-.20, 0, .15), (-.14, 0, .34), (0, 0, .42), (.14, 0, .34), (.20, 0, .15)], .012, Y.WALN(), BK)
    for i in range(6):
        K.prim("uv_sphere", "bk", cols[i % 3](), BK, loc=(.10 * math.cos(i), .10 * math.sin(i), .17), radius=.07, segments=20, ring_count=12)
    A.key(1.2, (0, .8, .9))

    def anim(t, lt, u):
        a = -PI / 2 - .9 + 2 * PI * 2.1 * u ** 1.35
        r = 1.12
        x, y = r * math.cos(a), 1.7 + r * math.sin(a)
        f = a + PI / 2 + PI / 2
        fr = max(0, -math.sin(a))                                                     # in front of us
        s = math.sin(lt * 5)
        bu(T, t, lt, b, x, y, a + PI - .9 * fr, z=.02 * abs(math.sin(lt * 9)), look=(.7 * s, -.1), wide=.9, brow=.9, tilt=-.10, arms=(1.0, 1.5), shake=.5, blink=lt - 1.6)
        bpy.context.view_layer.update()
        BK.location = bpy.data.objects["b_hand.1"].matrix_world.translation + Vector((0, 0, -.40))
        BK.rotation_euler = (.1 * s, .12 * s, a)
        cam((lerp(-.9, .9, ease(u)), lerp(-2.6, -2.3, u), lerp(1.0, 1.5, u)), (0, 1.0, lerp(.90, .84, u)), 22, roll=lerp(-.06, .08, u))
        return {}
    return anim


def s_behind(S, T):
    """Look behind him. What does he leave? The yellow one creeps out of the picture; Ziad kneels with a lantern close over the floor: in its light a shining road appears, curve after curve."""
    dark(.6, food=None)
    TR = Trail([(-1.5, 3.8), (-.6, 3.1), (.8, 2.7), (.9, 1.9), (-.3, 1.55), (-.7, .95), (.1, .55), (1.1, .60), (2.2, .30)], .12)
    B = Y.Blob((0, 0, 0), None, True, 5, 2)
    z = Y.ziad((0, 0, 0), 0)
    LT = K.empty("lt", (0, 0, 0))
    K.prim("cylinder", "lt", Y.GREEN(), LT, loc=(0, 0, .02), radius=.085, depth=.04, vertices=40)
    K.prim("uv_sphere", "lt", Y.AMB(), LT, loc=(0, 0, .13), scale=(.060, .060, .085), segments=26, ring_count=16)
    K.prim("cylinder", "lt", Y.GREEN(), LT, loc=(0, 0, .235), radius=.07, depth=.03, vertices=40)
    K.tube("lt", [(-.07, 0, .24), (-.05, 0, .36), (0, 0, .40), (.05, 0, .36), (.07, 0, .24)], .007, Y.GOLD(), LT)
    LL = K.light("POINT", (0, 0, 0), 42, (1, .68, .28), .08)

    def anim(t, lt, u):
        g = math.sin(lt * 5)
        k = lerp(.80, 1.0, ease(seg(u, 0, .6)))
        p = TR.S(k)
        B.E.location = (p[0], p[1], 0)
        B.set(t, .23, .30, (.06, 0), ((.26, -.12, .34 + .04 * g), (.10, -.26, .32 - .04 * g)), .14, pw=3.)
        TR.set(0, k)
        d = ease(seg(u, .15, .55))
        z.location, z.rotation_euler = (-1.15, 1.75, 0), (0, 0, lerp(.9, .5, d))
        h = (-.10, -.46, lerp(1.10, .70, d) + .015 * g)
        zi(T, t, z, (.30, -.19, .98, 1.05, .35), (h[0], h[1], h[2], .1, .8), 1, yaw=.25 - .2 * d, pitch=.12 + .20 * d, brows=.8 * d, blink=lt - 1.2)
        q = z.matrix_basis @ Vector((h[0], h[1] - .03, h[2] - .42))
        LT.location, LT.rotation_euler = q, (.12 * g, 0, .3)
        LL.location = q + Vector((.05, -.12, .13))
        cam((lerp(1.7, .1, ease(u)), lerp(-1.6, -1.35, u), lerp(.55, 1.45, ease(u))), (lerp(.9, -.35, ease(u)), 1.45, lerp(.28, .62, u)), 23, roll=lerp(-.08, .06, u))
        return {}
    return anim


def s_drool(S, T):
    """Drool! On my carpet! A precious carpet: Burghi tries to roll away, long shining strings hang between his wheel and the wool; he pulls, the carpet comes along."""
    Y.office(clock=None, map_=True, window=False, desk=False, tgt=(0, .8, 1.))
    n, m_ = 60, 40
    v = [(-1.5 + 3. * i / (n - 1), .2 + 1.9 * j / (m_ - 1), .02) for i in range(n) for j in range(m_)]
    f = [(i * m_ + j, (i + 1) * m_ + j, (i + 1) * m_ + j + 1, i * m_ + j + 1) for i in range(n - 1) for j in range(m_ - 1)]
    CP = K.mesh("cp", v, f, mat("y_cp", (.24, .045, .016), .98, bump=1., bscale=70), None)
    CP.modifiers.new("s", "SOLIDIFY").thickness = .012
    IN = K.mesh("cp", v, [g for g in f if 5 < g[0] // m_ < n - 7 and 4 < g[0] % m_ < m_ - 6 and not (8 < g[0] // m_ < n - 10 and 7 < g[0] % m_ < m_ - 9)], Y.SAFF(), None)
    V0 = np.array(v)
    TR = Trail([(-1.7, 1.9), (-.9, 1.6), (-.2, 1.75), (.5, 1.3), (0, .9), (.6, .55), (1.7, .45)], .10, z=.034)
    b = Y.burghi()
    ST = [K.tube("sg", [(0, 0, 0)] * 4, .013, GLOW(), None, [1.8, .8, .7, 1.5]) for _ in range(9)]

    def anim(t, lt, u):
        s = math.sin(lt * 7)
        k = ease(seg(u, .2, .8))
        c = np.array([.05, .95])
        d = np.exp(-(((V0[:, 0] - c[0]) ** 2 + (V0[:, 1] - c[1]) ** 2) / .10))
        P = V0.copy()
        P[:, 2] += .26 * k * d * (1 + .15 * s)
        A.put(CP, P)
        A.put(IN, P + (0, 0, .010))
        TR.set(0, 1)
        TR.o.location.z = 0
        V_ = np.zeros(len(TR.o.data.vertices) * 3)
        TR.o.data.vertices.foreach_get("co", V_)
        V_ = V_.reshape(-1, 3)
        V_[:, 2] += .26 * k * np.exp(-(((V_[:, 0] - c[0]) ** 2 + (V_[:, 1] - c[1]) ** 2) / .10)) * (1 + .15 * s)
        A.put(TR.o, V_)
        zz = .06 + .50 * k + .04 * s * k
        bu(T, t, lt, b, .05, .95, .12 * s, z=zz, look=(.1 * s, -.85), wide=1, brow=-1, nod=.20, tilt=.10 * s, arms=(1.9 + .3 * s, 1.9 - .3 * s), shake=.5, blink=9)
        for i, o in enumerate(ST):
            a = i * .698
            q0 = Vector((.05 + (.10 + .05 * (i % 3)) * math.cos(a), .95 + .12 * math.sin(a), .03 + .24 * k))
            q1 = Vector((.05 + .035 * math.cos(a), .95 + .07 * math.sin(a), zz + .05))
            mid = q0.lerp(q1, .5) + Vector((.03 * math.sin(lt * 9 + i), 0, 0))
            A.pts(o, [q0, q0.lerp(mid, .6), mid.lerp(q1, .4), q1])
        cam((lerp(-1.4, .6, ease(u)), lerp(-1.7, -1.4, u), lerp(.65, 1.05, u)), (.04, .95, lerp(.62, .92, u)), 23, roll=lerp(-.08, .07, u))
        return {}
    return anim


def uturn(par, m):
    """The picture on the signs: an arrow that turns round."""
    K.tube("ut", [(-.055, 0, -.07), (-.055, 0, .02), (-.035, 0, .062), (0, 0, .075), (.035, 0, .062), (.055, 0, .02), (.055, 0, -.03)], .013, m, par)
    K.mesh("ut", [(.010, -.004, -.025), (.100, -.004, -.025), (.055, -.004, -.090)], [(0, 1, 2)], m, par, smooth=False).modifiers.new("s", "SOLIDIFY").thickness = .012


def s_signs(S, T):
    """These are his signs: I passed here, so do not come back! Down in the shining road little sign plates sprout from the slime like mushrooms, each with an arrow that turns round; the yellow finger comes, feels one, jumps back, chooses another way."""
    dark(.9, food=(2.6, 3.4), tgt=(0, .9, .4))
    TR = Trail([(-2.6, .2), (-1.5, .7), (-.4, .55), (.4, .95), (.1, 1.7), (-.8, 2.0), (-1.9, 1.8), (-3.2, 2.2)], .17)
    TR.set(0, 1)
    SG = []
    for i, k in enumerate((.20, .36, .50, .62, .74, .86)):
        p = TR.S(k)
        E = K.empty("sg", (p[0], p[1], 0))
        E.rotation_euler.z = random.Random(i).uniform(-.3, .3)
        K.tube("sg", [(0, 0, 0), (.01, 0, .14), (0, 0, .30)], .020, GLOW(), E, [2.2, .8, 1])
        PL = K.empty("pl", (0, 0, .40), E)
        K.prim("cylinder", "sg", GLOW(), PL, rot=(PI / 2, 0, 0), radius=.150, depth=.034, vertices=70, bevel=.010)
        K.prim("cylinder", "sg", Y.INK(), PL, loc=(0, -.012, 0), rot=(PI / 2, 0, 0), radius=.126, depth=.02, vertices=70)
        D_ = K.empty("dd", (0, -.028, 0), PL)
        uturn(D_, Y.SAFF())
        SG.append((E, k))
    B = Y.Blob((0, 0, 0), None, True, 5, 2)
    z = Y.ziad((0, 0, 0), 0)

    def anim(t, lt, u):
        for i, (E, k) in enumerate(SG):
            f = seg(u, .04 + .06 * i, .16 + .06 * i)
            E.scale = (max(1e-3, ease(f) + .25 * math.sin(PI * f)),) * 3
            E.rotation_euler.y = .12 * math.sin(lt * 4 + i)
        a, c = ease(seg(u, .28, .50)), ease(seg(u, .60, .92))
        hop = math.sin(PI * seg(u, .54, .64))
        x, y = lerp(-.55, .02, a) + 1.7 * c, lerp(-.75, .18, a) - .22 * hop + .25 * c
        B.E.location = (x, y, .10 * hop)
        g = math.sin(lt * 7)
        rc = ease(seg(u, .42, .52)) * (1 - seg(u, .55, .58))
        B.set(t, .22, .34 + .10 * hop, (.10 * c, .05 * rc - .08 * hop), ((lerp(-.24, -.24, rc), lerp(-.06, .28, rc), .32 + .06 * rc + .22 * hop), (.26, -.06, .34 + .03 * g + .22 * hop)), .14, pw=3.)
        z.location, z.rotation_euler = (1.55, 2.6, 0), (0, 0, -.45)
        zi(T, t, z, (.30, -.19, .98, 1.05, .35), (-.46, -.40, .98 + .03 * g, .3, .3), 1, yaw=-.2, pitch=.24, brows=.6, blink=lt - 2.2)
        cam((lerp(-1.5, 1.0, ease(u)), lerp(-1.9, -1.7, u), lerp(.42, .95, u)), (lerp(-.6, .75, ease(u)), 1.0, lerp(.30, .62, u)), 22, roll=lerp(.07, -.05, u))
        return {}
    return anim


def s_written(S, T):
    """A memory written on the ground! The floor is a giant sheet of paper; the yellow one writes long loops over it like a pen; Burghi rolls behind with a lens and reads with his finger."""
    A.air("plain", 1.2)
    A.ground((60, 60), 10, .015, 3, mat("y_pp", (.62, .52, .33), .9, bump=.3, bscale=40))
    for i in range(16):
        Y.boxes("li", [(0, -2 + .75 * i, .008, 14, .006, .003)], Y.GREEN(), None, 0, 1, 0)
    P = [(-3.4 + .115 * i + .42 * math.sin(i * .9), 1.0 + .42 * math.cos(i * .9) * (1 + .3 * math.sin(i * .37))) for i in range(48)]
    TR = Trail(P, .055, n=900, m=K.pbr("y_glo2", (.62, .30, .01), .12, coat=1.))
    B = Y.Blob((0, 0, 0), None, True, 5, 2)
    b = Y.burghi()
    LN = K.empty("ln", (0, 0, 0))
    K.prim("torus", "ln", Y.GOLD(), LN, major_radius=.17, minor_radius=.016, major_segments=60)
    K.prim("cylinder", "ln", K.pbr("y_gl", (.80, .92, .70), .02, coat=1., alpha=.10), LN, radius=.17, depth=.008, vertices=60)
    K.tube("ln", [(0, .16, 0), (0, .28, 0), (0, .42, 0)], .018, Y.WALN(), LN)
    A.key(1.3, (0, 1., .7))

    def anim(t, lt, u):
        k = lerp(.50, .92, u)
        TR.set(0, k)
        p = TR.S(k)
        B.E.location = (p[0], p[1], 0)
        g = math.sin(lt * 6)
        B.set(t, .20, .30, (.05, 0), ((.05, -.24, .26), (.20, .12, .36)), .14, pw=3.)
        x = -3.4 + .115 * 47 * k - 1.05
        bu(T, t, lt, b, x, 1.35, .30 + .1 * g, z=.02 * abs(g), look=(.3 * g, -.85), wide=.8, brow=1., nod=.28, tilt=.05 * g, arms=(.9, 1.0), blink=lt - 1.4)
        bpy.context.view_layer.update()
        h = bpy.data.objects["b_hand.1"].matrix_world.translation
        LN.location, LN.rotation_euler = h + Vector((.02, -.40, -.06)), (.35, .1 * g, 0)
        cam((x + lerp(1.2, .3, ease(u)), lerp(-1.6, -1.4, u), lerp(1.0, 2.0, ease(u))), (x + lerp(.35, .45, u), 1.2, lerp(.62, .55, u)), 22, roll=lerp(-.08, .07, u))
        return {}
    return anim


def grid(cols=6, rows=4, dx=1.25, dy=1.20, s=.36, y0=.2):
    return [((i - (cols - 1) / 2) * dx, y0 + j * dy) for j in range(rows) for i in range(cols)]


class Runner:
    """A small yellow drop with its trail that leaves a small trap (ok) or stays in it."""

    def __init__(self, c, s, ok, seed, trail=True):
        q = random.Random(seed)
        x, y = c
        self.sd = q.choice((-1, 1))
        w_ = self.sd
        if ok:
            P = [(0, .2), (.1 * w_, 1.3), (-.8 * w_, 1.25), (-.6 * w_, .3), (.3 * w_, -.35), (1.6 * w_, -.45), (1.95 * w_, .8), (1.5 * w_, 2.1), (.2 * w_, 2.45)]
        else:
            P = [(0, .2)] + [(.75 * w_ * math.sin(a + q.uniform(-.2, .2)) * q.uniform(.6, 1.1), .8 + .55 * math.cos(a) * q.uniform(.6, 1.1)) for a in np.arange(0, 12.5, .8)]
        P = [(x + a * s, y + b_ * s) for a, b_ in P]
        self.T = Trail(P, .085 * s / .36 * .5, n=120)
        self.trail = trail
        self.b = K.prim("uv_sphere", "rn", Y.SLIME(), None, segments=30, ring_count=18)
        self.s, self.sp, self.p = s, q.uniform(.85, 1.15), q.uniform(0, 6)

    def set(self, k, t):
        k = min(1, k * self.sp)
        p = self.T.S(k)
        r = .30 * self.s
        w_ = .10 * math.sin(t * 9 + self.p)
        self.b.location, self.b.scale = (p[0], p[1], r * .5), (r * (1 + w_), r * (1 - w_), r * .8)
        self.T.set(0, k if self.trail else 1e-4)


def s_many(S, T):
    """They tried twenty four. Twenty three got out! Four rows of six small traps like a town; in each a yellow drop with a shining road finds the way round to its lamp; only one goes on turning; Ziad, big behind the town, counts and applauds."""
    dark(.9, food=None, tgt=(0, 2, .8))
    R_ = []
    for i, c in enumerate(grid()):
        trap(None, .36, c)
        R_.append(Runner(c, .36, i != 9, 3 + i))
    for x in (-2.5, 0, 2.5):
        for y in (.8, 3.4):
            K.light("POINT", (x, y, 1.7), 60, (1, .70, .32), .2).visible_glossy = False
    z = Y.ziad((0, 0, 0), 0)

    def anim(t, lt, u):
        for i, r in enumerate(R_):
            r.set((lt / max(T.we(7) - T.w(7), .1) * 1.15) if i != 9 else u * .8, t)
        g = math.sin(lt * 11)
        a = ease(seg(u, .55, .68))
        z.location, z.rotation_euler = (.15, 5.9, 0), (0, 0, 0)
        d = .05 + .06 * abs(g)
        zi(T, t, z, (lerp(.34, d, a), lerp(-.34, -.40, a), lerp(1.05, 1.24, a), lerp(.2, -.2, a), lerp(0, 1.0, a)), (lerp(-.42, -d, a), lerp(-.42, -.40, a), lerp(1.02 + .03 * g, 1.24, a), lerp(.3, -.2, a), lerp(.1, 1.0, a)), 1, yaw=.35 * math.sin(lt * 1.6) * (1 - a), pitch=.26 - .16 * a, brows=.5 + .5 * a, blink=lt - 1.8)
        cam((lerp(-3.0, .5, ease(u)), lerp(-1.9, -2.7, u), lerp(1.8, 3.3, u)), (lerp(-.5, .1, u), lerp(2.0, 3.0, u), lerp(.30, .55, u)), lerp(20, 22, u), roll=lerp(-.10, .04, u))
        return {}
    return anim


def s_fill(S, T):
    """And if we fill the whole ground with drool? Burghi, mischievous, tips a bucket of shining slime: it spreads over the whole floor to our lens."""
    dark(.8, food=(0, 3.6))
    trap(None, 1., (0, 1.6), food=False)
    b = Y.burghi()
    BK = K.empty("bk", (0, 0, 0))
    V.lathe("bk", [(0, -.15), (.13, -.15), (.18, .15), (.172, .15), (.12, -.135), (0, -.135)], Y.STEEL(), BK, n=60)
    K.prim("cylinder", "bk", GLOW(), BK, loc=(0, 0, .10), radius=.165, depth=.02, vertices=50)
    PO = K.tube("po", [(0, 0, 0)] * 4, .055, GLOW(), None, [1, .8, .8, 1.6])
    n, j = 160, 24
    a, q = np.arange(n) * 2 * PI / n, np.linspace(0, 1, j)
    PU = K.mesh("pu", np.zeros((n * j, 3)), [(i * n + k, i * n + (k + 1) % n, (i + 1) * n + (k + 1) % n, (i + 1) * n + k) for i in range(j - 1) for k in range(n)], GLOW(), None)

    def anim(t, lt, u):
        k = ease(seg(u, .22, .42))
        g = math.sin(lt * 5)
        bu(T, t, lt, b, -.15, 1.05, .25 - .1 * g, z=.05, look=(.2, -.4 + .2 * (1 - k)), wide=.3, brow=-.9, tilt=.10 + .04 * g, nod=.08, arms=(1.0, 1.75), blink=lt - 1.)
        bpy.context.view_layer.update()
        h = bpy.data.objects["b_hand.1"].matrix_world.translation
        c = h + Vector((.05, -.16, .08))
        BK.location, BK.rotation_euler = c, (1.95 * k, .1, 0)
        on = seg(u, .33, .40)
        lip = c + Vector((0, -.20, -.02))
        PO.hide_render = on <= 0
        zz = lerp(lip.z, .02, on)
        A.pts(PO, [lip, lip + Vector((0, -.05, -.08)), Vector((lip.x + .01 * g, lip.y - .08, lerp(lip.z, zz, .6))), Vector((lip.x, lip.y - .08, zz))])
        r = 6.5 * seg(u, .38, 1.) ** .9
        rr = r * (1 + .10 * np.sin(3 * a + 1) + .06 * np.sin(7 * a + t) + .03 * np.sin(13 * a - t))
        x = lip.x + np.outer(q, rr * np.cos(a))
        y = lip.y - .08 + np.outer(q, rr * np.sin(a))
        z = .012 + .035 * np.exp(-((q - .97) / .03) ** 2)[:, None] * np.ones(n)[None] + .006 * np.sin(x * 9 + t) * np.sin(y * 8 - t)
        z[-1] = 0
        A.put(PU, np.stack([x, y, z * (r > .02)], -1).reshape(-1, 3))
        cam((lerp(1.2, -.4, ease(u)), lerp(-1.7, -2.1, u), lerp(1.25, .95, u)), (.02, 1.0, lerp(.95, .72, u)), 22, roll=lerp(.06, -.07, u))
        return {}
    return anim


def s_lost(S, T):
    """The signs are lost: the whole floor shines; the camera flies low through the town of traps: in most of them the drops turn helplessly; only eight reach a lamp."""
    A.air("plain", .8)
    A.ground((60, 60), 10, .015, 3, K.pbr("y_glf", (.34, .19, .016), .16, coat=1.))
    R_ = []
    OK_ = (1, 4, 6, 11, 14, 16, 19, 23)
    for i, c in enumerate(grid()):
        trap(None, .36, c, m=Y.GOLD())
        R_.append(Runner(c, .36, i in OK_, 40 + i, trail=False))
    for x in (-2.5, 0, 2.5):
        for y in (.8, 3.4):
            K.light("POINT", (x, y, 1.7), 28, (1, .70, .32), .2).visible_glossy = False
    A.key(1., (0, 2, .3))

    def anim(t, lt, u):
        for i, r in enumerate(R_):
            r.set(u * (1.25 if i in OK_ else .75), t)
        k = ease(u)
        cam((lerp(-3.7, 2.2, k), lerp(-.9, -1.7, u), lerp(.75, 3.4, ease(seg(u, .25, 1)))), (lerp(-1.4, .1, k), lerp(1.2, 2.1, u), lerp(.10, .0, u)), lerp(21, 24, u), roll=lerp(.12, -.08, u))
        return {}
    return anim


def s_keys(S, T):
    """I shall try it with my keys! At his door Burghi pulls a ring of keys out of a jar of slime: a long string from the pocket to the keyhole; it snaps back and the keys stick on his forehead."""
    Y.office(clock=None, map_=False, window=False, desk=False, tgt=(0, 1., 1.2))
    Y.boxes("do", [(.95, 3.02, 1.15, .52, .05, 1.15)], Y.GREEN(), None, 0, 1, .02)
    K.prim("cylinder", "do", Y.GOLD(), None, loc=(.60, 2.95, 1.10), rot=(PI / 2, 0, 0), radius=.07, depth=.03, vertices=50)
    b = Y.burghi()
    KY = K.empty("ky", (0, 0, 0))
    K.prim("torus", "ky", Y.STEEL(), KY, rot=(PI / 2, 0, 0), major_radius=.075, minor_radius=.007, major_segments=50)
    for i, a in enumerate((-.5, 0, .5)):
        E = K.empty("k1", (.075 * math.sin(a), -.006 * i, -.075 * math.cos(a)), KY)
        E.rotation_euler.y = -a
        K.prim("torus", "ky", Y.GOLD(), E, loc=(0, 0, -.035), rot=(PI / 2, 0, 0), major_radius=.030, minor_radius=.009, major_segments=36)
        Y.boxes("ky", [(0, 0, -.13, .008, .006, .068), (.018, 0, -.175, .014, .006, .008), (.018, 0, -.150, .011, .006, .007)], Y.GOLD(), E, 0, 1, .002)
    JR = K.empty("jr", (-.55, .80, .80))
    K.prim("cylinder", "st", Y.WALN(), None, loc=(-.55, .85, .39), radius=.24, depth=.78, vertices=60, bevel=.02)
    V.lathe("jr", [(0, 0), (.13, 0), (.14, .02), (.14, .20), (.12, .23), (.125, .25)], K.pbr("y_gl", (.80, .92, .70), .02, coat=1., alpha=.12), JR, n=60)
    K.prim("cylinder", "jr", GLOW(), JR, loc=(0, 0, .085), radius=.128, depth=.15, vertices=60)
    ST = K.tube("sg", [(0, 0, 0)] * 4, .020, GLOW(), None, [1.6, .7, .7, 1.4])

    def anim(t, lt, u):
        k = ease(seg(u, .08, .55))
        sn = seg(u, .62, .68)
        g = math.sin(lt * 6)
        bu(T, t, lt, b, .12, 1.15, lerp(-.35, .05, k), z=.05 + .04 * sn, look=(lerp(-.7, 0, sn), lerp(-.3, .6, sn)), wide=lerp(.4, 1., sn), brow=lerp(.8, -.6, sn), tilt=lerp(.10, -.12, k) + .15 * math.sin(lt * 30) * math.exp(-6 * max(0, u - .66) * 3) * (sn > .9), nod=-.05, arms=(lerp(1.35, 1.9, k), .7), blink=9)
        bpy.context.view_layer.update()
        h = bpy.data.objects["b_hand.-1"].matrix_world.translation
        f = bpy.data.objects["b_head"].matrix_world @ Vector((.0, -.33, .26))
        p = (h + Vector((0, -.05, -.05))).lerp(f, sn)
        KY.location, KY.rotation_euler = p, (0, .4 * g * (1 - sn), .1)
        a = Vector((-.55, .80, .98))
        ST.hide_render = sn > .5
        A.pts(ST, [a, a.lerp(p, .33) + Vector((0, 0, -.05)), a.lerp(p, .66) + Vector((0, 0, -.06)), p + Vector((0, 0, -.12))])
        cam((lerp(-1.1, .35, ease(u)), lerp(-1.4, -1.1, u), lerp(1.05, 1.3, u)), (lerp(-.15, .06, u), 1.05, lerp(1.0, 1.10, u)), 24, roll=lerp(-.06, .06, u))
        return {}
    return anim
