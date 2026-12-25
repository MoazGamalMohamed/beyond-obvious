"""FILM 22, scene 7: the best armour.

Lines: (a trumpet; the tournament) 0 B my armour... against his! | 1 Z yours: a pot and a lid | 2 B and the colander! Do not forget the colander | 3 Z and his: plates over plates of bone, growing in the skin itself | 4 B this is cheating! | 5 Z and over each a hard sheath, of the same stuff as your nails! | 6 B I have no nails |
7 Z and a spike on each shoulder, half a metre long | 8 B why? | 9 Z perhaps to scare rivals, and perhaps to please the ladies (the spoon touches a plate; every pan falls off) | 10 B I admit defeat. Does he sell my size? | 11 Z your size is sold in the pot shop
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
SOURCES = [(5, 5, "National Geographic"), (7, 7, "National Geographic"), (9, 9, "National Geographic")]


def shots(T):
    w, e = T.w, T.we
    return [dict(t0=0, f=live(s_arena)), dict(t0=w(1) - .3, f=live(s_yours)), dict(t0=w(2) - .3, f=live(s_colander)), dict(t0=w(3) - .3, f=live(s_grow)), dict(t0=w(4) - .3, f=live(s_cheat)), dict(t0=w(5) - .3, f=live(s_sheath)), dict(t0=w(6) - .3, f=live(s_nails)),
            dict(t0=w(7) - .3, f=live(s_spike)), dict(t0=w(8) - .3, f=live(s_why)), dict(t0=w(9) - .3, f=live(s_rivals)), dict(t0=e(9) + .1, f=live(s_strip)), dict(t0=w(10) - .3, f=live(s_defeat)), dict(t0=w(11) - .3, f=live(s_shop))]


def lists(seed=1, ferns=50):
    """The tournament ground in the green land: a ring of sand, ropes with small cloth flags between tree ferns, lizards on a log as the crowd."""
    h, F = Y.land(ferns=ferns, trees=9, seed=20 + seed, clear=2.5, y=(3.4, 15), near=False, amp=.015)
    K.prim("cylinder", "ls", mat("ls_s", (.46, .31, .13), .95, bump=.8, bscale=14, col2=(.36, .23, .09), cscale=2), None, loc=(0, 1.6, .015), radius=3.1, depth=.05, vertices=90)
    FL = []
    cs = [(.50, .10, .015), (.60, .38, .05), (.07, .24, .12), (.72, .60, .34)]
    for j, (p, q_) in enumerate((((-4.4, 3.6, 2.9), (0.0, 5.2, 3.0)), ((0.0, 5.2, 3.0), (4.4, 3.6, 2.9)))):
        P = [Vector(p).lerp(Vector(q_), f) + Vector((0, 0, -.55 * math.sin(PI * f))) for f in np.linspace(0, 1, 25)]
        K.tube("ls", P, .014, Y.HORN())
        for i in range(1, 24, 2):
            e = K.empty("fl", P[i])
            a = math.atan2(q_[1] - p[1], q_[0] - p[0])
            e.rotation_euler.z = a
            K.mesh("fl", [(-.13, 0, 0), (.13, 0, 0), (0, 0, -.32)], [(0, 1, 2)], mat("fl%d" % (i // 2 % 4), cs[i // 2 % 4], .85), e, smooth=False)
            FL.append((e, i + 7 * j))
    for x, y in ((-4.4, 3.6), (0, 5.2), (4.4, 3.6)):
        K.tube("ls", [(x, y, 0), (x, y, 1.6), (x, y, 3.05)], .07, mat("ls_w", (.26, .14, .055), .9, bump=1., bscale=12))
    LG = mat("ls_l", (.24, .13, .055), .95, bump=1.2, bscale=9, col2=(.10, .15, .04), cscale=3)
    K.tube("ls", [(-3.1, 4.2, .35), (-1.7, 4.7, .38), (-.4, 4.6, .33)], .30, LG)
    LZ = []
    for i in range(5):
        e = K.empty("lz", (-2.85 + .55 * i, 4.35 + .2 * math.sin(i * .9), .66))
        m = mat("lz%d" % (i % 3), ((.26, .36, .05), (.52, .26, .04), (.10, .28, .16))[i % 3], .5, coat=.5)
        K.tube("lz", [(0, .30, -.15), (0, .16, -.02), (0, 0, .06), (0, -.06, .20), (0, -.10, .30)], .062, m, e, [.2, .8, 1.3, 1., .9])
        H = K.empty("lh", (0, -.12, .33), e)
        K.prim("uv_sphere", "lz", m, H, loc=(0, -.05, 0), scale=(.075, .12, .062), segments=30, ring_count=20)
        for q in (-1, 1):
            K.prim("uv_sphere", "lz", Y.CREAM(), H, loc=(q * .055, -.05, .040), radius=.027, segments=18, ring_count=12)
            K.prim("uv_sphere", "lz", Y.INK(), H, loc=(q * .068, -.066, .042), radius=.015, segments=14, ring_count=10)
        LZ.append((e, H, i))

    def tick(t, yaw=0., jump=.3):
        F.set(t)
        for e, i in FL:
            e.rotation_euler.x = .35 * math.sin(t * 2.6 + i)
        for e, H, i in LZ:
            e.location.z = .66 + .10 * jump * abs(math.sin(t * 5 + i))
            H.rotation_euler.z = yaw + .4 * math.sin(t * 1.4 + i)
    return tick


def s_arena(S, T):
    """A trumpet of a shell; cloth flags; lizards on a log. In the ring: left the knight, right the copper giant, who only looks for something to eat. My armour... against his!"""
    tick = lists(1)
    N = Y.Nodo((1.15, 2.35, .04), -1.05)
    b = Y.burghi()
    LI, SP = Y.lid(), Y.spoon()
    A.key(1.3, (0, 1, 1.))

    def anim(t, lt, u):
        tick(t, .3, .9)
        N.set(t, look=(-.25 + .2 * math.sin(lt), .20), jaw=Y.chew(t), lid=.28)
        s = math.sin(lt * 5)
        k = seg(u, .45, .60)
        bu(T, t, lt, b, -1.35, .75, lerp(.75, .15, k), z=.05 * abs(s), look=(lerp(.4, .0, k), .2), wide=.4, brow=-.6, tilt=.05 * s, arms=(1.3, lerp(1.6, 2.75, k)), blink=lt - 2.)
        Y.arm(b, LI, SP, tip=.1 * s)
        cam((lerp(-3.4, .4, ease(u)), lerp(-3.2, -3.7, u), lerp(2.9, 1.2, ease(u))), (lerp(-.6, .05, u), 1.8, lerp(.85, 1.05, u)), 20, roll=lerp(-.08, .04, u))
        return {}
    return anim


def s_yours(S, T):
    """Yours: a pot and a lid. Ziad as judge with a slate: he draws only two small strokes; he knocks on the pot; bong."""
    tick = lists(2)
    z, b = Y.ziad((0, 0, 0), 0), Y.burghi()
    LI, SP = Y.lid(), Y.spoon()
    PT = bpy.data.objects["kpot"]
    A.key(1.3, (0, .4, 1.2))

    def anim(t, lt, u):
        tick(t)
        kn = abs(math.sin(lt * 8)) * seg(u, .3, .34) * (1 - seg(u, .55, .6))
        g = math.sin(lt * 2)
        z.location, z.rotation_euler = (-.58, .62, 0), (0, 0, .70)
        k = ease(seg(u, .62, .75))
        zi(T, t, z, (lerp(.42, .40, k), lerp(-.44, -.50, k), lerp(1.36 + .05 * kn, .98, k), -.3, .6), (-.25, -.28, 1.06 + .02 * g, .3, .3), 1, yaw=.25, pitch=.16, brows=.6, blink=lt - 1.5)
        bu(T, t, lt, b, .28, .35, -.15, look=(-.4, .5 - .8 * k), wide=.4, brow=lerp(-.5, .3, k), tilt=.015 * math.sin(lt * 40) * kn, arms=(1.35, .9), blink=lt - .8)
        PT.rotation_euler = (-.08, .07 + .03 * math.sin(lt * 40) * kn, 0)
        Y.arm(b, LI, SP, tip=-.2)
        cam((lerp(.8, -.45, ease(u)), lerp(-1.9, -1.6, u), lerp(1.5, 1.3, u)), (lerp(.0, .05, u), .4, lerp(1.12, 1.05, u)), 25, roll=lerp(.05, -.05, u))
        return {}
    return anim


def s_colander(S, T):
    """And the colander! He turns once round himself like a model on a stage; sunrays come through all its holes and dance as dots on the lizards."""
    tick = lists(3)
    b = Y.burghi()
    LI = Y.lid()
    K.light("SPOT", (0, -2.8, .5), 160, (1, .82, .48), .05, (0, .2, .7)).data.spot_size = .7
    n = 90
    D_ = W.Dots(n, (1, .78, .30), 2.4, "ry")
    r_ = np.random.default_rng(3).random((n, 3))
    A.key(1.2, (0, .3, 1.))

    def anim(t, lt, u):
        tick(t, .2, .6)
        a = 2 * PI * ease(seg(u, .10, .62))
        s = math.sin(lt * 5)
        bu(T, t, lt, b, 0, .2, a, z=.03 * abs(s), look=(0, .1), wide=.2, brow=.3, tilt=.09 * math.sin(a), arms=(1.0, 1.9), blink=lt - 2.)
        LI.location, LI.rotation_euler = (-.78, .1, .24), (.35, 0, .2)
        ga = 2.4 * r_[:, 0] - 1.2 + .5 * math.sin(a + lt)
        D_.set(np.column_stack([2.4 * np.sin(ga), 1.2 + 2.6 * np.cos(ga) * .8, .4 + 1.9 * r_[:, 1]]), .013 * (.5 + r_[:, 2]))
        cam((lerp(-.8, .5, ease(u)), lerp(-2.5, -2.0, u), lerp(.6, 1.0, u)), (0, .3, lerp(.95, 1.05, u)), 24, roll=lerp(-.07, .05, u))
        return {}
    return anim


def s_grow(S, T):
    """And his: plates over plates of bone, growing in the skin itself. Flight over the back like over hills; in the skin small discs rise, become plates, one row after the other, up to the shoulder; Ziad walks beside with his hand on them."""
    tick = lists(4)
    N = Y.Nodo((-.2, 1.9, .04), -PI / 2 + .1)
    z = Y.ziad((0, 0, 0), 0)
    ar = next(o for o in N.B.children if o.name.startswith("n22_armour"))
    n = len(ar.data.vertices)
    co = np.empty(n * 3, np.float32)
    ar.data.vertices.foreach_get("co", co)
    co = co.reshape(-1, 3)
    import collections
    E_ = np.empty(len(ar.data.edges) * 2, np.int64)
    ar.data.edges.foreach_get("vertices", E_)
    lab_ = np.arange(n)
    a_, b_ = E_.reshape(-1, 2).T
    for _ in range(400):
        m = np.minimum(lab_[a_], lab_[b_])
        o0 = lab_.copy()
        np.minimum.at(lab_, a_, m), np.minimum.at(lab_, b_, m)
        lab_ = lab_[lab_]
        if (o0 == lab_).all():
            break
    U, inv = np.unique(lab_, return_inverse=True)
    cnt = np.bincount(inv)
    cen = np.stack([np.bincount(inv, co[:, i]) / cnt for i in range(3)], 1)
    ctr = cen.copy()
    ctr[:, 2] = np.where(True, cen[:, 2] * .93 + .84 * .07, 0)
    ctr[:, 0] *= .93
    order = np.interp(cen[:, 1], (-1.5, 2.6), (.75, .0))
    A.key(1.2, (-.4, .9, 1.2))

    def anim(t, lt, u):
        tick(t)
        N.set(t, look=(-.2, .1), jaw=Y.chew(t), lid=.4)
        k = np.clip((seg(u, .12, .88) * 1.25 - order) / .22, 0, 1)
        k = (1 - (1 - k) ** 3)[inv][:, None]
        c = ctr[inv]
        ar.data.vertices.foreach_set("co", (c + (co - c) * (.02 + .98 * k)).astype(np.float32).ravel())
        ar.data.update()
        g = math.sin(lt * 2)
        x = lerp(1.35, -.75, ease(u))
        z.location, z.rotation_euler = (x, .45, 0), (0, 0, PI - .35)
        zi(T, t, z, (.30, -.19, .98, 1.05, .35), (-.20, -.52, 1.24 + .03 * g, .2, .6), 1, yaw=-.7, pitch=.16, brows=.8, blink=lt - 2.4)
        cam((lerp(2.7, -1.9, ease(u)), lerp(-1.6, -1.3, u), lerp(2.0, 1.75, u)), (lerp(1.0, -.6, ease(u)), 1.7, lerp(.98, 1.02, u)), 23, roll=lerp(.08, -.06, u))
        return {}
    return anim


def s_cheat(S, T):
    """This is cheating! Burghi hops with rage; at every hop a pan rings; a lizard holds its ears."""
    tick = lists(5)
    b = Y.burghi()
    N = Y.Nodo((1.6, 3.6, .04), -.9)
    PT = bpy.data.objects["kpot"]
    LI, SP = Y.lid(), Y.spoon()
    A.key(1.3, (0, .3, 1.))

    def anim(t, lt, u):
        tick(t, .2, .1)
        N.set(t, look=(-.4, .1), jaw=Y.chew(t))
        j = abs(math.sin(lt * 9))
        s = math.sin(lt * 9)
        bu(T, t, lt, b, -.15, .2, .12 * s, z=.15 * j, look=(.4, .2), wide=.3, brow=-1., tilt=.10 * s, arms=(1.8 + .5 * s, 1.8 - .5 * s), blink=lt - .9)
        PT.rotation_euler = (-.08 + .15 * j, .07 + .1 * s, 0)
        Y.arm(b, LI, SP, tip=.4 * s)
        cam((lerp(-.8, .3, ease(u)), lerp(-2.0, -1.8, u), lerp(.75, 1.1, u)), (.08, .3, lerp(1.0, 1.05, u)), 24, roll=lerp(-.10, .08, u))
        return {}
    return anim


def s_sheath(S, T):
    """And over each a hard sheath, of the same stuff as your nails! One plate, big as a table, cut open like a fruit: bone inside with pores, over it the shining horn; Ziad lays his own hand beside it, the nails shine in the same light."""
    lists(6)
    z = Y.ziad((0, 0, 0), 0)
    E = K.empty("pl", (.32, .10, .86))
    K.prim("cylinder", "pd", Y.WALN(), None, loc=(.32, .10, .42), radius=.36, depth=.84, vertices=60, bevel=.02)
    bn = mat("pl_b", (.66, .50, .28), .95, bump=1.6, bscale=60, col2=(.36, .22, .10), cscale=26)
    n, m = 70, 26

    def dome(R, H_, a0, a1):
        v = []
        for i in range(n):
            a = lerp(a0, a1, i / (n - 1))
            for j in range(m):
                f = j / (m - 1)
                r = R * math.cos(f * PI / 2) ** .8
                v.append((r * math.sin(a), r * math.cos(a) * .85, H_ * math.sin(f * PI / 2) ** 1.4))
        return v, [(i * m + j, (i + 1) * m + j, (i + 1) * m + j + 1, i * m + j + 1) for i in range(n - 1) for j in range(m - 1)]
    a0, a1 = -PI * .72, PI * .72
    K.mesh("pl", *dome(.31, .22, 0, 2 * PI), bn, E)
    SH = K.mesh("pl", *dome(.345, .27, a0, a1), _horn(), E)
    SH.modifiers.new("s", "SOLIDIFY").thickness = .028
    K.light("AREA", (1.6, -1.2, 2.0), 60, (1, .80, .46), .5, (.3, 0, 1.)).visible_glossy = True
    A.key(1.2, (0, .2, 1.2))

    def anim(t, lt, u):
        g = math.sin(lt * 2.2)
        k = ease(seg(u, .05, .35))
        SH.location = (0, 0, .30 * (1 - k))
        z.location, z.rotation_euler = (-.50, .22, 0), (0, 0, .55)
        q = ease(seg(u, .50, .66))
        zi(T, t, z, (lerp(.38, .46, q), lerp(-.38, -.46, q), lerp(1.42 - .10 * k, 1.18 + .01 * g, q), -.6, .2), (-.26, -.28, 1.05, .3, .3), 1, yaw=.25, pitch=.16, brows=.8, blink=lt - 2.4)
        E.rotation_euler.z = .25 * math.sin(lt * .8)
        cam((lerp(-.7, .55, ease(u)), lerp(-1.75, -1.25, u), lerp(1.55, 1.4, u)), (lerp(.05, .18, u), .05, lerp(1.10, 1.08, u)), 26, roll=lerp(-.05, .05, u))
        return {}
    return anim


def _horn():
    return mat("pl_h", (.34, .11, .022), .16, coat=1., bump=.25, bscale=22, col2=(.55, .28, .07), cscale=7)


def s_nails(S, T):
    """I have no nails. Burghi turns his claws before his eyes; one of them has a small ring with a painted nail glued on: it falls off."""
    tick = lists(7)
    b = Y.burghi()
    NL = K.prim("uv_sphere", "nl", mat("nl_m", (.52, .085, .012), .2, coat=1.), None, scale=(.018, .008, .026), segments=20, ring_count=12)
    A.key(1.4, (0, .2, 1.1))

    def anim(t, lt, u):
        tick(t)
        s = math.sin(lt * 3)
        bu(T, t, lt, b, 0, .2, .0, look=(.35 * s, -.35), wide=.4, brow=.7, tilt=.06 * s, nod=.08, arms=(1.75 + .1 * s, 1.75 - .1 * s), blink=lt - .8)
        bpy.context.view_layer.update()
        h = bpy.data.objects["b_hand.1"].matrix_world.translation
        k = seg(u, .55, .85)
        NL.location = h + Vector((.03, -.06, .06 - 1.0 * k * k))
        NL.rotation_euler = (6 * k, 3 * k, 0)
        cam((lerp(.55, -.35, ease(u)), lerp(-1.6, -1.35, u), lerp(1.3, 1.2, u)), (0, .2, lerp(1.02, 1.05, u)), 27, roll=lerp(.06, -.05, u))
        return {}
    return anim


def s_spike(S, T):
    """And a spike on each shoulder, half a metre long. Ziad stands beside the shoulder: he lays his forearm along the spike, elbow to fingertip: the same length; the camera sweeps along the horn to the point, where a small fly sits."""
    tick = lists(8)
    N = Y.Nodo((.70, 2.05, .04), -PI / 2 - .45, 1.05)
    z = Y.ziad((0, 0, 0), 0)
    A.key(1.2, (-.2, .6, 1.1))

    def anim(t, lt, u):
        tick(t)
        N.set(t, look=(.1, .05), jaw=Y.chew(t), lid=.3, eye=(.5, 0))
        g = math.sin(lt * 2)
        z.location, z.rotation_euler = (-1.62, 1.12, .04), (0, 0, PI / 2 - .30)
        k = ease(seg(u, .15, .45))
        zi(T, t, z, (lerp(.28, .24, k), lerp(-.26, -.60, k), lerp(1.05, 1.08 + .01 * g, k), -.5, .1), (-.27, -.28, 1.05, .3, .3), 1, yaw=.15, pitch=.18, brows=.9, blink=lt - 1.9)
        cam((lerp(.9, -.9, ease(u)), lerp(-1.5, -1.0, u), lerp(1.7, 1.35, u)), (lerp(-.5, -.95, u), 1.4, lerp(1.02, 1.05, u)), 23, roll=lerp(.07, -.05, u))
        return {}
    return anim


def s_why(S, T):
    """Why? Burghi has tied two carrots to his shoulders and looks from one to the other."""
    tick = lists(9)
    b = Y.burghi()
    CR = []
    for q in (-1, 1):
        e = K.empty("ca", (0, 0, 0))
        K.tube("ca", [(0, 0, 0), (q * .16, 0, .03), (q * .36, 0, .12)], .050, mat("ca_o", (.72, .24, .015), .5, bump=.6, bscale=30), e, [1.1, .8, .08])
        for i in range(5):
            K.tube("ca", [(0, 0, 0), (-q * .05, .02 * (i - 2), .06 + .01 * i), (-q * .10, .04 * (i - 2), .15)], .010, mat("ca_g", (.10, .30, .04), .7), e, [1, .8, .2])
        CR.append((e, q))
    A.key(1.4, (0, .2, 1.1))

    def anim(t, lt, u):
        tick(t)
        s = math.sin(lt * 4)
        bu(T, t, lt, b, 0, .2, .10 * s, look=(.9 * s, -.3), wide=.5, brow=.8, tilt=.08 * s, arms=(.8, .8), blink=9)
        bpy.context.view_layer.update()
        M_ = b.matrix_world if hasattr(b, "matrix_world") else Matrix()
        for e, q in CR:
            e.location, e.rotation_euler = (q * .26 + .02 * s, .18, .74), (0, .1 * s, .10 * s)
        cam((lerp(-.5, .4, ease(u)), lerp(-1.75, -1.55, u), lerp(1.15, 1.25, u)), (0, .2, lerp(1.0, 1.03, u)), 26, roll=lerp(-.06, .05, u))
        return {}
    return anim


def s_rivals(S, T):
    """Perhaps to scare rivals, and perhaps to please the ladies. Two giants face each other and show their spikes, shoulder to shoulder; then one hangs a wreath of ferns on the spike; the other blinks slowly."""
    tick = lists(10)
    N1, N2 = Y.Nodo((-1.75, 2.5, .04), PI / 2 + .25), Y.Nodo((1.85, 2.6, .04), -PI / 2 - .25, .9)
    WR = K.empty("wr", (0, 0, 0))
    G = Y.greens()
    for i in range(34):
        a = i * 2 * PI / 34
        P = [(.24 * math.cos(a), 0, .24 * math.sin(a)), (.33 * math.cos(a + .25), -.05 * (-1) ** i, .33 * math.sin(a + .25)), (.40 * math.cos(a + .45), -.08 * (-1) ** i, .40 * math.sin(a + .45))]
        K.tube("wr", P, .028, G[i % 3], WR, [.6, 1, .1])
    for i in range(7):
        a = i * 2 * PI / 7
        K.prim("uv_sphere", "wr", mat("wr_f", (.80, .46, .05), .6), WR, loc=(.29 * math.cos(a), -.07, .29 * math.sin(a)), radius=.045, segments=18, ring_count=12)
    A.key(1.2, (0, 1.4, 1.1))

    def anim(t, lt, u):
        tick(t, 0, .8)
        k = seg(u, .02, .42)
        b_ = math.sin(lt * 7) * (u < .45)
        q = ease(seg(u, .48, .66))
        N1.E.rotation_euler.z = PI / 2 + .25 - .28 * math.sin(PI * k)
        N2.E.rotation_euler.z = -PI / 2 - .25 + .28 * math.sin(PI * k)
        N1.E.location.x, N2.E.location.x = -1.75 + .10 * b_, 1.85 - .10 * b_
        N1.set(t, walk=lt * .9 if u < .45 else None, look=(lerp(.0, .35, q), lerp(-.05, .12, q)), jaw=.22 * (u < .45) * max(0, b_) + .04, lid=lerp(.05, .35, q))
        bl = seg(u, .74, .79) * (1 - seg(u, .84, .89))
        N2.set(t, walk=lt * .9 if u < .45 else None, look=(lerp(0, -.35, q), lerp(-.05, .15, q)), jaw=.22 * (u < .45) * max(0, -b_), lid=lerp(.05, .4, q) + .6 * bl)
        WR.location = (lerp(-.2, .88, q), lerp(1.2, 1.50, q), lerp(3.2, 1.06, q * q))
        WR.rotation_euler = (.2, .5 * (1 - q), -.7)
        cam((lerp(-1.7, 1.2, ease(u)), lerp(-3.2, -2.5, u), lerp(1.0, 1.45, u)), (lerp(-.1, .25, u), 2.0, lerp(.92, .95, u)), 22, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_strip(S, T):
    """The duel: with a soft little 'ting' the spoon touches a plate. The giant does not even look round. A breath of silence: then the pot, the colander, the lid and the spoon fall off one after another."""
    tick = lists(11)
    N = Y.Nodo((1.25, 2.2, .04), -PI / 2 + .3)
    b = Y.burghi()
    LI, SP = Y.lid(), Y.spoon()
    PT, CO = bpy.data.objects["kpot"], bpy.data.objects["kcol"]
    A.key(1.3, (-.2, .5, 1.))

    def fall(k, a, b_):
        f = seg(k, a, b_)
        return f

    def anim(t, lt, u):
        tick(t, .3, .0)
        N.set(t, look=(-.1, .15), jaw=Y.chew(t), lid=.35)
        k = seg(u, .02, .14)
        bu(T, t, lt, b, -.65, .75, 1.05, look=(.2, .1), wide=lerp(.2, 1, seg(u, .3, .4)), brow=lerp(-.7, 1, seg(u, .3, .4)), tilt=.04, arms=(1.2, lerp(2.3, 1.55, k)), blink=9)
        Y.arm(b, LI, SP, tip=lerp(.0, 1.05, k))
        f = seg(u, .40, .56)
        PT.delta_location = (.35 * f, -.25 * f, -1.05 * f * f + .25 * math.sin(PI * f))
        PT.delta_rotation_euler = (2.6 * f, .5 * f, 0)
        f = seg(u, .54, .66)
        CO.delta_location = (.0, -.30 * f, -.52 * f * f)
        CO.delta_rotation_euler = (1.2 * f, .3 * f, 0)
        f = seg(u, .66, .78)
        LI.location = LI.location + Vector((-.22 * f, -.15 * f, -.42 * f * f))
        LI.rotation_euler.x += 1.2 * f
        f = seg(u, .80, .92)
        SP.location = SP.location.lerp(Vector((.0, .15, .06)), f * f)
        SP.rotation_euler.y += 1.2 * f
        cam((lerp(-1.6, -.4, ease(u)), lerp(-2.4, -2.1, u), lerp(1.3, 1.05, u)), (lerp(-.1, -.30, u), .8, lerp(.95, .85, u)), 23, roll=lerp(.06, -.05, u))
        return {}
    return anim


def s_defeat(S, T):
    """I admit defeat. Does he sell my size? Burghi, bare, waves a small white handkerchief on the spoon and measures his own belly with a tape."""
    tick = lists(12)
    b = Y.burghi(False, False)
    PC = [(Y.lid(None, .95), (.62, -.05, .06), (1.5, 0, .3)), ]
    SP = Y.spoon()
    n, m = 14, 9
    HK = K.mesh("hk", np.zeros((n * m, 3)), [(i * m + j, (i + 1) * m + j, (i + 1) * m + j + 1, i * m + j + 1) for i in range(n - 1) for j in range(m - 1)], Y.CREAM())
    TP = K.tube("tp", [(.30 * math.cos(a), .20 + .29 * math.sin(a), .56 + .015 * math.sin(3 * a)) for a in np.linspace(0, 2 * PI, 60)], .014, mat("tp_y", (.72, .44, .05), .6))
    for o, l, r in PC:
        o.location, o.rotation_euler = l, r
    A.key(1.4, (0, .2, 1.))
    U_, V_ = np.meshgrid(np.linspace(0, 1, n), np.linspace(0, 1, m), indexing="ij")

    def anim(t, lt, u):
        tick(t)
        s = math.sin(lt * 4)
        bu(T, t, lt, b, 0, .2, .08 * s, look=(-.2, lerp(-.2, .3, seg(u, .45, .55))), wide=.5, brow=.9, tilt=.07 * s, arms=(.75, 2.5 + .15 * s), blink=lt - 1.2)
        Y.arm(b, None, SP, tip=.2 * s)
        bpy.context.view_layer.update()
        c = SP.matrix_world @ Vector((0, 0, .52))
        P = np.stack([c.x + .02 + .30 * U_, c.y - .01 + .04 * np.sin(U_ * 7 - lt * 9) * U_, c.z - .24 * V_ - .10 * U_ ** 2 + .02 * np.sin(U_ * 6 - lt * 9)], -1)
        HK.data.vertices.foreach_set("co", P.astype(np.float32).ravel())
        HK.data.update()
        cam((lerp(.8, -.35, ease(u)), lerp(-2.1, -1.8, u), lerp(1.1, 1.25, u)), (.06, .2, lerp(1.02, 1.08, u)), 24, roll=lerp(-.06, .05, u))
        return {}
    return anim


def s_shop(S, T):
    """Your size is sold in the pot shop. Ziad puts the pot back on his head, a bit askew, pats it; behind them the winner eats the fern crown of the prize."""
    tick = lists(13)
    N = Y.Nodo((1.35, 3.5, .04), -.75)
    z, b = Y.ziad((0, 0, 0), 0), Y.burghi(True, False)
    PT = bpy.data.objects["kpot"]
    A.key(1.3, (0, .3, 1.2))

    def anim(t, lt, u):
        tick(t, .3, .9)
        N.set(t, look=(-.2, .15), jaw=Y.chew(t), lid=.4)
        k = ease(seg(u, .10, .42))
        pt = abs(math.sin(lt * 7)) * seg(u, .5, .55) * (1 - seg(u, .8, .85))
        z.location, z.rotation_euler = (-.55, .55, 0), (0, 0, .72)
        zi(T, t, z, (.44, -.40, lerp(1.62, 1.42, k) + .05 * pt, -.4, .1), (lerp(.06, -.25, seg(u, .45, .6)), lerp(-.52, -.28, seg(u, .45, .6)), lerp(1.58, 1.06, seg(u, .45, .6)), .4, .3), 1, yaw=.22, pitch=.14, brows=.6, blink=lt - 1.3)
        bu(T, t, lt, b, .22, .35, -.20, look=(-.4, .6), wide=.5, brow=.8, tilt=.05, arms=(.8, .8), blink=lt - .9)
        PT.delta_location.z = .26 * (1 - k)
        PT.delta_rotation_euler = (0, .18 * k - .04 * pt, .5 * (1 - k))
        cam((lerp(-.6, .55, ease(u)), lerp(-2.0, -1.7, u), lerp(1.35, 1.45, u)), (.05, .5, lerp(1.12, 1.15, u)), 24, roll=lerp(.05, -.05, u))
        return {}
    return anim
