"""FILM 21, scene 6: the cousin from Texas.

Lines: 0 B important question: has he got trouble with the police? | 1 Z he has a cousin, yellow like him; it turned up in a garden in Texas about fifty years ago | 2 B and what did it steal? | 3 Z nothing. It only grew. So the neighbours were afraid! | 4 B and what did they think? |
5 Z they thought it had come to invade the Earth! (a siren; a hose) | 6 B the firemen have come! Spray it with water! | 7 Z and it loves water... (bloop, bloop, bloop) | 8 B you have watered it! Where are YOUR brains? | 9 Z then the scientists came and said: do not be afraid, this hurts nobody |
10 B then it is a respectable family | 11 Z all they want is wet leaves... and some quiet | 12 B me too. But without leaves!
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
SOURCES = [(1, 1, "American Scientist"), (5, 5, "American Scientist"), (9, 9, "American Scientist")]


def shots(T):
    w, e = T.w, T.we
    return [dict(t0=0, f=live(s_police)), dict(t0=w(1) - .3, f=live(s_cousin)), dict(t0=w(2) - .3, f=live(s_stole)), dict(t0=w(3) - .3, f=live(s_grew)), dict(t0=w(4) - .3, f=live(s_think)), dict(t0=w(5) - .3, f=live(s_invade)), dict(t0=e(5) + .15, f=live(s_truck)), dict(t0=w(6) - .3, f=live(s_spray)),
            dict(t0=w(7) - .3, f=live(s_shower)), dict(t0=w(8) - .3, f=live(s_watered)), dict(t0=w(9) - .3, f=live(s_science)), dict(t0=w(10) - .3, f=live(s_family)), dict(t0=w(11) - .3, f=live(s_quiet)), dict(t0=w(12) - .3, f=live(s_hammock))]


def fence(x0, x1, y, h=1.05):
    """A picket fence of cream boards."""
    m = mat("y_fe", (.78, .68, .46), .7, bump=.3, bscale=30)
    n = int((x1 - x0) / .19)
    v, f = [], []
    for i in range(n):
        x = x0 + .19 * i
        o, k = len(v), h * (1 + .02 * math.sin(i * 7))
        for d in (-.012, .012):
            v += [(x - .06, y + d, 0), (x + .06, y + d, 0), (x + .06, y + d, k - .08), (x, y + d, k), (x - .06, y + d, k - .08)]
        f += [(o, o + 1, o + 2, o + 3, o + 4), (o + 9, o + 8, o + 7, o + 6, o + 5)] + [(o + j, o + 5 + j, o + 5 + (j + 1) % 5, o + (j + 1) % 5) for j in range(5)]
    K.mesh("fe", v, f, m, None, smooth=False)
    Y.boxes("fe", [((x0 + x1) / 2, y + .035, z, (x1 - x0) / 2, .018, .04) for z in (.25, h - .28)], m)


def grass(n=5200, box=((-7, 7), (-2.2, 9)), seed=1, h=(.05, .13)):
    q = random.Random(seed)
    for c, col in enumerate(((.10, .24, .03), (.18, .30, .04))):
        v, f = [], []
        for _ in range(n // 2):
            x, y, a, k = q.uniform(*box[0]), q.uniform(*box[1]), q.uniform(0, 6.28), q.uniform(*h)
            o, w_ = len(v), .008
            dx, dy = w_ * math.cos(a), w_ * math.sin(a)
            v += [(x - dx, y - dy, 0), (x + dx, y + dy, 0), (x + q.uniform(-.4, .4) * k, y + q.uniform(-.4, .4) * k, k)]
            f.append((o, o + 1, o + 2))
        K.mesh("grs", v, f, mat("y_gr%d" % c, col, .7, sss=.2), None, smooth=False)


def garden(sky="texas", k=.82, house=True, fy=5.2, pole=None):
    """A small garden in Texas in the evening sun: lawn, fence, a house with a porch lamp, trees behind."""
    A.air(sky, k)
    A.ground((90, 90), 20, .02, 5, mat("y_lw", (.095, .17, .035), .95, bump=.6, bscale=22, col2=(.15, .21, .05), cscale=2.2))
    grass()
    fence(-8, 8, fy)
    if house:
        Y.boxes("ho", [(-5.2, 9.4, 1.6, 2.6, 1.4, 1.6), (4.6, 10.2, 1.5, 2.3, 1.4, 1.5)], mat("y_ho", (.55, .30, .10), .8, bump=.2, bscale=12), None, 0, 1, .02)
        for x, y, z, w_ in ((-5.2, 9.4, 3.2, 3.0), (4.6, 10.2, 3.0, 2.7)):
            K.mesh("ro", [(x - w_, y - 1.8, z), (x + w_, y - 1.8, z), (x + w_, y + 1.8, z), (x - w_, y + 1.8, z), (x - w_ * .8, y, z + 1.3), (x + w_ * .8, y, z + 1.3)], [(0, 1, 5, 4), (2, 3, 4, 5), (1, 2, 5), (3, 0, 4)], mat("y_ro", (.045, .16, .11), .7, bump=.5, bscale=20), None, smooth=False)
        Y.boxes("wi", [(-6.2, 7.98, 1.7, .45, .03, .55), (-4.3, 7.98, 1.7, .45, .03, .55), (3.7, 8.78, 1.7, .4, .03, .5), (5.4, 8.78, 1.7, .4, .03, .5)], Y.AMB())
    q = random.Random(4)
    for i in range(9):
        x, y = -13 + 3.2 * i + q.uniform(-.6, .6), 15 + q.uniform(-1, 3)
        K.prim("cylinder", "tr", Y.WALN(), None, loc=(x, y, 1.2), radius=.18, depth=2.4, vertices=20)
        for j in range(4):
            o = K.prim("ico_sphere", "tr", mat("y_le", (.075, .20, .045), .9, bump=1., bscale=6), None, loc=(x + q.uniform(-.9, .9), y + q.uniform(-.6, .6), 2.9 + q.uniform(-.4, 1.1)), subdivisions=5, radius=q.uniform(.9, 1.4))
            for v in o.data.vertices:
                v.co *= 1 + .16 * K.fbm(v.co.x * 2 + i, v.co.y * 2, v.co.z * 2 + j, 3)
    if pole:
        x, y = pole
        K.prim("cylinder", "po", mat("y_po", (.13, .070, .030), .85, bump=.6, bscale=14), None, loc=(x, y, 2.6), radius=.11, depth=5.2, vertices=40)
        K.prim("cube", "po", mat("y_po", (.13, .070, .030), .85), None, loc=(x, y, 4.7), scale=(.75, .05, .06), size=2, bevel=.01)
        for s in (-.6, -.25, .25, .6):
            K.prim("uv_sphere", "po", Y.GREEN(), None, loc=(x + s, y, 4.82), radius=.05, segments=20, ring_count=12)
            K.tube("po", [(x + s - 14, y + 1.5, 5.3), (x + s - 6, y + .5, 4.55), (x + s, y, 4.86), (x + s + 6, y + .5, 4.55), (x + s + 14, y + 1.5, 5.3)], .010, Y.INK())


def fuligo(loc, seed=8):
    """The cousin: a yellow pillow, rough as scrambled egg."""
    return Y.Blob(loc, None, False, seed, 2)


def fireman(loc, rot=0., s=1.):
    m = A.Man(loc, rot, (.50, .34, .06), (.44, .22, .11), None, None, s=s, pants=(.10, .08, .04))
    r = Y.RUST()
    V.lathe("fh", [(.235, .205), (.24, .212), (.165, .215), (.168, .28), (.13, .345), (.05, .375), (0, .378)], r, m.H, n=60)
    K.prim("cube", "fh", r, m.H, loc=(0, .01, .37), scale=(.014, .13, .018), size=2, bevel=.008)
    K.prim("cylinder", "fh", Y.GOLD(), m.H, loc=(0, -.170, .270), rot=(PI / 2 - .25, 0, 0), radius=.042, depth=.014, vertices=6)
    for z in (.72, 1.12):
        K.prim("torus", "fh", Y.AMB(), m.E, loc=(0, 0, z), scale=(1, .82, 1), major_radius=.255 if z > 1 else .282, minor_radius=.012, major_segments=60)
    return m


def truck(loc, rot=0., s=1.):
    """An old fire engine; its front is −x. Returns (empty, lamp, wheels)."""
    E = K.empty("tk", loc)
    E.rotation_euler.z, E.scale = rot, (s,) * 3
    r, g = K.pbr("y_tk", (.42, .045, .012), .25, coat=.8), Y.GOLD()
    Y.boxes("tk", [(-.95, 0, .95, .55, .62, .50), (.65, 0, .85, 1.10, .62, .40), (-1.62, 0, .68, .20, .50, .24)], r, E, 0, 1, .07)
    Y.boxes("tk", [(-1.0, 0, 1.17, .30, .635, .20)], Y.INK(), E, 0, 1, .02)
    Y.boxes("tk", [(0, 0, .43, 1.80, .66, .035), (-1.86, 0, .46, .05, .70, .07)], g, E, 0, 1, .02)
    for sd in (-1, 1):
        for i in range(2):
            K.tube("tk", [(-.55, sd * .40 + .0, 1.46 + .14 * i), (.6, sd * .40, 1.46 + .14 * i), (1.95, sd * .40, 1.46 + .14 * i)], .022, A.CREAM(), E)
        for i in range(12):
            K.prim("cylinder", "tk", A.CREAM(), E, loc=(-.45 + .21 * i, sd * .40, 1.53), radius=.012, depth=.14, vertices=16)
    for y in (-.44, .44):
        K.prim("uv_sphere", "tk", Y.AMB(), E, loc=(-1.83, y, .74), scale=(.05, .10, .10), segments=26, ring_count=16)
    L_ = K.empty("tkl", (-.95, 0, 1.52), E)
    K.prim("cylinder", "tk", g, L_, loc=(0, 0, -.03), radius=.12, depth=.06, vertices=40)
    K.prim("uv_sphere", "tk", Y.AMB(), L_, loc=(0, 0, .06), scale=(.10, .10, .13), segments=30, ring_count=18)
    p = K.light("SPOT", (0, 0, .1), 700, (1, .55, .12), .08)
    p.data.spot_size = 1.2
    p.parent = L_
    p.rotation_euler = (PI / 2 - .15, 0, 0)
    WH = []
    for x in (-1.15, .95):
        for y in (-.60, .60):
            w_ = K.empty("tkw", (x, y, .34), E)
            K.prim("torus", "tk", Y.INK(), w_, rot=(PI / 2, 0, 0), major_radius=.26, minor_radius=.085, major_segments=60)
            K.prim("cylinder", "tk", g, w_, rot=(PI / 2, 0, 0), radius=.16, depth=.11, vertices=8)
            WH.append(w_)
    return E, L_, WH


class Jetw:
    """A jet of water from a to b: a curved tube and drops that fly along it."""

    def __init__(self, n=420, seed=2):
        self.q = np.random.default_rng(seed).random((n, 4))
        self.c = K.tube("jw", [(0, 0, 0)] * 6, .030, L.water() if hasattr(L, "water") else K.pbr("y_wa", (.55, .80, .66), .05, coat=1., alpha=.45), None, [.6, .8, 1., 1.3, 1.7, 2.2])
        self.d = W.Dots(n, (.62, .86, .70), .30, "jwd")

    def path(self, a, b, h, u):
        a, b = np.array(a), np.array(b)
        p = a[None] * (1 - u)[:, None] + b[None] * u[:, None]
        p[:, 2] += 4 * h * u * (1 - u)
        return p

    def set(self, t, a, b, h=.5, k=1.):
        q = self.q
        A.pts(self.c, [tuple(p) for p in self.path(a, b, h, np.linspace(0, k, 6))])
        u = (q[:, 0] + t * 1.7) % 1.35
        fly = u < 1
        p = self.path(a, b, h, np.minimum(u, 1) * k)
        s = np.where(fly, .03 + .10 * u, 1.)[:, None]
        r = (q[:, 1:4] - .5) * 2
        out = np.maximum(0, u - 1)[:, None]
        p = p + r * s * .8 * np.where(fly, 1, 0)[:, None] + out * np.stack([r[:, 0] * 3, r[:, 1] * 3 - 1, np.abs(r[:, 2]) * 4 - 14 * out[:, 0]], -1)
        self.d.set(p, .007 + .012 * q[:, 1])


def s_police(S, T):
    """Has he got trouble with the police? The interrogation: a dark office, one lamp on a bent neck pointed at the applicant; Burghi leans over the desk with half closed lids and turns the lamp closer."""
    Y.office(.45, clock=None, map_=False, window=True, tgt=(.3, .3, 1.))
    b = Y.burghi()
    B = Y.Blob((.42, .22, .805), None, True, 5, 2)
    LB = K.empty("lb", (-.18, .30, .80))
    K.prim("cylinder", "lb", Y.GREEN(), LB, loc=(0, 0, .015), radius=.10, depth=.03, vertices=50, bevel=.01)
    HD = K.empty("lbh", (0, 0, 0))
    V.lathe("lb", [(.035, .10), (.050, .08), (.12, -.03), (.115, -.03), (.045, .07), (.0, .075)], Y.GREEN(), HD, n=50)
    K.prim("uv_sphere", "lb", Y.AMB(), HD, loc=(0, 0, .0), radius=.045, segments=24, ring_count=16)
    NK = K.tube("lb", [(0, 0, 0)] * 4, .014, Y.GOLD())
    SP = K.light("SPOT", (0, 0, -.02), 120, (1, .78, .40), .03)
    SP.data.spot_size, SP.data.spot_blend = 1.3, .5
    SP.parent = HD

    def anim(t, lt, u):
        k = ease(seg(u, .15, .55))
        s = math.sin(lt * 2)
        p = Vector((lerp(-.10, .06, k), .20, lerp(1.36, 1.30, k)))
        HD.location, HD.rotation_euler = p, (0, -lerp(.8, .95, k), 0)
        A.pts(NK, [(-.18, .30, .83), (-.34, .30, 1.10), (-.28, .26, 1.36), tuple(p + Vector((-.07, 0, .07)))])
        bu(T, t, lt, b, -.78, .55, .85, z=.52, look=(.7, -.35), wide=-.25, brow=-1, nod=.10 + .05 * k, tilt=.08 + .03 * s, arms=(.35, 1.5 + .2 * k), blink=lt - 1.7)
        B.set(t, .23, .36 - .05 * k, (.05 * k, 0), ((-.24, -.12, .36 + .10 * k), (.24, -.14, .36 + .10 * k)), .14, pw=3.)
        cam((lerp(1.3, .55, ease(u)), lerp(-1.6, -1.25, u), lerp(1.35, 1.50, u)), (lerp(-.05, -.12, u), .35, lerp(1.10, 1.16, u)), 24, roll=lerp(-.07, .06, u))
        return {}
    return anim


def s_cousin(S, T):
    """A garden in Texas about fifty years ago: we fly over the fence into evening gold; Ziad sits on the lawn with crossed legs beside a yellow pillow that breathes and shows it like a cousin."""
    garden(pole=(5.6, 5.6))
    z = Y.ziad((0, 0, 0), 0)
    F = fuligo((.62, 1.5, 0))
    Y.leaves(160, ((-4, 4), (-1.5, 4.5)), .02, 3)
    A.key(1.2, (0, 1.4, .8))

    def anim(t, lt, u):
        z.location, z.rotation_euler = (-.42, 1.55, 0), (0, 0, .25)
        s = math.sin(lt * 2.2)
        a = ease(seg(u, .12, .26))
        zi(T, t, z, (lerp(.24, .52, a), -.34, lerp(.98, 1.02, a) + .03 * s, .3, -.6), (-.28, -.22, 1.05 + .03 * s, .1, .3), 1, yaw=.25 * math.sin(lt * .9), pitch=.10, brows=.7, blink=lt - 2.1)
        F.set(t, .46, .36 + .02 * math.sin(lt * 2), (0, 0), None, .20, vein=.16)
        k = ease(seg(u, 0, .7))
        cam((lerp(3.6, .5, k), lerp(-3.8, -1.9, k), lerp(3.4, 1.15, k)), (lerp(.6, .05, k), lerp(4.0, 1.6, k), lerp(.9, .88, k)), lerp(20, 23, k), roll=lerp(.09, -.04, u))
        return {}
    return anim


def s_stole(S, T):
    """What did it steal? Between two boards of the fence a giant eye behind a lens; the lens lifts and Burghi's whole head rises above the fence with a raised brow."""
    garden(house=False, fy=1.0)
    b = Y.burghi()
    LN = K.empty("ln", (0, 0, 0))
    K.prim("torus", "ln", Y.GOLD(), LN, rot=(PI / 2, 0, 0), major_radius=.15, minor_radius=.014, major_segments=60)
    K.prim("cylinder", "ln", K.pbr("y_gl", (.80, .92, .70), .02, coat=1., alpha=.10), LN, rot=(PI / 2, 0, 0), radius=.15, depth=.008, vertices=60)
    K.tube("ln", [(0, 0, -.16), (0, 0, -.28), (0, 0, -.40)], .018, Y.WALN(), LN)
    F = fuligo((-.75, .1, 0), 9)
    A.key(1.2, (0, 1.2, 1.2))

    def anim(t, lt, u):
        k = ease(seg(u, .10, .45))
        s = math.sin(lt * 5)
        bu(T, t, lt, b, .05, 1.42, .06 * s, z=lerp(-.55, .20, k), look=(-.35, -.55), wide=.5 + .5 * k, brow=lerp(-.8, 1, k), tilt=.14 * k + .03 * s, arms=(1.0, 2.1), blink=lt - 1.3)
        bpy.context.view_layer.update()
        h = bpy.data.objects["b_hand.1"].matrix_world.translation
        LN.location, LN.rotation_euler = h + Vector((-.02, -.05, .34)), (.1, .1 * s, .2)
        F.set(t, .34, .27, (0, 0), None, .22, vein=.16)
        cam((lerp(-.8, .45, ease(u)), lerp(-1.6, -1.35, u), lerp(1.0, 1.45, u)), (.0, 1.3, lerp(1.05, 1.32, u)), 24, roll=lerp(-.06, .07, u))
        return {}
    return anim


def s_grew(S, T):
    """Nothing. It only grew. The sun runs over the lawn, the pillow swells from bun to bed; along the fence the heads of the neighbours come up one after the other, hats first, eyes wide."""
    garden(fy=3.4)
    F = fuligo((0, 1.2, 0))
    N = [A.Man((x, 3.75, 0), 0, c, sk, h, b_, s=s) for x, c, sk, h, b_, s in ((-1.55, (.05, .22, .15), (.40, .19, .09), "bowler", (.12, .05, .02), 1.05), (-.55, (.46, .22, .05), (.60, .32, .17), "scarf", None, .98), (.50, (.50, .40, .16), (.30, .13, .06), None, None, 1.0), (1.55, (.08, .28, .22), (.55, .29, .15), "cap", (.30, .22, .13), 1.02))]
    A.key(1.2, (0, 2, .9))

    def anim(t, lt, u):
        k = ease(seg(u, 0, .85))
        F.set(t, lerp(.13, .84, k), lerp(.12, .52, k), (0, 0), None, .20, vein=.13)
        for i, m in enumerate(N):
            a = ease(seg(u, .38 + .10 * i, .52 + .10 * i))
            m.E.location.z = lerp(-1.0, -.02, a) + .02 * math.sin(lt * 9 + i)
            m.look((-m.E.location.x) * .4, -.5, 1.25, .8 * a)
            for s_ in (-1, 1):
                m.arm(s_, (s_ * .24, -.33, 1.08))
        cam((lerp(-1.6, .9, ease(u)), lerp(-2.0, -2.5, u), lerp(.60, 1.5, u)), (0, lerp(1.2, 2.4, u), lerp(.30, .86, u)), 23, roll=lerp(-.07, .05, u))
        return {}
    return anim


def s_think(S, T):
    """What did they think? Burghi pops up among the neighbours as one of them, with a saucepan on his head over the cap; all turn to him and tremble."""
    garden(house=False, fy=1.0)
    b = Y.burghi()
    PN = K.empty("pn", (0, -.01, .02), bpy.data.objects["phat"])
    V.lathe("pn", [(.19, .03), (.20, .03), (.205, .20), (.20, .235), (0, .24)], Y.STEEL(), PN, n=60)
    K.tube("pn", [(.19, 0, .12), (.36, .02, .13), (.52, .03, .16)], .018, Y.WALN(), PN)
    N = [A.Man((x, 1.45, 0), 0, c, sk, h, b_, s=.98) for x, c, sk, h, b_ in ((-.80, (.46, .22, .05), (.60, .32, .17), "scarf", None), (.82, (.05, .22, .15), (.40, .19, .09), "bowler", (.12, .05, .02)))]
    A.key(1.25, (0, 1.2, 1.3))

    def anim(t, lt, u):
        s = math.sin(lt * 20) * .010
        k = ease(seg(u, .0, .22))
        bu(T, t, lt, b, .0, 1.42, .35 * math.sin(lt * 3), z=lerp(-.7, .10, k), look=(.8 * math.sin(lt * 3), -.05), wide=1, brow=1, nod=.03, arms=(1.75, 1.75), blink=9)
        for i, m in enumerate(N):
            sd = 1 if i == 0 else -1
            m.E.location.x = (-.80 if i == 0 else .82) + s
            m.H.rotation_euler.z = sd * .7 * ease(seg(u, .2, .4))
            m.look(sd * .5, .0, 1.3, .7)
            m.arm(-1, (-.10, -.24, 1.34 + s)), m.arm(1, (.10, -.24, 1.34 + s))
        cam((lerp(.6, -.45, ease(u)), lerp(-1.5, -1.3, u), lerp(1.25, 1.45, u)), (.02, 1.4, lerp(1.30, 1.34, u)), 24, roll=lerp(.07, -.06, u))
        return {}
    return anim


def s_invade(S, T):
    """It had come to invade the Earth! Their picture of it: a red-gold sky, the yellow thing as tall as the telephone pole, over tiny houses; round toy saucers made of pie dishes hang on strings; Ziad holds the strings and grins."""
    garden("dawn21", pole=(1.6, 3.2), fy=3.9)
    F = fuligo((-.1, 3.0, 0), 4)
    U = []
    for i, (x, y, zz) in enumerate(((-1.7, 1.6, 2.35), (.55, 1.5, 2.6), (2.0, 2.0, 2.15))):
        E = K.empty("uf", (x, y, zz))
        V.lathe("uf", [(0, -.03), (.20, -.03), (.34, .05), (.36, .055), (.22, .09), (0, .10)], Y.STEEL(), E, n=70)
        K.prim("uv_sphere", "uf", Y.AMB(), E, loc=(0, 0, .09), scale=(.13, .13, .10), segments=30, ring_count=18)
        for j in range(9):
            K.prim("uv_sphere", "uf", Y.SAFF(), E, loc=(.29 * math.cos(j * .698), .29 * math.sin(j * .698), .035), radius=.022, segments=14, ring_count=10)
        K.tube("uf", [(0, 0, .18), (0, 0, 1.5), (0, 0, 3.5)], .004, A.CREAM(), E)
        U.append((E, x, zz))
    z = Y.ziad((0, 0, 0), 0)
    A.key(1.5, (0, 1.8, 1.2))
    q = K.light("AREA", (.4, -.8, .2), 120, (1, .66, .20), 1.2, (0, 3, 2.))
    q.visible_glossy = False

    def anim(t, lt, u):
        k = ease(seg(u, 0, .6))
        F.set(t, lerp(.75, 1.0, k), lerp(1.2, 3.0, k), (.15 * math.sin(lt * 1.5), 0), ((-1.5, -.7, lerp(1.4, 2.7, k) + .1 * math.sin(lt * 3)), (1.35, -.7, lerp(1.4, 2.5, k) - .1 * math.sin(lt * 3))), .12, pw=3.2)
        for i, (E, x, zz) in enumerate(U):
            E.location.x, E.location.z = x + .12 * math.sin(lt * 1.8 + i * 2), zz + .06 * math.sin(lt * 2.6 + i)
            E.rotation_euler = (.12 * math.sin(lt * 2 + i), .15 * math.cos(lt * 1.8 + i), lt * 2)
        z.location, z.rotation_euler = (-1.05, .85, 0), (0, 0, .25)
        s = math.sin(lt * 3)
        zi(T, t, z, (.34, -.28, 1.42 + .06 * s, -1.3, .8), (-.34, -.28, 1.42 - .06 * s, -1.3, .8), ease(seg(u, 0, .12)), yaw=.15 * s, pitch=-.05, brows=1, blink=lt - 1.7)
        cam((lerp(1.1, -.5, ease(u)), lerp(-2.8, -2.3, u), lerp(.45, .75, u)), (lerp(.1, -.1, u), 1.8, lerp(1.30, 1.55, u)), 21, roll=lerp(-.10, .06, u))
        return {}
    return anim


def s_truck(S, T):
    """A siren: the old fire engine shoots over the hill, hops, brakes in front of our lens; its lamp sweeps amber."""
    garden(house=True, fy=7.4)
    E, L_, WH = truck((0, 0, 0))
    A.key(1.2, (0, 2, .9))
    n = 90
    q = np.random.default_rng(4).random((n, 4))
    DU = W.Dots(n, (.62, .44, .20), .02, "du")

    def anim(t, lt, u):
        k = 1 - (1 - seg(u, 0, .80)) ** 2.2
        x = lerp(9.5, .55, k)
        hop = .22 * abs(math.sin(PI * 3 * seg(u, .05, .65))) * (1 - seg(u, .3, .75))
        br = math.sin(PI * seg(u, .68, .95))
        E.location, E.rotation_euler = (x, 2.6, hop), (0, .05 * math.sin(lt * 14) * (1 - k) - .07 * br, .22)
        L_.rotation_euler.z = lt * 9
        for w_ in WH:
            w_.rotation_euler.y = -x / .34
        f = (q[:, 0] + lt * 1.4) % 1
        DU.set(np.stack([x + 1.8 + f * 2.2, 2.6 + (q[:, 1] - .5) * 1.8, .1 + f * (.3 + .8 * q[:, 2])], -1), (.03 + .08 * f) * (1 - f) * (1.1 - .6 * k))
        cam((lerp(-1.5, -2.5, ease(u)), lerp(-1.9, -1.2, u), lerp(.40, .85, u)), (lerp(.9, -.1, ease(u)), 2.5, lerp(.95, .85, u)), 23, roll=lerp(.12, -.05, ease(u)))
        return {}
    return anim


def s_spray(S, T):
    """The firemen have come! Spray it! Burghi, a bucket as helmet, commands with his arm; two firemen hold the bucking hose; the jet draws a bow over the lawn onto the yellow pillow."""
    garden(fy=5.4)
    b = Y.burghi()
    M1, M2 = fireman((-1.15, 1.9, 0), 1.35), fireman((-1.85, 2.15, 0), 1.35, 1.05)
    HO = K.tube("hs", [(0, 0, 0)] * 6, .045, mat("y_hs", (.62, .50, .26), .8, bump=.4, bscale=50))
    NZ = K.prim("cone", "hs", Y.GOLD(), None, radius1=.055, radius2=.030, depth=.24, vertices=40)
    J_ = Jetw()
    F = fuligo((1.75, 2.0, 0), 8)
    A.key(1.2, (0, 1.6, 1.))

    def anim(t, lt, u):
        w_ = math.sin(lt * 13)
        s = math.sin(lt * 6)
        a = Vector((-.72, 1.72, 1.00 + .05 * w_))
        A.pts(HO, [(-4.2, 3.2, .05), (-3.0, 2.7, .10 + .05 * w_), (-2.2, 2.0, .72 - .06 * w_), (-1.55, 1.78, .98 + .06 * w_), (-1.15, 1.74, 1.00 - .02 * w_), tuple(a)])
        NZ.location, NZ.rotation_euler = a + Vector((.08, 0, .02)), (0, PI / 2 - .15 - .1 * w_, 0)
        for m, x in ((M1, -1.15), (M2, -1.85)):
            m.E.location.x = x + .015 * w_
            i = m.E.matrix_basis.inverted()
            for s_, dx in ((-1, -.10), (1, .14)):
                p = i @ Vector((x + dx + .08, 1.80 + (.08 if m is M2 else 0), .95))
                m.arm(s_, tuple(p))
            m.look(.2, 0, 1.1, .6)
        r = .60 + .05 * math.sin(lt * 5) + .10 * u
        F.set(t, r, .42 + .05 * abs(s), (0, 0), None, .20, vein=.14)
        J_.set(t, a + Vector((.2, 0, .03)), (1.70, 1.9, .42), .42 + .05 * w_)
        bu(T, t, lt, b, .30, .95, .55 + .15 * s, z=.05 * abs(s), look=(.5, -.1), wide=.7, brow=-.8, tilt=.08 * s, arms=(.9, 1.9 + .4 * s), blink=lt - 1.2)
        cam((lerp(1.4, -.3, ease(u)), lerp(-2.6, -2.3, u), lerp(1.2, 1.0, u)), (lerp(.0, .2, u), 1.8, lerp(.90, .85, u)), 21, roll=lerp(-.07, .06, u))
        return {}
    return anim


def s_shower(S, T):
    """And it loves water. Close: drops rain on the yellow back, it stretches both fingers up, sways, turns under the shower like in a bath; it swells; bubbles."""
    garden(house=False, fy=4.6)
    F = fuligo((0, 1.4, 0), 8)
    J_ = Jetw(700)
    FZ = Y.Fizz(9, 3)
    z = Y.ziad((0, 0, 0), 0)
    UM = K.empty("um", (0, 0, 0))
    V.lathe("um", [(.62, .0), (.60, .07), (.45, .19), (.22, .27), (0, .30)], Y.GREEN(), UM, n=8)
    K.tube("um", [(0, 0, -.72), (0, 0, -.3), (0, 0, .33)], .012, Y.WALN(), UM)
    A.key(1.25, (0, 1.4, .6))

    def anim(t, lt, u):
        s = math.sin(lt * 3.4)
        F.set(t, lerp(.44, .62, u), lerp(.38, .55, u), (.10 * s, 0), ((-.36 + .10 * s, -.20, .92 + .06 * s), (.36 + .10 * s, -.20, .92 - .06 * s)), .16, vein=.10, pw=3.)
        J_.set(t, (-3.4, .9, 1.9), (0, 1.25, lerp(.42, .55, u)), .45 + .03 * math.sin(lt * 13))
        for i in range(1):
            FZ.set(t, T.w(7) + .5 + 1.1 * math.floor(max(0, lt - .5) / 1.1), (.10, 1.15, lerp(.40, .52, u)), .09)
        z.location, z.rotation_euler = (1.05, 2.0, 0), (0, 0, -.35)
        zi(T, t, z, (.22, -.26, 1.00, .1, .3), (-.24, -.34, 1.12, -1.2, .9), 1, yaw=-.25, pitch=.16, brows=.6, blink=lt - 1.4)
        bpy.context.view_layer.update()
        A.grip(z, z.matrix_basis @ Vector((-.24, -.34, 1.12)), -1.2, .9)
        UM.location, UM.rotation_euler = z.matrix_basis @ Vector((-.22, -.32, 1.82)), (0, -.25, .3)
        cam((lerp(-.9, .5, ease(u)), lerp(-.9, -.7, u), lerp(.65, .95, u)), (lerp(.05, .28, u), 1.5, lerp(.55, .80, u)), 23, roll=lerp(.07, -.05, u))
        return {}
    return anim


def s_watered(S, T):
    """You have watered it! The camera pulls back: the pillow fills the garden; Burghi, soaked, stands on top of it and wags a finger down at two firemen whose hose now only drips."""
    garden(fy=5.4)
    F = fuligo((.35, 2.6, 0), 8)
    b = Y.burghi()
    M1, M2 = fireman((-1.75, 1.7, 0), 1.0), fireman((-2.45, 2.1, 0), 1.0, 1.05)
    NZ = K.prim("cone", "hs", Y.GOLD(), None, radius1=.055, radius2=.030, depth=.24, vertices=40)
    HO = K.tube("hs", [(-4.6, 3.0, .05), (-3.2, 1.9, .05), (-2.3, 1.3, .30), (-1.55, 1.36, .72)], .045, mat("y_hs", (.62, .50, .26), .8, bump=.4, bscale=50))
    DR = [K.prim("uv_sphere", "dr", K.pbr("y_wa", (.55, .80, .66), .05, coat=1., alpha=.45), None, scale=(.018, .018, .028), segments=16, ring_count=10) for _ in range(9)]
    A.key(1.25, (0, 2, 1.1))

    def anim(t, lt, u):
        s = math.sin(lt * 7)
        hh = 1.0 + .02 * math.sin(lt * 3)
        F.set(t, 1.45, hh, (0, 0), None, .10, vein=.07, pw=3.4)
        bu(T, t, lt, b, .15, 2.35, -.55, z=hh * .93 + .02 * abs(s), look=(-.6, -.5), wide=.7, brow=-1, tilt=-.10 + .04 * s, nod=.12, arms=(1.45 + .35 * s, .6), blink=lt - 1.5)
        bpy.context.view_layer.update()
        c = bpy.data.objects["b_body"].matrix_world.translation if "b_body" in bpy.data.objects else Vector((.15, 2.35, hh + .6))
        for i, o in enumerate(DR):
            f = (lt * 1.3 + i * .37) % 1
            if i < 7:
                a = i * .9
                o.location = c + Vector((.26 * math.cos(a), -.26 * abs(math.sin(a)), -.10 - .55 * f * f))
            else:
                o.location = (-1.42, 1.34, .74 - .70 * f * f)
        NZ.location, NZ.rotation_euler = (-1.46, 1.36, .76), (0, PI / 2 + .6, 0)
        for m in (M1, M2):
            i = m.E.matrix_basis.inverted()
            m.H.rotation_euler.x = -.25
            m.look(.4, .8, 1.2, .2)
        i = M1.E.matrix_basis.inverted()
        M1.arm(-1, tuple(i @ Vector((-1.66, 1.38, .74)))), M1.arm(1, tuple(i @ Vector((-1.52, 1.40, .78))))
        M2.arm(1, (.16, -.10, 1.62)), M2.arm(-1, (-.30, -.06, .80))
        k = ease(u)
        cam((lerp(-.6, -1.0, k), lerp(-1.0, -3.0, k), lerp(1.6, 1.35, k)), (lerp(.05, -.45, k), 2.2, lerp(1.75, 1.12, k)), 22, roll=lerp(.06, -.05, u))
        return {}
    return anim


def s_science(S, T):
    """Then the scientists came: two with glasses and a small case; one listens to the pillow with a stethoscope, the other shakes a yellow finger; Ziad between them calms the garden."""
    garden(fy=5.0)
    F = fuligo((.10, 1.55, 0), 8)
    a1 = A.Man((-.98, 1.45, 0), 1.0, (.74, .66, .44), (.34, .16, .08), None, (.40, .34, .24), True)
    a2 = A.Man((1.15, 1.50, 0), -1.0, (.74, .66, .44), (.58, .31, .17), "scarf", None, True)
    ST = K.tube("st", [(0, 0, 0)] * 5, .009, Y.INK())
    SD = K.prim("cylinder", "st", Y.STEEL(), None, radius=.045, depth=.02, vertices=40, bevel=.006)
    z = Y.ziad((0, 0, 0), 0)
    A.key(1.25, (0, 1.6, 1.))

    def anim(t, lt, u):
        s = math.sin(lt * 6)
        sh = .06 * s * seg(u, .25, .35)
        F.set(t, .60, .52, (0, 0), [(.62, -.18, .86 + sh)], .16, vein=.10, pw=3.)
        i = a1.E.matrix_basis.inverted()
        p = Vector((-.38, 1.22, .56 + .02 * math.sin(lt * 2)))
        a1.arm(1, tuple(i @ (p + Vector((-.05, -.02, .04))))), a1.arm(-1, (-.12, -.22, 1.38))
        a1.H.rotation_euler = (.22, 0, .1)
        a1.look(.3, -.6, 1 if (lt % 2.6) > .12 else .1)
        SD.location, SD.rotation_euler = p, (0, -.9, 0)
        h = a1.H.matrix_world.translation if False else a1.E.matrix_basis @ Vector((0, -.10, 1.44))
        A.pts(ST, [tuple(p), tuple(p + Vector((-.10, -.10, -.02))), tuple(h.lerp(p, .5) + Vector((0, -.10, -.20))), tuple(h + Vector((.04, -.10, -.10))), tuple(h)])
        i = a2.E.matrix_basis.inverted()
        a2.arm(-1, tuple(i @ Vector((.74, 1.36, .86 + sh)))), a2.arm(1, (.28, -.10, .84))
        a2.look(-.3, -.4, 1 if (lt % 3.1) > .12 else .1, .3 + .2 * s)
        z.location, z.rotation_euler = (.12, 2.45, 0), (0, 0, 0)
        g = math.sin(lt * 2.2)
        zi(T, t, z, (.42, -.36, 1.18 + .06 * g, -.6, -.2), (-.42, -.36, 1.18 + .06 * g, -.6, -.2), 1, yaw=.25 * math.sin(lt), pitch=.04, brows=.4, blink=lt - 2.)
        cam((lerp(-.9, .7, ease(u)), lerp(-1.9, -1.6, u), lerp(1.05, 1.25, u)), (.08, 1.7, lerp(.98, 1.02, u)), 21, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_family(S, T):
    """A respectable family! A wall with gilt frames: great-grandfather with a bow, aunt with a hat, the Texas cousin as big as a sofa: all yellow drops without a face; Burghi dusts them and bows."""
    Y.office(clock=None, map_=False, window=False, desk=False, tgt=(0, 1.6, 1.4))
    b = Y.burghi()
    FR = [(-1.25, 2.10, .36, .46, 2), (-.42, 2.28, .30, .38, 3), (.62, 2.18, .60, .44, 8), (1.62, 2.06, .30, .40, 6)]
    BL = []
    for i, (x, zz, w_, h, sd) in enumerate(FR):
        E = K.empty("fr", (x, 2.92, zz))
        n = 60
        K.tube("fr", [(w_ * math.cos(a), 0, h * math.sin(a)) for a in np.linspace(0, 2 * PI, 25)], .034, Y.GOLD(), E)
        K.prim("cylinder", "fr", mat("y_fb%d" % (i % 2), (.030, .14, .10) if i % 2 else (.20, .070, .025), .9), E, loc=(0, .05, 0), rot=(PI / 2, 0, 0), scale=(w_, h, 1), radius=1, depth=.02, vertices=80)
        B = Y.Blob((0, -.03, -h * .62), E, i == 0, sd, 0)
        BL.append((B, w_ * .55, h * (.95 if i != 2 else .72)))
        if i == 1:
            V.lathe("fr", [(.20, 0), (.205, .008), (.11, .012), (.11, .10), (0, .12)], Y.RUST(), E, n=50).location = (0, -.03, .10)
        if i == 3:
            K.prim("torus", "fr", Y.GOLD(), E, loc=(.03, -.14, .02), rot=(PI / 2, 0, 0), major_radius=.055, minor_radius=.006, major_segments=40)
    DS = K.empty("ds", (0, 0, 0))
    K.tube("ds", [(0, 0, 0), (0, 0, .12), (0, 0, .24)], .010, Y.WALN(), DS)
    q = random.Random(2)
    for i in range(46):
        a, c = q.uniform(0, 6.28), q.uniform(.3, 1.2)
        r = q.uniform(.10, .15)
        K.tube("ds", [(0, 0, .25), (r * .5 * math.sin(c) * math.cos(a), r * .5 * math.sin(c) * math.sin(a), .25 + r * .7), (r * math.sin(c) * math.cos(a), r * math.sin(c) * math.sin(a), .25 + r * math.cos(c))], .009, Y.SAFF(), DS, [.6, 1, .2])

    def anim(t, lt, u):
        for i, (B, r, h) in enumerate(BL):
            B.set(t + i, r, h, (.02 * math.sin(lt * 2 + i), 0), None, .08, vein=.05 if i != 2 else .13, pw=3.)
        s = math.sin(lt * 9)
        k = ease(seg(u, .55, .72))
        bu(T, t, lt, b, lerp(-2.15, -1.95, u), 1.95, lerp(-.2, .55, k), z=.42, look=(.6 * (1 - k), .3 * (1 - k)), wide=.2, brow=.8, nod=.30 * math.sin(PI * seg(u, .72, 1)), tilt=.05 * s * (1 - k), arms=(.8, 1.75 + .18 * s * (1 - k)), blink=lt - 1.)
        bpy.context.view_layer.update()
        DS.location, DS.rotation_euler = bpy.data.objects["b_hand.1"].matrix_world.translation, (.3, .5 + .25 * s, 0)
        cam((lerp(-1.4, .6, ease(u)), lerp(-1.0, -.7, u), lerp(1.75, 1.7, u)), (lerp(-.75, .05, ease(u)), 2.4, lerp(1.80, 1.92, u)), 22, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_quiet(S, T):
    """All they want is wet leaves... and some quiet. The forest floor at night, a small lantern; Ziad lays a big wet leaf over the yellow one like a blanket, then a finger to his lips."""
    A.air("wood21", 1.)
    A.ground((50, 50), 12, .05, 3, mat("y_so", (.050, .040, .018), .95, bump=.8, bscale=18))
    Y.leaves(620, ((-3.5, 3.5), (-1.0, 5)), .01, 5)
    q = random.Random(3)
    for i in range(15):
        x, y = q.choice((-1, 1)) * q.uniform(1.3, 6), q.uniform(3.2, 9)
        K.prim("cylinder", "tr", mat("y_bk", (.075, .050, .022), .95, bump=1., bscale=9), None, loc=(x, y, 3), rot=(q.uniform(-.05, .05), q.uniform(-.05, .05), 0), radius=q.uniform(.16, .34), depth=6.4, vertices=34)
    B = Y.Blob((.32, .85, .02), None, False, 5, 2)
    z = Y.ziad((0, 0, 0), 0)
    LF = K.empty("lf", (0, 0, 0))
    v = [(0, -.02, 0)] + [(.34 * math.cos(a) * (1 + .16 * math.cos(5 * a)), .27 * math.sin(a) * (1 + .16 * math.cos(5 * a)), -.10 * abs(math.cos(a)) ** 2) for a in np.linspace(0, 2 * PI, 60, endpoint=False)]
    o = K.mesh("lf", v, [(0, 1 + k, 1 + (k + 1) % 60) for k in range(60)], K.pbr("y_wl", (.42, .13, .02), .18, coat=.8), LF)
    o.modifiers.new("s", "SOLIDIFY").thickness = .008
    for k in range(5):
        a = k * 2 * PI / 5
        K.tube("lf", [(0, 0, .008), (.18 * math.cos(a), .14 * math.sin(a), -.018), (.36 * math.cos(a), .28 * math.sin(a), -.09 * abs(math.cos(a)) ** 2 + .004)], .006, Y.SAFF(), LF, [1, .8, .2])
    LT = K.empty("lt", (-.75, .55, .0))
    K.prim("cylinder", "lt", Y.GREEN(), LT, loc=(0, 0, .03), radius=.10, depth=.05, vertices=40)
    K.prim("uv_sphere", "lt", Y.AMB(), LT, loc=(0, 0, .15), scale=(.065, .065, .09), segments=26, ring_count=16)
    K.prim("cylinder", "lt", Y.GREEN(), LT, loc=(0, 0, .27), radius=.08, depth=.03, vertices=40)
    K.light("POINT", (-.72, .35, .42), 26, (1, .66, .26), .10)
    A.key(1.2, (0, 1., .7))

    def anim(t, lt, u):
        k = ease(seg(u, .10, .45))
        h = ease(seg(u, .55, .70))
        z.location, z.rotation_euler = (-.10, 1.65, 0), (0, 0, .12)
        s = math.sin(lt * 2)
        zi(T, t, z, (.30, -.38, lerp(1.16, .84, k), .2, .5), (lerp(-.16, -.05, h), lerp(-.38, -.26, h), lerp(lerp(1.16, .86, k), 1.44, h), lerp(.2, -1.3, h), .9), 1, yaw=.05, pitch=lerp(.25, .02, h), brows=.4, blink=lt - 1.7)
        a = z.matrix_basis @ Vector((.10, -.50, 1.16))
        LF.location = a.lerp(Vector((.32, .84, .36)), k)
        LF.rotation_euler = (.3 * (1 - k), .1 * s * (1 - k), .4)
        B.set(t, .34, .28 + .015 * math.sin(lt * 1.8), (0, 0), ((-.33, -.20, .16), (.33, -.20, .16)), .16, pw=3.)
        cam((lerp(.9, -.1, ease(u)), lerp(-1.4, -1.15, u), lerp(.70, 1.1, u)), (lerp(.12, -.02, u), 1.1, lerp(.62, .95, u)), 23, roll=lerp(.06, -.05, u))
        return {}
    return anim


def s_hammock(S, T):
    """Me too. But without leaves! Burghi lies in a hammock between two trunks, cap over his eyes; a leaf lands on his face, another, then a whole heap; he shoots up."""
    A.air("wood21", 1.2)
    A.ground((50, 50), 12, .05, 3, mat("y_so", (.050, .040, .018), .95, bump=.8, bscale=18))
    Y.leaves(300, ((-3.5, 3.5), (-.6, 5)), .01, 7)
    for x in (-1.75, 1.75):
        K.prim("cylinder", "tr", mat("y_bk", (.075, .050, .022), .95, bump=1., bscale=9), None, loc=(x, 1.6, 3), radius=.24, depth=6.4, vertices=40)
    n, m_ = 41, 15
    v = []
    for i in range(n):
        x = -1.5 + 3. * i / (n - 1)
        for j in range(m_):
            y = -.42 + .84 * j / (m_ - 1)
            w_ = 1 - .85 * abs(x / 1.5) ** 6
            v.append((x, 1.55 + y * w_, .62 + .26 * (x / 1.5) ** 2 + .55 * (y * w_) ** 2))
    o = K.mesh("hm", v, [(i * m_ + j, (i + 1) * m_ + j, (i + 1) * m_ + j + 1, i * m_ + j + 1) for i in range(n - 1) for j in range(m_ - 1)], mat("y_hm", (.50, .24, .05), .9, bump=.6, bscale=60), None)
    o.modifiers.new("s", "SOLIDIFY").thickness = .012
    for x in (-1, 1):
        for i in range(5):
            K.tube("hm", [(x * 1.5, 1.49 + .03 * i, .90), (x * 1.6, 1.55, .98), (x * 1.72, 1.55, 1.05)], .007, A.CREAM())
    b = Y.burghi()
    q = random.Random(6)
    LV = []
    for i in range(26):
        c = q.uniform(.07, .12)
        o = K.mesh("fl", [(-c, 0, 0), (-.3 * c, .55 * c, .012), (.4 * c, .5 * c, .01), (c, 0, 0), (.4 * c, -.5 * c, .01), (-.3 * c, -.55 * c, .012)], [(0, 1, 2, 3, 4, 5)], mat("y_lf%d" % (i % 3), ((.36, .13, .025), (.50, .24, .035), (.20, .10, .025))[i % 3], .7, sss=.2), None)
        o.modifiers.new("s", "SOLIDIFY").thickness = .004
        LV.append((o, q.uniform(-.40, .40), q.uniform(-.25, .20), q.uniform(0, 6)))
    K.light("POINT", (-.4, .1, 1.9), 60, (1, .70, .30), .2)
    A.key(1.3, (0, 1.4, 1.))

    def anim(t, lt, u):
        k = ease(seg(u, .60, .72))
        s = math.sin(lt * 1.6)
        bu(T, t, lt, b, .0, 1.45, .10 * s, z=lerp(.42, .60, k), look=(0, .1), wide=1. * k - .4 * (1 - k), brow=lerp(.2, -1, k), nod=lerp(-.35, .05, k), tilt=.06 * s + .06 * math.sin(lt * 22) * k, arms=(lerp(2.2, 1.6, k), lerp(2.2, 1.6, k)), blink=lt - .6 if u < .55 else 9)
        for i, (o, dx, dy, a) in enumerate(LV):
            t0 = .16 + .018 * i if i > 1 else .10 + .14 * i
            f = seg(u, t0, t0 + .28)
            z1 = .95 + .02 * i * .5 + (.35 if i < 2 else 0)
            fly = seg(u, .62 + .004 * i, 1.) if i % 3 else seg(u, .64, 1)
            o.location = (dx + .15 * math.sin(f * 7 + a) * (1 - f) + 2.4 * dx * fly, 1.12 + dy + .0 * f - .9 * fly * (.4 + .6 * abs(dy)), lerp(2.7, z1, f) + 1.0 * fly - 2.2 * fly * fly)
            o.rotation_euler = (a + (1 - f) * 5 + fly * 8, .4 * math.sin(a), a + fly * 5)
        cam((lerp(-1.1, .5, ease(u)), lerp(-1.4, -1.25, u), lerp(1.0, 1.35, u)), (0, 1.45, lerp(1.02, 1.12, u)), 23, roll=lerp(-.08 + .03 * s, .05, u))
        return {}
    return anim
