"""FILM 19, scene 9: a ship of grass.

Lines: 0 B Ziad! A ship is coming! And it is green! | 1 Z this is turf from another land; the sea cut it off and carried it to us | 2 B fine; and how many passengers? | 3 Z they examined only half of it, and found more than six hundred small animals! | (a tiny crowd pours out) 4 B six hundred?! I have one window! | 5 B quietly! One by one! Who stole my pen? |
6 Z you will not see them without a lens; most are smaller than a grain of rice | 7 B and what do they work here, without trees? | 8 Z ones like them help to make the soil; and without soil the trees do not come | 9 B so they are workers! Welcome all of you! | 10 Z and so life travels... without a ticket.
"""
import math
import random

try:
    import bpy
    import cast as C
    import clinic as M
    import island as I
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
SOURCES = [(1, 1, "Wikipedia"), (3, 3, "Wikipedia")]


def shots(T):
    w, e = T.w, T.we
    return [dict(t0=0, f=live(s_ship)), dict(t0=w(1) - .3, f=live(s_torn)), dict(t0=w(2) - .3, f=live(s_form)), dict(t0=w(3) - .3, f=live(s_lens)), dict(t0=e(3) + .25, f=live(s_pour)), dict(t0=w(4) - .3, f=live(s_window)), dict(t0=w(5) - .3, f=live(s_pen)),
            dict(t0=w(6) - .3, f=live(s_rice)), dict(t0=w(7) - .3, f=live(s_job)), dict(t0=w(8) - .3, f=live(s_soil)), dict(t0=w(9) - .3, f=live(s_helmets)), dict(t0=w(10) - .3, f=live(s_fleet))]


def s_ship(S, T):
    """A ship is coming! And it is green! Out of the lemon mist a floe of long grass rocks toward the black shore, a puffin stands on it like a captain; Burghi waves two signal paddles."""
    tick, sh = I.sea(.16, look="lemon", k=1.4, w=14)
    E, wv = I.raft((0, 9, 0), 1.35)
    PF = I.Puffin((0, 0, 0), 0, 1.25)
    M.chunk(None, 1.5, 3, I.LAVA(), .26, 5).location = (-.75, 1.7, -.30)
    b = I.burghi()
    PD = [K.empty("pd", (0, 0, 0)) for _ in range(2)]
    for p in PD:
        K.prim("cylinder", "pd", I.VERM(), p, loc=(0, 0, .30), rot=(PI / 2, 0, 0), radius=.13, depth=.02, vertices=50, bevel=.005)
        K.prim("cylinder", "pd", I.YEL(), p, loc=(0, -.012, .30), rot=(PI / 2, 0, 0), radius=.06, depth=.012, vertices=40)
        K.tube("pd", [(0, 0, -.05), (0, 0, .2)], .016, A.WOOD(), p)
    I.key(1.45, (0, 2.5, 1.3))

    def anim(t, lt, u):
        tick(t)
        k = ease(u)
        x, y = lerp(1.9, .75, k), lerp(9.5, 4.3, k)
        E.location = (x, y, sh(x, y, t) + .02)
        E.rotation_euler = (.07 * math.sin(lt * 1.6), .08 * math.sin(lt * 1.2 + 1), .3 + .12 * math.sin(lt * .7))
        wv(t)
        bpy.context.view_layer.update()
        PF.E.location = E.matrix_world @ Vector((-.15, -.45, .30))
        PF.E.rotation_euler.z = -.2
        PF.act(t, (-.3, .2), 0, .4)
        s = math.sin(lt * 5)
        bu(T, t, lt, b, -.68, 1.75, .30 + .6 * seg(u, .55, .7), z=.07, look=(.5, .1), wide=.8, brow=.6, tilt=.05 * s, arms=(1.9 + .6 * s, 1.9 - .6 * s), blink=lt - 1.4)
        bpy.context.view_layer.update()
        for i, p in zip((-1, 1), PD):
            p.location = bpy.data.objects["b_hand.%d" % i].matrix_world.translation
            p.rotation_euler = (0, i * (.3 + .3 * s * i), 0)
        cam((lerp(-1.3, .30, ease(u)), lerp(-1.8, -1.35, u), lerp(1.20, 1.45, u)), (lerp(-.05, .05, u), 3, lerp(.92, .98, u)), 21, roll=lerp(-.06, .05, u))
        return {}
    return anim


def s_torn(S, T):
    """Turf from another land; the sea cut it off and carried it to us. A green cliff coast; the sea with its foam teeth bites a corner off like out of a pie, chews? No: sets it on its back and swims away with it."""
    I.air("sea", 1.6)
    tick, sh = I.sea(.14, w=16)
    f = lambda x, y: 1.55 * (.5 + .5 * math.tanh((x - .9 - .45 * math.sin(y * 1.1)) * 3.2)) + .10 * K.fbm(x, y, 4, 4) - .25
    K.terrain("cl", R.mat("cle", (.20, .11, .04), .95, bump=1.2, bscale=8, col2=(.10, .055, .02), cscale=2), (14, 20), 220, lambda a, b: f(a + 6.2, b + 9), None).location = (6.2, 9, 0)
    MD = I.Meadow(9000, (5.6, 7), 5.2, f, 5, (.16, .42))
    GR = K.terrain("gr", I.GREEN(), (12, 18), 160, lambda a, b: f(a + 6.2, b + 8) + (.03 if f(a + 6.2, b + 8) > 1.15 else -.3), None)
    GR.location = (6.2, 8, 0)
    SG = I.SeaGuy((-1.4, 6.6, -.1), 1.0, 2.6)
    E, wv = I.raft((1.4, 4.9, 1.1), .72, 700)
    CR = W.Dots(900, (.13, .07, .025), .0, "cr")
    d = np.random.default_rng(3).random((900, 5))
    I.key(1.5, (0, 5, 1.5))

    def anim(t, lt, u):
        tick(t)
        MD.set(9, t)
        a, c = ease(seg(u, .06, .28)), ease(seg(u, .40, .95))
        SG.E.location = (lerp(-2.4, -.35, a) - 1.9 * c, 6.0 - .8 * c, -.1)
        SG.E.rotation_euler.z = lerp(-.45, .15, c)
        SG.act(t, .78, lerp(.35, .15, c), .85 * a * (1 - seg(u, .30, .36)) + .06, (lerp(.9, .1, c), .1 + .5 * c), .3)
        k = seg(u, .33, .42)
        E.location = (lerp(1.15, .15, ease(k)) - 2.0 * c, lerp(4.6, 4.5, k) - .2 * c, lerp(1.10, 1.05, k) - .72 * c + .04 * math.sin(lt * 2))
        E.rotation_euler = (.10 * math.sin(lt * 2), lerp(0, -.12, k) + .06 * math.sin(lt * 1.7), 0)
        wv(t)
        g = np.clip((u - .33) * 2.4 - .3 * d[:, 0], 0, 1)
        CR.set(np.column_stack([1.0 + .9 * (d[:, 1] - .6) * (1 + g), 4.7 + .8 * (d[:, 2] - .5), 1.05 + .5 * g * d[:, 3] - 1.9 * g * g]), (.008 + .030 * d[:, 4] ** 2) * (g > 0) + 1e-5)
        cam((lerp(1.3, -1.0, ease(u)), lerp(-1.4, -1.1, u), lerp(1.8, 1.45, u)), (lerp(.25, -.25, u), 5, lerp(1.10, 1.02, u)), 21, roll=lerp(.05, -.05, u))
        return {}
    return anim


def s_form(S, T):
    """And how many passengers? Burghi pulls an endless paper list out of his desk; it unrolls over the stones; he licks? taps the pen on his tooth."""
    h = I.lava(look="lemon", k=1.35, seed=52, clear=2)
    I.post((0, 1.40, h(0, 1.4)), 0., lamp=False)
    b = I.burghi()
    n = 90
    PP = M.sheet("pp", 8, n, lambda a, c: (0, 0, 0), A.PAPER(), None)
    LN = M.sheet("ln", 2, n, lambda a, c: (0, 0, 0), A.INK(), None)
    LN2 = M.sheet("l2", 2, n, lambda a, c: (0, 0, 0), I.VERM(), None)
    PN = K.tube("pn", [(0, 0, 0), (.02, .03, .24)], .013, I.GOLD(), None, [.4, 1])
    I.key(1.4, (0, 1.2, 1.2))
    z0 = h(0, 1.4)

    def anim(t, lt, u):
        L_ = lerp(.4, 3.4, ease(seg(u, .05, .8)))
        q = np.linspace(0, L_, n)
        P = np.zeros((n, 3))
        for i, s in enumerate(q):                                           # over the desk, down its front, along the ground
            if s < .30:
                P[i] = (0, 1.42 - s, z0 + .765)
            elif s < 1.0:
                P[i] = (0, 1.10 - .06 * math.sin((s - .3) / .7 * PI), z0 + .765 - (s - .30))
            else:
                y = 1.10 - (s - 1.0) * .52
                x = .42 * math.sin((s - 1.0) * 2.1)
                P[i] = (x, y, h(x, y) + .055 + .03 * math.sin(s * 9 + lt * 3))
        W_ = np.linspace(-.15, .15, 8)
        A.put(PP, (P[:, None, :] + np.stack([W_ - .10, 0 * W_, 0 * W_], 1)[None]).reshape(-1, 3))
        for o, a, c in ((LN, -.20, -.02), (LN2, -.225, -.21)):
            A.put(o, (P[:, None, :] + np.array([[a, -.006, .006], [c, -.006, .006]])[None]).reshape(-1, 3))
        s = math.sin(lt * 6)
        bu(T, t, lt, b, .05, 1.85, -.05, z=h(0, 1.85) + .05, look=(-.1, -.1), wide=.6, brow=.5, nod=.10, tilt=.12 * math.sin(lt * 2), arms=(1.35 + .25 * math.sin(lt * 5), 2.0 + .06 * s), blink=lt - 1.0)
        bpy.context.view_layer.update()
        PN.location = bpy.data.objects["b_hand.1"].matrix_world.translation + Vector((-.02, -.06, -.02))
        cam((lerp(.9, -.5, ease(u)), lerp(-1.35, -1.0, u), lerp(1.55, 1.35, u)), (.0, 1.3, lerp(.92, 1.0, u)), 22, roll=lerp(.06, -.05, u))
        return {}
    return anim


def walkers(h, n, x0, x1, y0, y1, v=.35, s=(.10, .17), seed=5, out=None):
    q = random.Random(seed)
    A_ = [(q.uniform(0, 1), q.uniform(y0, y1), q.uniform(*s), q.uniform(.7, 1.4)) for _ in range(n)]
    L_ = abs(x1 - x0)
    d = 1 if x1 > x0 else -1

    def pos(i, t):
        p, y, r, k = A_[i]
        f = (p + t * v * k / L_) % 1
        x = x0 + (x1 - x0) * f
        y2 = y + .10 * math.sin(f * 9 + i)
        return x, y2, h(x, y2) + .01, d * PI / 2 - .5 * d + .3 * math.sin(t + i), r
    return pos


def s_lens(S, T):
    """They examined only half of it, and found more than six hundred small animals! Ziad holds the big lens over the grass; in the glass a whole street of little people with suitcases, waving."""
    tick, sh = I.sea(.05, look="lemon", k=1.35, w=12)
    E, wv = I.raft((.10, 1.9, .20), 1.05, 1100)
    z = I.ziad((-1.10, 1.75, .0), .60)
    M.chunk(None, 1.0, 3, I.LAVA(), .22, 5).location = (-1.2, 1.95, -.19)
    LN = K.empty("ln", (0, 0, 0))
    K.prim("torus", "ls", I.GOLD(), LN, rot=(PI / 2, 0, 0), major_radius=.60, minor_radius=.045, major_segments=100)
    K.tube("ls", [(-.58, 0, -.06), (-1.05, .06, -.12)], .042, A.LEATH(), LN)
    K.prim("cylinder", "ls", R.mat("lbk", (.30, .42, .10), .8, bump=.6, bscale=5, col2=(.13, .26, .05), cscale=1.4), LN, loc=(0, .17, 0), rot=(PI / 2, 0, 0), radius=.60, depth=.01, vertices=90)
    q = random.Random(4)
    GB = [K.tube("lg", [(x, .13, -.60), (x + .03, .12, -.2), (x + q.uniform(-.2, .2), .12, q.uniform(.0, .45))], .045, I.GREEN(), LN, [1.2, .9, .1]) for x in (-.45, -.28, -.05, .16, .34, .48)]
    qq = random.Random(9)
    PZ = [(qq.uniform(-.42, .42), qq.choice((-.42, -.20, .04)), qq.uniform(.7, 1.)) for _ in range(16)]
    MT = I.Mites(16, lambda i, t: (0, 0, 0, 0, .1))
    for o, _, _ in MT.O:
        o.parent = LN
    MT.pos = lambda i, t: (.42 * math.sin(PZ[i][0] * 7 + t * .35 * PZ[i][2]) * (1 - .45 * abs(PZ[i][1]) / .42), .02 - .04 * (i % 3), PZ[i][1], .5 * math.sin(t * 2 + i), .20 * PZ[i][2])
    for zz in (-.42, -.20, .04):
        K.tube("lt", [(-.55, .03, zz - .02), (0, .03, zz - .035), (.55, .03, zz - .02)], .018, A.LEATH(), LN)
    I.key(1.45, (0, 1.8, 1.0))
    K.light("AREA", (.4, -.6, 1.9), 26, (1, .92, .66), .8, (.2, 1.0, .9)).visible_glossy = False

    def anim(t, lt, u):
        tick(t)
        wv(t)
        MT.act(t)
        s = math.sin(lt * 1.7)
        LN.location, LN.rotation_euler = (.30 + .10 * s, 1.0, lerp(.98, 1.05, u)), (-.10, .04 * s, 0)
        bpy.context.view_layer.update()
        g = z.matrix_basis.inverted() @ (LN.matrix_world @ Vector((-.98, .06, -.11)))
        zi(T, t, z, (g.x, g.y, g.z, -.8, .3), (-.36, -.28, 1.12 + .03 * s, -1., .3), 1., yaw=.45 - .4 * seg(u, .5, .62), pitch=.12, brows=.4, blink=lt - 1.5)
        cam((lerp(-.75, .55, ease(u)), lerp(-1.25, -.75, ease(u)), lerp(1.35, 1.2, u)), (lerp(-.05, .20, u), 1.6, lerp(1.15, 1.04, u)), 22, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_pour(S, T):
    """The crowd pours out: down a grass blade as gangway, with suitcases, hundreds; the camera at their height runs along; the officer's wheel stands in the stream."""
    h = I.lava(look="lemon", k=1.4, seed=54, amp=.05, clear=1.6, stones=40)
    E, wv = I.raft((2.6, 3.6, .15), 1.5, 900)
    MT = I.Mites(150, walkers(h, 150, 2.4, -2.4, .35, 3.2, .75, (.13, .22), 5))
    b = I.burghi()
    I.key(1.45, (0, 1.6, .6))
    BL = K.tube("gw", [(2.4, 2.4, .95), (1.7, 2.0, .62), (1.0, 1.6, h(1, 1.6) + .02)], .10, I.GREEN(), None, [1.3, 1, .4])

    def anim(t, lt, u):
        wv(t)
        MT.act(t)
        s = math.sin(lt * 9)
        bu(T, t, lt, b, -.35, 2.35, .7 + .25 * math.sin(lt * 2.4), z=h(-.3, 2.3) + .03 + .03 * abs(s), look=(.5, -.7), wide=1.2, brow=.9, nod=.18, tilt=.10 * s, arms=(2.4 + .2 * s, 2.4 - .2 * s), blink=lt - 1.3)
        cam((lerp(1.35, -.75, ease(u)), lerp(-.95, -.70, u), lerp(.42, .62, u)), (lerp(.45, -.15, u), 1.9, lerp(.42, .52, u)), 20, roll=lerp(.06, -.06, u))
        return {}
    return anim


def s_window(S, T):
    """Six hundred?! I have one window! A tiny ticket window in a wide wall; Burghi's head just fits in it; in front the queue winds in ten bends to the horizon."""
    h = I.lava(look="sea", k=1.5, seed=55, amp=.04, clear=2.4, stones=24)
    BO = K.empty("bo", (.95, 2.6, 0))
    for x, z_, sx, sz in ((-.62, .95, .30, .95), (.62, .95, .30, .95), (0, .42, .34, .42), (0, 1.72, .94, .24)):
        K.prim("cube", "bo", A.WOOD(), BO, loc=(x, -.012 * (x == 0), z_), scale=(sx, .06, sz), size=2, bevel=.012)
    K.prim("cube", "bo", I.VERM(), BO, loc=(0, -.12, 1.98), rot=(.25, 0, 0), scale=(1.02, .26, .03), size=2, bevel=.012)
    K.prim("cube", "bo", I.GOLD(), BO, loc=(0, -.10, .86), scale=(.40, .14, .025), size=2, bevel=.01)
    BL = V.lathe("bl", [(.0, .09), (.04, .085), (.075, .02), (.08, 0), (0, 0)], I.GOLD(), BO, n=40)
    BL.location = (.27, -.14, .885)
    b = I.burghi()
    n = 190
    PTS = []
    for r in range(11):
        y = .55 + .62 * r + .03 * r * r
        w_ = 1.35 + .28 * r
        xs = np.linspace(-w_, w_ * (.55 if y < 3 else 1), 30)
        PTS += [(x, y) for x in (xs if r % 2 else xs[::-1])]
    PTS = [p for p in PTS if not (abs(p[0] - .95) < 1.05 and 2.2 < p[1] < 3.1)]
    P = np.array(PTS)

    def pos(i, t):
        f = (len(P) - 1) * (i / n) - .8 * t
        f = f % (len(P) - 1)
        k = int(f)
        a = P[k] * (1 - f + k) + P[k + 1] * (f - k)
        dv = P[k] - P[k + 1]
        if abs(dv).sum() > 1.6:
            a = P[k]
        return a[0], a[1], h(a[0], a[1]) + .01, math.atan2(dv[0], -dv[1]), .17 + .02 * (i % 4)
    MT = I.Mites(n, pos)
    I.key(1.45, (0, 2.2, 1.1))

    def anim(t, lt, u):
        MT.act(t)
        s = math.sin(lt * 3)
        bu(T, t, lt, b, .95, 2.86, -.10 + .10 * s, z=.10, look=(-.4, -.4), wide=1.2, brow=.9, nod=.14, tilt=.06 * s, arms=(1.0, 1.0), blink=lt - 1.6)
        cam((lerp(.6, -1.1, ease(u)), lerp(-1.6, -1.9, u), lerp(1.45, 2.6, ease(u))), (lerp(.60, .10, u), 2.7, lerp(1.15, .70, u)), 21, roll=lerp(-.05, .04, u))
        return {}
    return anim


def s_pen(S, T):
    """Quietly! One by one! Who stole my pen? They climb over Burghi: on the cap, down the arm, on the desk; four carry the golden pen away like a log; he turns after it."""
    h = I.lava(look="lemon", k=1.35, seed=56, clear=2)
    I.post((0, 1.10, h(0, 1.1)), 0., lamp=False)
    b = I.burghi()
    z0 = h(0, 1.1) + .745
    PN = K.tube("pn", [(-.30, 0, 0), (.30, 0, 0)], .030, I.GOLD(), None, [.5, 1])
    q = random.Random(3)
    DK = [(q.uniform(-.55, .55), q.uniform(.88, 1.32), q.uniform(.09, .14)) for _ in range(26)]
    HD = [(q.uniform(-1.4, 1.4), q.uniform(0, 1)) for _ in range(8)]

    def pos(i, t):
        if i < 26:
            x, y, s = DK[i]
            return x + .05 * math.sin(t * 1.3 + i), y, z0, .6 * math.sin(t * .8 + i * 2), s
        if i < 30:
            k = i - 26
            return anim.px - .21 + .14 * k, .84, z0 + .0, PI / 2, .135
        return 0, 0, 0, 0, .1
    MT = I.Mites(38, pos)
    H = bpy.data.objects["b_head"]
    for i in range(30, 38):
        MT.O[i][0].parent = H
    I.key(1.4, (0, 1, 1.2))

    def anim(t, lt, u):
        anim.px = lerp(-.45, .95, u)
        MT.act(t)
        for i in range(30, 38):
            o, p, f = MT.O[i]
            a, r = HD[i - 30]
            o.location = (.20 * math.sin(a * 2 + .4 * math.sin(t + i)), -.02 + .17 * math.cos(a * 2), .615 + .02 * abs(math.sin(t * f + p)))
            o.scale = (.13,) * 3
            o.rotation_euler = (0, 0, .6 * math.sin(t + i))
        PN.location = (anim.px, .84, z0 + .155 + .012 * abs(math.sin(lt * 16)))
        s = math.sin(lt * 4)
        bu(T, t, lt, b, -.02, 1.62, lerp(-.25, .45, ease(seg(u, .35, .75))), z=h(0, 1.6) + .06, look=(lerp(-.5, .7, u), -.5), wide=.9, brow=-.5, nod=.16, tilt=.08 * s, arms=(2.1 + .3 * s, 2.1 - .3 * s), blink=lt - 1.9)
        cam((lerp(-.80, .50, ease(u)), lerp(-1.05, -.80, u), lerp(1.45, 1.30, u)), (.03, 1.2, lerp(1.08, 1.05, u)), 24, roll=lerp(-.07, .06, u))
        return {}
    anim.px = 0
    return anim


def s_rice(S, T):
    """You will not see them without a lens; most are smaller than a grain of rice. On Ziad's open palm? A grain of rice as big as a whale on a black stone; the little people measure it with a tape, one stands on it and waves."""
    h = I.lava(look="lemon", k=1.4, seed=57, amp=.05, clear=1.6, stones=60)
    RC = K.prim("uv_sphere", "rc", K.pbr("rce", (.86, .78, .56), .35, sss=.35, coat=.3), None, loc=(.05, 1.8, .42), rot=(0, .06, .15), scale=(1.15, .36, .37), segments=80, ring_count=50)
    q = random.Random(6)
    PZ = [(q.uniform(-1.5, 1.4), q.uniform(.55, 1.15), q.uniform(-.6, .6)) for _ in range(12)]
    TP = K.tube("tp", [(-1.08, 1.30, .30), (0, 1.28, .22), (1.10, 1.38, .32)], .022, I.YEL(), None)
    z = I.ziad((-4.6, 14.5, -.4), .30)
    z.scale = (3.0,) * 3

    def pos(i, t):
        if i == 0:
            return .25, 1.76, .77, .1, .30
        if i == 1:
            return -1.18, 1.22, h(-1.18, 1.22) + .02, PI * .55, .30
        if i == 2:
            return 1.22, 1.30, h(1.22, 1.3) + .02, -PI * .55, .30
        x, y, a = PZ[(i - 3) % 12]
        return x + .10 * math.sin(t * .8 + i), y - .1, h(x, y) + .01, a + .3 * math.sin(t + i), .24
    MT = I.Mites(9, pos, False)
    I.key(1.5, (0, 1.6, .7))

    def anim(t, lt, u):
        MT.act(t)
        s = math.sin(lt * 2)
        zi(T, t, z, (.42, -.30, 1.34 + .05 * s, -1.4, .8), (-.40, -.28, 1.16 - .03 * s, -1., .4), 1., yaw=-.30, pitch=.2, brows=.3, blink=lt - 1.2)
        cam((lerp(-1.05, .75, ease(u)), lerp(-1.0, -.75, u), lerp(.85, 1.10, u)), (lerp(-.05, .05, u), 1.9, lerp(.68, .72, u)), 20, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_job(S, T):
    """And what do they work here, without trees? Burghi lies chin on the desk, eye to eye with one mite on an ink pad: job interview; the mite shrugs with six legs and shows its tiny certificate."""
    h = I.lava(look="sea", k=1.45, seed=58, clear=2)
    I.post((0, 1.10, h(0, 1.1)), 0.)
    b = I.burghi()
    z0 = h(0, 1.1) + .745
    K.prim("cylinder", "ip", I.VERM(), None, loc=(-.18, .93, z0 + .03), radius=.12, depth=.06, vertices=50, bevel=.01)
    MT = I.Mites(1, lambda i, t: (-.18, .93, z0 + .06, 2.2 + .9 * math.sin(t * 1.2), .26))
    CT = K.prim("cube", "ct", A.PAPER(), None, scale=(.075, .004, .055), size=2)
    I.key(1.4, (0, 1, 1.1))

    def anim(t, lt, u):
        MT.act(t)
        s = math.sin(lt * 2.4)
        CT.location, CT.rotation_euler = (-.05, .86, z0 + .20 + .02 * s), (-.2, .10 * s, .2)
        bu(T, t, lt, b, .20, 1.56, -.28, z=h(0, 1.56) - .04, look=(-.7, -.55), wide=.6, brow=.6, nod=.24, tilt=.16 * s, arms=(1.2, 1.2), blink=lt - 1.1)
        cam((lerp(-.85, .10, ease(u)), lerp(-.55, -.45, u), lerp(1.15, 1.25, u)), (.0, 1.1, lerp(1.0, 1.02, u)), 25, roll=lerp(-.06, .05, u))
        return {}
    return anim


def s_soil(S, T):
    """Ones like them help to make the soil; and without soil the trees do not come. A cut through the ground: above, black rock with a dead leaf; they carry crumbs, tread, roll; the layer of dark brown soil thickens under them, a root feels its way down, a seedling opens."""
    I.air("lemon", 1.35)
    n = 160
    x = np.linspace(-3.2, 3.2, n)
    Y0 = 1.7
    RK = M.sheet("rk", n, 20, lambda a, b: (0, 0, 0), I.LAVA(), None)
    SL = M.sheet("sl", n, 16, lambda a, b: (0, 0, 0), R.mat("sol", (.10, .048, .015), .95, bump=1.3, bscale=16, col2=(.20, .10, .03), cscale=9), None)
    TP = M.sheet("tp", n, 40, lambda a, b: (0, 0, 0), bpy.data.materials["sol"], None)
    base = .62 + .07 * np.sin(x * 2.1) + .05 * np.sin(x * 5.3 + 1)
    r = np.linspace(0, 1, 20)
    A.put(RK, np.stack([np.tile(x, 20), np.full(n * 20, Y0), (r[:, None] * base[None, :] - .6 * (1 - r[:, None])).ravel()], 1))
    E, lv = I.sprout((.55, 1.95, .7), 1.9)
    RT = [K.tube("rt", [(.55, Y0 - .02, .62), (.55 + dx * .5, Y0 - .03, .40), (.55 + dx, Y0 - .03, .40 - dz)], .022, A.CREAM(), None, [1, .7, .2]) for dx, dz in ((-.28, .1), (.05, .26), (.32, .12))]
    q = random.Random(8)
    TR = [(q.uniform(0, 1), q.uniform(1.76, 2.5), q.uniform(.7, 1.3)) for _ in range(26)]
    CB = [K.prim("ico_sphere", "cb", (bpy.data.materials["sol"], I.GREEN())[i % 3 == 0], None, radius=.055, subdivisions=2) for i in range(26)]
    I.key(1.45, (0, 1.8, .9))
    hs = [0.]

    def top(a):
        return .62 + .07 * math.sin(a * 2.1) + .05 * math.sin(a * 5.3 + 1) + hs[0] * (1 + .10 * math.sin(a * 3.7))

    def pos(i, t):
        p, y, k = TR[i]
        f = (p + t * .055 * k) % 1
        a = -3.0 + 6.0 * f
        return a, y, top(a), PI / 2 - .5, .24
    MT = I.Mites(26, pos, False)

    def anim(t, lt, u):
        k = ease(seg(u, .05, .75))
        hs[0] = .02 + .42 * k
        tz = np.array([top(a) for a in x])
        r2 = np.linspace(0, 1, 16)
        A.put(SL, np.stack([np.tile(x, 16), np.full(n * 16, Y0 - .003), (base[None, :] + r2[:, None] * (tz - base)[None, :]).ravel()], 1))
        yy = np.linspace(Y0 - .003, Y0 + 7, 40)
        A.put(TP, np.stack([np.tile(x * 1.0, 40), np.repeat(yy, n), (tz[None, :] + .05 * np.sin(yy[:, None] * 3 + x[None, :] * 2) * np.minimum(1, yy[:, None] - Y0)).ravel()], 1))
        MT.act(t)
        for i, o in enumerate(CB):
            c = MT.O[i][0].location
            o.location = c + Vector((.12, -.05, .20))
        g = ease(seg(u, .50, .95))
        E.location.z = top(.55) - .02
        E.scale = (1.9 * max(.01, g),) * 3
        E.rotation_euler = (0, .06 * math.sin(lt * 2), .3)
        for c in RT:
            c.scale = (1, 1, 1)
            c.location.z = top(.55) - .64
            c.hide_render = u < .47
        cam((lerp(-1.1, .8, ease(u)), lerp(-1.1, -.80, u), lerp(1.0, 1.25, u)), (lerp(-.10, .15, u), 1.9, lerp(.80, .92, u)), 21, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_helmets(S, T):
    """So they are workers! Welcome, all of you! Burghi with a yellow helmet over his cap; the little ones in rows, each under a yellow helmet too, throw their arms? jump at once; he hands out a shovel as big as a match."""
    h = I.lava(look="lemon", k=1.4, seed=59, amp=.03, clear=2.4, stones=24)
    b = I.burghi(False)
    V.lathe("hl", [(.30, .0), (.31, .02), (.25, .04), (.235, .14), (.15, .23), (0, .25)], I.YEL(), bpy.data.objects["b_head"], n=60).location = (0, .01, .425)
    n = 60
    PZ = [(-1.75 + .39 * (i % 10) + .19 * ((i // 10) % 2), .62 + .42 * (i // 10) + (.9 if i // 10 > 2 else 0)) for i in range(n)]
    PZ = [(x, y) for x, y in PZ if not (abs(x) < .38 and 1.3 < y < 3.0)]
    n = len(PZ)
    MT = I.Mites(n, lambda i, t: (*PZ[i], h(*PZ[i]) + .10 * abs(math.sin(t * 5.2)), .12 * math.sin(t + i), .27), False)
    hm = V.lathe("hm", [(.30, .0), (.31, .02), (.25, .04), (.22, .14), (.13, .21), (0, .23)], I.YEL(), None, n=26)
    HM = []
    for i in range(n):
        o = hm if i == 0 else bpy.data.objects.new("hm", hm.data)
        if i:
            K.link(o, None)
        HM.append(o)
    SV = K.empty("sv", (0, 0, 0))
    K.tube("sv", [(0, 0, -.24), (0, 0, .22)], .014, A.WOOD(), SV)
    K.prim("cube", "sv", A.STEEL(), SV, loc=(0, 0, -.32), scale=(.075, .010, .10), size=2, bevel=.01)
    I.key(1.45, (0, 1.6, 1.0))

    def anim(t, lt, u):
        MT.act(t)
        for (o, _, _), k in zip(MT.O, HM):
            k.location, k.rotation_euler, k.scale = o.location + Vector((0, 0, .60 * o.scale.z)), o.rotation_euler, (o.scale.x * .95,) * 3
        s = math.sin(lt * 5.2)
        bu(T, t, lt, b, 0, 1.95, .10 * math.sin(lt * 2.6), z=h(0, 1.95) + .03 + .05 * abs(s), look=(.1, -.4), wide=.6, brow=.2, nod=.08, tilt=.08 * s, arms=(1.75, 2.3 + .2 * s), blink=lt - 1.2)
        bpy.context.view_layer.update()
        SV.location, SV.rotation_euler = bpy.data.objects["b_hand.-1"].matrix_world.translation + Vector((0, -.04, .05)), (.1, .2 * s, 0)
        cam((lerp(1.1, -.80, ease(u)), lerp(-1.35, -1.05, u), lerp(1.05, 1.45, u)), (.0, 1.8, lerp(.88, .86, u)), 22, roll=lerp(.06, -.05, u))
        return {}
    return anim


def s_fleet(S, T):
    """And so life travels... without a ticket. Evening gold: the green floe drifts, on it Ziad sits? stands next to the puffin among waving grass; more floes far out like a fleet; a ticket tears and its pieces fly off as gulls."""
    tick, sh = I.sea(.12, look="lemon", k=1.5, w=18)
    E, wv = I.raft((0, 3.2, .05), 1.35, 1300)
    z = I.ziad((-.30, 3.2, .3), .25)
    PF = I.Puffin((0, 0, 0), 0, 1.35)
    FL = [I.raft((x, y, 0), s, 260, i + 4) for i, (x, y, s) in enumerate(((-6, 13, 1.1), (5, 17, 1.2), (-1.5, 24, 1.3), (9, 28, 1.4), (-12, 30, 1.6)))]
    G = I.Gulls(9, lambda i, t: (-3.5 + 1.6 * i + .4 * math.sin(t * .5 + i * 2) + .35 * t % 3 * 0 + .3 * (t % 40), 13 + 3 * math.sin(i * 1.7), 4.2 + 1.1 * math.sin(i * 2.3) + .2 * math.sin(t + i), PI / 2 + .2 * math.sin(i)), 1.5)
    I.key(1.5, (0, 3, 1.4))
    K.light("AREA", (3, 7, 3.4), 320, (1, .76, .34), 2, (0, 3.2, 1.2)).visible_glossy = False

    def anim(t, lt, u):
        tick(t)
        G.act(lt)
        E.location.z = sh(0, 3.2, t) + .06
        E.rotation_euler = (.05 * math.sin(lt * 1.3), .06 * math.sin(lt * 1.1 + 1), .15)
        wv(t)
        for i, (e, w2) in enumerate(FL):
            e.location.z = sh(e.location.x, e.location.y, t) + .02
            e.rotation_euler = (.06 * math.sin(lt + i), .07 * math.sin(lt * 1.2 + i), i)
        bpy.context.view_layer.update()
        p = E.matrix_world @ Vector((-.28, .05, .22))
        z.location = p
        z.rotation_euler.y = .4 * E.rotation_euler.y
        q = E.matrix_world @ Vector((.42, -.25, .22))
        PF.E.location = q
        PF.act(t, (-.4, .5), .5 * (u > .75) * abs(math.sin(lt * 7)), 0, .6 * (seg(u, .7, .8) * (1 - seg(u, .9, 1))))
        s = math.sin(lt * 1.6)
        zi(T, t, z, (.46, -.22, 1.22 + .10 * s, -1.4, .7), (-.42, -.24, 1.16 - .06 * s, -1.2, .5), ease(seg(u, .05, .3)), yaw=.25 - .35 * seg(u, .55, .7), pitch=-.05, brows=.3, blink=lt - 1.3)
        cam((lerp(-1.6, .8, ease(u)), lerp(-1.2, -1.7, u), lerp(1.15, 1.75, u)), (lerp(-.05, .15, u), 3.4, lerp(1.20, 1.25, u)), 21, roll=lerp(-.05, .04, u))
        return {}
    return anim
