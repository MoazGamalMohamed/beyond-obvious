"""FILM 17, scene 15: the bill.

Lines: 0 B I am writing the report: the patient is not a patient | 1 Z and the wound? | 2 B it is not a wound; it is a mouth! It tells us what is inside | 3 Z well done, doctor | 4 B and the bill: twenty tins of beans! (a small red spout hits him in the face) | 5 Z I think he has paid |
6 Z and you: where do you think living things hide as well? | 7 B write to us in the comments! And follow us, my clinic is open! | 8 Z and in the next film... millions of trees fall down in one moment! | 9 B who felled all that? | 10 Z something came from the sky... and left no crater!
"""
import math
import random

try:
    import bpy
    import cast as C
    import clinic as M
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
    from mathutils import Matrix, Vector
    from m001_knock import HANG, cam, hands, live
    seg, ease, lerp = K.seg, K.ease, K.lerp
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
SOURCES = []


def shots(T):
    w, e = T.w, T.we
    return [dict(t0=0, f=live(s_report)), dict(t0=w(1) - .3, f=live(s_wound)), dict(t0=w(2) - .3, f=live(s_curtain)), dict(t0=w(2) + .55 * (e(2) - w(2)), f=live(s_tells)), dict(t0=w(3) - .3, f=live(s_five)), dict(t0=w(4) - .3, f=live(s_bill)), dict(t0=e(4) + .1, f=live(s_spout)),
            dict(t0=w(5) - .3, f=live(s_paid)), dict(t0=w(6) - .3, f=live(s_you)), dict(t0=w(7) - .3, f=live(s_open)), dict(t0=w(8) - .3, f=live(s_trees)), dict(t0=w(9) - .3, f=live(s_who)), dict(t0=w(10) - .3, f=live(s_sky))]


def clip(par, loc=(0, 0, 0), s=1.):
    """A clip board with a report: lines and a small drawing of the glacier with a mouth."""
    E = K.empty("cb", loc, par)
    E.scale = (s,) * 3
    K.prim("cube", "cb", M.WOOD(), E, scale=(.20, .012, .26), size=2, bevel=.006)
    K.prim("cube", "cb", M.CREAM(), E, loc=(0, -.015, -.01), scale=(.175, .003, .225), size=2)
    K.prim("cube", "cb", M.BRASS(), E, loc=(0, -.022, .235), scale=(.07, .012, .022), size=2, bevel=.005)
    K.tube("cb", [(-.13, -.021, .02), (-.08, -.021, .12), (-.02, -.021, .16), (.05, -.021, .15), (.10, -.021, .11), (.13, -.021, .02)], .006, M.DEEP(), E)
    K.tube("cb", [(-.03, -.021, .08), (0, -.021, .072), (.03, -.021, .08)], .006, M.REDB(), E)
    for i in range(6):
        K.prim("cube", "cb", M.BLACK(), E, loc=(.02 * (i % 2), -.019, -.03 - .032 * i), scale=(.13 - .02 * (i % 2), .001, .0045), size=2)
    return E


def s_report(S, T):
    """I am writing the report: the patient is not a patient. Golden polar evening; the whole wall wears a sticking plaster as big as a ship's sail that crackles in the wind; Burghi sits on his bag in front of it with a clip board and crosses out one word with a flourish."""
    M.air("eve")
    G = M.Glacier(x=30, n=190)
    PL = M.plaster(5.2, None, (0, 8.9, 3.9))
    PL.rotation_euler = (-.06, -.22, 0)
    A_ = M.Ambulance((3.1, 4.6, 0), -.7)
    b = M.burghi()
    K.prim("cube", "bg", M.LEATH(), None, loc=(-.35, 1.35, .20), scale=(.36, .22, .20), size=2, bevel=.08)
    CB = clip(None, s=1.25)
    PN = K.tube("pe", [(0, 0, 0), (.02, -.03, .22)], .014, M.YEL(), None, [.3, 1])
    M.key(1., (-.3, 1.2, 1.1))

    def anim(t, lt, u):
        G.flow(lt, .999)
        A_.turn(lt, .35)
        PL.location.z = 3.9 + .04 * math.sin(lt * 1.6)
        PL.rotation_euler = (-.06 + .02 * math.sin(lt * 2.3), -.22 + .008 * math.sin(lt * 3), 0)
        s = math.sin(lt * 8)
        x_ = seg(u, .62, .74)
        bu(T, t, lt, b, -.35, 1.35, .15, z=.26, look=(.35, -.7 * (u < .78)), wide=.4, brow=.2, nod=.16 * (u < .78), tilt=.05 * math.sin(lt * 2), arms=(1.35, 1.25), blink=lt - 2.1)
        bpy.context.view_layer.update()
        CB.location = (.02, .72, 1.10)
        CB.rotation_euler = (-.45, 0, PI - .55)
        h = Vector((-.05 + .10 * x_ + .03 * s, .84, 1.12 + .04 * math.sin(lt * 5)))
        PN.location = h
        k = ease(seg(u, .10, 1))
        cam((lerp(.95, -1.5, k), lerp(-.95, -4.8, k), lerp(1.15, 2.0, k)), (lerp(-.15, .3, k), lerp(1.2, 5, k), lerp(1.12, 2.25, k)), 24, roll=lerp(.07, -.04, u))
        return {}
    return anim


def s_wound(S, T):
    """And the wound? Ziad on a tall ladder at the corner of the giant plaster, lifts it by its edge and peeps under it; red light from under it on his face."""
    M.air("eve")
    G = M.Glacier()
    PL = M.plaster(5.2, None, (3.4, 8.9, 3.9))
    for s in (-1, 1):
        K.tube("ld", [(-1.75 + s * .26, 7.3, -.1), (-1.55 + s * .24, 8.9, 5.2)], .035, M.WOOD(), None)
    for i in range(16):
        q = i / 15
        K.tube("ld", [(-2.01 + .2 * q, 7.35 + 1.55 * q, .1 + 4.9 * q), (-1.49 + .2 * q, 7.35 + 1.55 * q, .1 + 4.9 * q)], .022, M.WOOD(), None)
    z = M.ziad((-1.66, 7.95, 2.05), PI - .75)
    n = 20
    FL = M.sheet("fl", n, n, lambda a, b_: (0, 0, 0), M.PLAST(), None)
    l = K.light("POINT", (-.55, 8.7, 3.6), 30, (1, .26, .02), .15)
    K.light("AREA", (-4.5, 4.5, 5), 420, (1, .76, .42), 1.4, (-1.6, 8, 3.3)).visible_glossy = False

    def anim(t, lt, u):
        G.flow(lt)
        k = ease(seg(u, .15, .5))
        v = []
        for j in range(n):
            for i in range(n):
                p, q = i / (n - 1), j / (n - 1)
                a = (1.5 + .10 * math.sin(lt * 5)) * k * (1 - p) ** 1.5
                x = -1.05 + 1.7 * p + .55 * (1 - p) * math.sin(a) * .9
                y = 8.86 - 1.1 * (1 - p) * math.sin(a)
                v.append((x, y, 3.0 + 1.8 * q + .05 * math.sin(p * 7 + lt * 4) * k))
        FL.data.vertices.foreach_set("co", np.array(v, np.float32).ravel())
        FL.data.update()
        l.data.energy = 34 * k * (.85 + .15 * math.sin(lt * 7))
        zi(T, t, z, None, (-.46, -.46, 1.30 + .03 * math.sin(lt * 4), -1.5, .4), 1., brows=.7 * k, yaw=-.35, lean=.12 * k, tilt=.06, blink=lt - 1.2)
        cam((lerp(-4.2, -2.6, ease(u)), lerp(3.0, 4.2, u), lerp(2.0, 3.7, ease(u))), (-1.15, 8.4, lerp(3.2, 3.55, u)), 25, roll=lerp(-.09, .05, u))
        return {}
    return anim


def s_curtain(S, T):
    """It is not a wound, it is a mouth! Burghi hangs on a rope and pulls the plaster off like a theatre curtain: rrrip; behind it the mouth with its teeth of ice, and the red tongue rolls out down to our feet."""
    M.air("eve")
    G = M.Glacier()
    b = M.burghi()
    n, m_ = 60, 26
    CU = M.sheet("cu", n, m_, lambda a, b_: (0, 0, 0), M.PLAST(), None)
    PAD = M.sheet("cu", 20, 16, lambda a, b_: (0, 0, 0), M.CREAM(), None)
    RP = K.tube("rp", [(0, 0, 0)] * 3, .03, M.WOOD(), None)
    M.key(1., (0, 8.2, 2.))

    def anim(t, lt, u):
        k = ease(seg(u, .22, .55))
        G.flow(lt, .02 + .97 * ease(seg(u, .40, .95)))

        def S_(p, q):                                                          # a curtain that is pulled to the right
            x = lerp(-3.9 + 7.8 * p, 3.0 + 1.6 * p, k)
            return (x, 8.75 + .10 * math.sin(p * 40) * k * 2.2 - .15 * k + .03 * math.sin(p * 8 + lt * 4), 3.0 + 2.9 * q + (.5 * k * math.sin(p * 3)) - .14 * k * p)
        CU.data.vertices.foreach_set("co", np.array([S_(i / (n - 1), j / (m_ - 1)) for j in range(m_) for i in range(n)], np.float32).ravel())
        CU.data.update()
        v = []
        for j in range(16):
            for i in range(20):
                x, y, z_ = S_(.33 + .34 * i / 19, .12 + .76 * j / 15)
                v.append((x, y - .05, z_))
        PAD.data.vertices.foreach_set("co", np.array(v, np.float32).ravel())
        PAD.data.update()
        x = lerp(-1.3, 2.6, k)
        bu(T, t, lt, b, x, 7.5, lerp(-.8, -.1, seg(u, .5, .7)), z=lerp(.15, .02, k) + .5 * math.sin(PI * k), look=(0, .4 * (1 - k)), wide=.9, brow=.6, tilt=.25 * math.sin(PI * k), arms=(2.5, lerp(2.5, 1.4, seg(u, .6, .75))), blink=9)
        a = Vector(S_(0 if k < .02 else .05, .02))
        h = Vector((x + .25, 7.42, 1.55 + b.location.z))
        for p, c in zip(RP.data.splines[0].bezier_points, (a, (a + h) / 2 + Vector((0, -.1, -.15 * (1 - k))), h)):
            p.co = c
        cam((lerp(-1.4, .8, ease(u)), lerp(-.6, .8, u), lerp(1.3, 2.2, u)), (lerp(-.2, .35, u), 9, lerp(2.7, 2.75, u)), 21, roll=lerp(-.06, .05, u))
        return {}
    return anim


def s_tells(S, T):
    """It tells us what is inside. From the dark mouth bubbles float out on a red breath, like speech bubbles; in each sits something from inside: a neighbour in slippers, salt crystals, a golden ball, a drop of the old sea."""
    M.air("eve", .7)
    G = M.Glacier()
    BB = []
    gm = K.pbr("bbg", (.70, 1, .72), .02, coat=1., alpha=.13)
    ib = R.mat("feb", (.50, .165, .015), .55, bump=.9, bscale=7, col2=(.36, .085, .010), cscale=1.6, coat=.4)
    for i in range(7):
        e = K.empty("bb", (0, 0, 0))
        r = (.62, .46, .56, .42, .60, .38, .50)[i]
        K.prim("uv_sphere", "bb", gm, e, radius=r, segments=60, ring_count=36).visible_shadow = False
        nb = None
        if i % 2 == 0:
            nb = M.Neighbour(i + (i // 2), (0, 0, 0), 0, r * 1.5)
            nb.E.parent = e
            nb.E.location = (0, 0, -r * .72)
        elif i == 1:
            for j in range(5):
                K.prim("cube", "bb", M.CREAM(), e, loc=(.12 * math.cos(j * 1.26), 0, .12 * math.sin(j * 1.26)), rot=(j, j * 2, 0), scale=(.07,) * 3, size=2)
        elif i == 3:
            K.prim("ico_sphere", "bb", ib, e, radius=.22, subdivisions=4)
        else:
            V.lathe("bb", [(0, -.15), (.09, -.13), (.13, -.05), (.10, .05), (.03, .17), (0, .22)], K.pbr("odr", (.04, .34, .20), .04, coat=1.), e, n=40)
        BB.append((e, nb))
    K.light("AREA", (-3, 4.4, 6.5), 420, (1, .78, .45), 1.4, (0, 9.6, 5)).visible_glossy = False
    K.light("AREA", (3, 5, 4.0), 160, (.45, 1, .66), 1.4, (0, 9.6, 5)).visible_glossy = False
    mo = G.mouth

    def anim(t, lt, u):
        G.flow(lt)
        for i, (e, nb) in enumerate(BB):
            g = max(0, lt * 1.35 + 1.7 - .36 * i)
            f = min(1, g / 3.4)
            e.scale = (max(1e-3, ease(min(1, g / .7))),) * 3
            a = -1.25 + 2.5 * ((i * .381) % 1)
            e.location = mo + Vector((2.3 * a * f + .10 * math.sin(lt * 1.5 + i), -.25 - 2.6 * f, .10 + (.9 - 1.6 * ((i * .618) % 1)) * f * 1.3 + .10 * math.sin(lt * 2 + i * 2)))
            e.rotation_euler = (0, .12 * math.sin(lt * 1.7 + i), .2 * math.sin(lt + i))
            if nb:
                nb.act(t, (.3 * math.sin(lt * 2 + i), -.2), .5)
        cam((lerp(-1.5, .9, ease(u)), lerp(3.6, 2.9, u), lerp(3.7, 4.6, u)), (0, 9.6, 4.95), 23, roll=lerp(-.07, .05, u))
        return {}
    return anim


def s_five(S, T):
    """Well done, doctor. Ziad gives him five: the clap shakes a whole cushion of snow from the plaster above on both; only two eyes and a hat look out; they shake it off."""
    M.air("eve")
    G = M.Glacier()
    z = M.ziad((.55, 4.0, 0), .55)
    b = M.burghi()
    SN = W.Dots(2200, (.90, .80, .56), .2, "sn")
    A = np.random.default_rng(3).random((2200, 4))
    PL = [M.chunk(None, 1., i, M.SNOW(), .55, 4) for i in range(2)]
    M.key(1.1, (0, 3.9, 1.3))

    def anim(t, lt, u):
        G.flow(lt)
        k = ease(seg(u, .10, .32)) * (1 - ease(seg(u, .46, .58)))
        P = Vector((.02, 3.55, 1.38))
        q = z.matrix_world.inverted() @ (P + Vector((.10, .02, 0)))
        r0 = Vector((-.34, -.20, .80))
        g = r0.lerp(q, k)
        zi(T, t, z, None, (g.x, g.y, g.z, -.4 - .6 * k, .8), 1., brows=.6, yaw=-.25, lean=.05, blink=lt - 1.0)
        bu(T, t, lt, b, -.42, 3.95, -.45, look=(.4, .3), wide=.6, brow=.6, tilt=.08 * math.sin(lt * 3), arms=(lerp(1.0, 2.35, k), 1.0), blink=9)
        f = np.clip((u - .34 - .10 * A[:, 0]) * 4.0, 0, 1)
        x = np.where(A[:, 1] > .5, .55, -.42) + .9 * (A[:, 2] - .5)
        land = np.where(np.abs(x - np.where(A[:, 1] > .5, .55, -.42)) < .24, np.where(A[:, 1] > .5, 1.86, 1.62), .03)
        SN.set(np.column_stack([x, 3.9 + .6 * (A[:, 3] - .5), np.maximum(land, 4.6 - (4.6) * f ** 1.6)]), (.008 + .024 * A[:, 3]) * (f > 0) * (1 - .6 * (f >= 1)))
        m = ease(seg(u, .52, .60)) * (1 - ease(seg(u, .84, .92)))
        for o, (x_, zz, s) in zip(PL, ((.52, 1.86, .24), (-.44, 1.62, .25))):
            o.location, o.scale = (x_, 3.93, zz + .8 * seg(u, .84, .92)), (max(1e-3, m) * s * 1.2, max(1e-3, m) * s * 1.1, max(1e-3, m) * s * .8)
        cam((lerp(-1.0, .55, ease(u)), lerp(1.0, .7, u), lerp(1.2, 1.6, u)), (.05, 3.9, 1.32), 25, roll=lerp(-.06, .05, u))
        return {}
    return anim


def s_bill(S, T):
    """And the bill: twenty tins of beans! Burghi lets a paper roll drop: it runs down the slope, over the ice, up to the foot of the fall; on it twenty drawn tins; he taps with the pencil on the last line."""
    M.air("eve")
    G = M.Glacier()
    b = M.burghi()
    n = 90
    PA = M.sheet("pa", n, 7, lambda a, b_: (0, 0, 0), M.CREAM(), None)
    RO = K.prim("cylinder", "ro", M.CREAM(), None, rot=(0, PI / 2, 0), radius=1, depth=.52, vertices=60)
    TN = [D.beans((0, 0, 0), 1.7) for _ in range(20)]
    M.key(1., (0, 3.6, 1.1))

    def path(q):
        """along the paper: from the claw down to the ground and away to the fall"""
        if q < .10:
            f = q / .10
            return Vector((0, 3.05 + .10 * math.sin(PI * f), 1.42 - 1.38 * f)), Vector((0, 0, -1))
        f = (q - .10) / .90
        return Vector((.45 * math.sin(f * 5), 3.0 + 3.4 * f, .03 + .10 * math.sin(f * 9) ** 2 * (1 - f))), Vector((0, 1, 0))

    def anim(t, lt, u):
        G.flow(lt)
        k = ease(seg(u, .12, .62))
        s = math.sin(lt * 9)
        bu(T, t, lt, b, -.42, 3.35, .30, look=(.3, -.3), wide=.6, brow=.8, tilt=.07 * math.sin(lt * 3), arms=(1.95, 1.5 + .25 * s), blink=lt - 1.8)
        v = []
        for j in range(7):
            for i in range(n):
                p, d = path(k * i / (n - 1))
                v.append(p + Vector((-.24 + .48 * j / 6, 0, .004 * math.sin(j * 3 + i * .3))))
        PA.data.vertices.foreach_set("co", np.array(v, np.float32).ravel())
        PA.data.update()
        p, d = path(k)
        r = .05 + .17 * (1 - k)
        RO.location, RO.scale, RO.rotation_euler = p + Vector((0, .02, r)), (r, r, 1), (k * 30, PI / 2, 0)
        for i, o in enumerate(TN):
            a = .15 + .82 * i / 19
            on = ease(seg(k, a, a + .06))
            c, _ = path(a)
            o.location, o.scale = (c.x + .11 * (-1) ** i, c.y, c.z + .012 + .25 * math.sin(PI * on)), (max(1e-3, on) * 1.7,) * 3
        cam((lerp(-.7, .45, ease(u)), lerp(.7, 1.0, u), lerp(1.7, 1.75, u)), (lerp(-.15, .0, u), lerp(3.4, 4.2, u), lerp(1.05, .95, u)), 24, roll=lerp(.08, -.05, u))
        return {}
    return anim


def s_spout(S, T):
    """Silence. The glacier gurgles; its mouth spits one small red spout in a neat arc: splat, straight into Burghi's face. Only his two eyes blink through the red."""
    M.air("eve")
    G = M.Glacier()
    b = M.burghi()
    rd = M.RED()
    SP = K.tube("sp", [(0, 0, 0)] * 16, .10, rd, None, [.5] + [1] * 14 + [.6])
    DR = W.Dots(260, (.62, .035, .006), .15, "dq")
    A = np.random.default_rng(3).random((260, 4))
    HD = bpy.data.objects["b_head"]
    MK = K.empty("mk", (0, -.045, .15), HD)
    q = random.Random(3)
    BL = []
    for i in range(16):
        a, r = q.uniform(0, 6.3), .25 * math.sqrt(q.random())
        x, zz = r * math.cos(a) * 1.15, .05 + r * math.sin(a) * .8
        if abs(abs(x) - .145) < .09 and abs(zz - .06) < .11:
            zz -= .20
        BL.append((K.prim("uv_sphere", "mk", rd, MK, loc=(x, -.31 + .5 * x * x + .3 * zz * zz, zz), scale=(.07, .025, .07), segments=26, ring_count=14), x, zz, q.uniform(.6, 1.2)))
    TN = D.beans((.0, 0, 0), 2.)
    M.key(1., (0, 3.4, 1.2))
    m = G.mouth

    def anim(t, lt, u):
        G.flow(lt)
        h = seg(u, .24, .46)
        hit = u > .46
        w = ease(seg(u, .46, .54))
        bu(T, t, lt, b, -.05, 3.3, lerp(PI - .4, .10, ease(seg(u, .02, .16))) if u < .16 else .10, look=(0, .5 * (not hit)), wide=1. if hit else .5, brow=.8 if not hit else -.2, nod=-.25 * math.exp(-max(0, u - .46) * 18) * hit, tilt=.0, arms=(1.0, 1.0), blink=lt - 1.75)
        a, c = m + Vector((0, -.4, 0)), Vector((-.05, 3.02, 1.29))

        def P(f):                                                              # over his head from behind, then down before his face
            return Vector((lerp(a.x, c.x + .55 * math.sin(PI * f), f), lerp(a.y, 1.75, f) if f < .80 else lerp(lerp(a.y, 1.75, .80), 2.95, ((f - .80) / .20)), lerp(a.z, 2.9, f / .8) + 1.5 * math.sin(PI * f / .8) * .7 if f < .80 else lerp(2.9, 1.30, (f - .80) / .20)))
        hd, tl = min(1, h * 1.25), max(0, seg(u, .40, .60))
        for i, p in enumerate(SP.data.splines[0].bezier_points):
            p.co = P(lerp(tl, max(tl, hd), i / 15))
        SP.hide_render = not (0 < h and tl < 1)
        for o, x, zz, k in BL:
            o.scale = (.075 * k * w + 1e-4, .028 * w + 1e-4, .075 * k * w * (1 + .5 * seg(u, .6, 1)) + 1e-4)
            o.location.z = zz - .05 * k * seg(u, .55, 1)
        g = np.clip((u - .46) * 2.6 * (.6 + .8 * A[:, 0]), 0, 1)
        an = 2 * PI * A[:, 1]
        DR.set(np.column_stack([c.x + 1.2 * g * np.cos(an) * A[:, 2], c.y - .9 * g * A[:, 3], c.z + .9 * g * np.sin(an) - 1.5 * g * g]), .022 * A[:, 3] * (g > 0) * (1 - g))
        k = ease(seg(u, .10, .48))
        cam((lerp(-1.4, .35, k), lerp(-1.6, .95, k), lerp(.9, 1.35, k)), (lerp(.0, -.02, k), lerp(6, 3.2, k), lerp(2.7, 1.20, k)), 24, roll=lerp(-.07, .05, u))
        return {}
    return anim


def s_paid(S, T):
    """I think he has paid. Ziad comes into the picture from the side, wipes one red drop off his own nose, holds back a laugh; behind him Burghi, red from cap to claw, drips."""
    M.air("eve")
    G = M.Glacier()
    z = M.ziad((.38, 3.0, 0), .10)
    b = M.burghi()
    for n in ("head", "belly", "cc", "vring", "belt", "pm", "pm.001"):
        bpy.data.objects[n].data.materials[0] = M.RED()
    DR = W.Dots(60, (.62, .035, .006), .15, "dq")
    A = np.random.default_rng(3).random((60, 4))
    PU = K.prim("cylinder", "pu", M.RED(), None, loc=(-.62, 3.7, .012), radius=.5, depth=.02, vertices=60)
    M.key(1.1, (0, 3.2, 1.3))

    def anim(t, lt, u):
        G.flow(lt)
        s = math.sin(lt * 6)
        k = ease(seg(u, .05, .30)) * (1 - ease(seg(u, .55, .75)))
        zi(T, t, z, (lerp(.34, .10, k), lerp(-.20, -.30, k), lerp(.95, 1.52, k) + .01 * s, -2.0, .5), None, 1., brows=.6, yaw=.28 * (u < .5), tilt=.05 * s * .4, lean=.04 + .015 * s, blink=lt - 1.4)
        bu(T, t, lt, b, -.62, 3.7, .30, look=(.3, 0), wide=.3, brow=-.7, nod=.12, tilt=.04 * math.sin(lt * 2), arms=(.7, .7), blink=lt - .9)
        f = (lt * .9 + A[:, 0]) % 1
        DR.set(np.column_stack([-.62 + .75 * (A[:, 1] - .5), 3.55 + .3 * (A[:, 2] - .5), (.35 + 1.1 * A[:, 3]) * (1 - f * f) + .02]), .012 + .012 * A[:, 2])
        PU.scale = (.6 + .5 * u, .6 + .4 * u, 1)
        cam((lerp(.9, .0, ease(u)), lerp(.55, .8, u), lerp(1.45, 1.4, u)), (-.10, 3.2, lerp(1.32, 1.28, u)), 26, roll=lerp(.06, -.04, u))
        return {}
    return anim


def s_you(S, T):
    """And you: where do you think living things hide as well? Ziad asks us in the open snow; around him ordinary things: a boot, a kettle, a bag, a stone, a flower pot, a tin; one after the other each opens a little lid, and two eyes look out; when he turns round they all shut at once."""
    M.air("eve")
    K.terrain("sn", M.SNOW(), (60, 60), 130, lambda x, y: .22 * K.fbm(x * .3, y * .3, 4, 4) * min(1, abs(y - 1.5) / 3) + .03 * max(0, y - 4), None).location = (0, 14, -.05)
    z = M.ziad((0, 1.5, 0), 0)
    gr, og, cr = R.mat("yg", (.05, .27, .13), .5, coat=.5), R.mat("yo", (.55, .22, .02), .5, coat=.5), M.CREAM()
    L_ = []
    pos = [(-1.15, 1.2, .5), (1.10, 1.15, -.5), (-.72, .72, .2), (.70, .70, -.2), (-1.55, 2.0, .7), (1.60, 2.0, -.7)]
    for i, (x, y, r) in enumerate(pos):
        E = K.empty("yt", (x, y, -.02))
        E.rotation_euler.z = r * .6
        LD = K.empty("yl", (0, .14, 0), E)
        if i == 0:                                                             # boot
            V.lathe("yt", [(0, 0), (.16, 0), (.15, .30), (.165, .42), (.13, .42), (.12, .1), (0, .1)], M.LEATH(), E, n=40)
            K.prim("uv_sphere", "yt", M.LEATH(), E, loc=(0, -.18, .09), scale=(.14, .22, .10), segments=36, ring_count=20)
            h, m = .43, M.LEATH()
        elif i == 1:                                                           # kettle
            V.lathe("yt", [(0, 0), (.20, 0), (.24, .12), (.20, .30), (.15, .36), (.12, .36), (0, .2)], gr, E, n=50)
            K.tube("yt", [(.20, -.02, .14), (.32, -.04, .22), (.38, -.05, .34)], .035, gr, E, [1.3, 1, .7])
            h, m = .37, gr
        elif i == 2:                                                           # stone
            M.chunk(E, .20, 4, R.mat("yst", (.20, .20, .12), .9, bump=.9, bscale=9), .8, 4).location = (0, 0, .10)
            h, m = .22, R.mat("yst", (.20, .20, .12), .9, bump=.9, bscale=9)
        elif i == 3:                                                           # tin
            D.beans((0, 0, 0), 2.1, E)
            h, m = .275, M.STEEL()
        elif i == 4:                                                           # bag
            K.prim("cube", "yt", M.LEATH(), E, loc=(0, 0, .20), scale=(.32, .18, .20), size=2, bevel=.08)
            h, m = .41, M.LEATH()
        else:                                                                  # flower pot
            V.lathe("yt", [(0, 0), (.15, 0), (.21, .32), (.235, .32), (.235, .40), (.19, .40), (0, .30)], og, E, n=50)
            h, m = .41, og
        LD.location.z = h
        K.prim("cylinder", "yl", m, LD, loc=(0, -.14, .015), radius=.15 if i != 3 else .105, depth=.03, vertices=44, bevel=.01)
        EY = K.empty("ye", (0, 0, h), E)
        for s in (-1, 1):
            K.prim("uv_sphere", "ye", cr, EY, loc=(s * .052, -.06, 0), scale=(.050, .040, .058), segments=26, ring_count=16)
            K.prim("uv_sphere", "ye", M.BLACK(), EY, loc=(s * .050, -.097, .0), scale=(.022, .010, .028), segments=18, ring_count=10)
        L_.append((LD, EY, h))
    M.key(1.15, (0, 1.2, .9))

    def anim(t, lt, u):
        k = ease(seg(u, .05, .25))
        tn = ease(seg(u, .74, .82))
        s = math.sin(lt * 3)
        zi(T, t, z, (lerp(.32, .42, k), -.36, lerp(.9, 1.22, k) + .03 * s, -1.6, .4), (-.36, -.30, .98 + .02 * s, -1.4, .3), 1., brows=.5, yaw=.55 * tn, pitch=.12 * tn, lean=.04, blink=lt - 2.2)
        for i, (LD, EY, h) in enumerate(L_):
            o = ease(seg(u, .16 + .075 * ((i * 5) % 6), .24 + .075 * ((i * 5) % 6))) * (1 - ease(seg(u, .72, .75)))
            LD.rotation_euler.x = -.75 * o
            LD.location.z = h + .03 * o
            EY.location.z = h - .10 + .125 * o
            EY.rotation_euler.z = .4 * math.sin(lt * 1.7 + i)
        cam((lerp(-.9, .7, ease(u)), lerp(-2.0, -1.5, u), lerp(1.55, 1.05, u)), (0, 1.35, lerp(.85, .92, u)), 24, roll=lerp(-.06, .05, u))
        return {}
    return anim


def s_open(S, T):
    """Write to us in the comments! And follow us, my clinic is open! The yellow ambulance with Burghi in the hatch draws with its skis on the snow; from high above we see what it has drawn: a huge speech bubble with three dots; it honks and drives straight up to us."""
    M.air("eve")
    K.terrain("sn", M.SNOW(), (120, 120), 200, lambda x, y: .10 * K.fbm(x * .3, y * .3, 4, 4), None).location = (0, 10, -.05)
    A_ = M.Ambulance()
    b = M.burghi()
    pt = []
    a_, c_, r = 5.2, 3.2, 1.5
    for cx, cy, a0 in ((a_ - r, c_ - r, 0), (-a_ + r, c_ - r, PI / 2), (-a_ + r, -c_ + r, PI)):
        pt += [Vector((cx + r * math.cos(a0 + q), cy + r * math.sin(a0 + q), 0)) for q in np.linspace(0, PI / 2, 12)]
    pt += [Vector((-2.6, -c_, 0)), Vector((-3.4, -c_ - 1.9, 0)), Vector((-.8, -c_, 0))]
    pt += [Vector((a_ - r + r * math.cos(q), -c_ + r + r * math.sin(q), 0)) for q in np.linspace(-PI / 2, 0, 12)]
    pt.append(pt[0].copy())
    d = [0]
    for p, q in zip(pt, pt[1:]):
        d.append(d[-1] + (q - p).length)
    C0 = Vector((0, 12, 0))

    def at(s):
        s = max(0, min(d[-1], s))
        i = min(len(pt) - 2, int(np.searchsorted(d, s, "right")) - 1)
        return C0 + pt[i].lerp(pt[i + 1], (s - d[i]) / max(1e-6, d[i + 1] - d[i]))
    N = 260
    TR = [M.sheet("tr", N, 2, lambda a, b_: (0, 0, 0), R.mat("trk", (.10, .20, .10), .9), None) for _ in (0, 1)]
    DT = [K.prim("cylinder", "dt", R.mat("trk", (.10, .20, .10), .9), None, loc=C0 + Vector((-2.2 + 2.2 * i, 0, .09)), radius=.55, depth=.04, vertices=50) for i in range(3)]
    PW = W.Dots(300, (.92, .82, .55), .3, "pw")
    A = np.random.default_rng(3).random((300, 4))
    K.light("AREA", (-3, -5, 4), 420, (1, .78, .45), 1.6, (0, 0, 1.4)).visible_glossy = False

    def anim(t, lt, u):
        k = seg(u, .0, .50)
        g = ease(seg(u, .54, .92))
        s = d[-1] * k
        P, P2 = at(s), at(s + .4)
        dr = (P2 - P).normalized() if k < .98 else Vector((0, 1, 0))
        if u > .52:
            q0, q1 = at(d[-1]), Vector((.35, 1.2, 0))
            P = q0.lerp(q1, g) + Vector((1.2 * math.sin(PI * g), 0, 0))
            dr = Vector((-.2 * (1 - g), -1, 0)).normalized()
        a = math.atan2(dr.x, -dr.y)
        A_.E.location, A_.E.rotation_euler = P + Vector((0, 0, .05)), (0, .04 * math.sin(lt * 8), a)
        A_.turn(lt)
        bu(T, t, lt, b, 0, 0, 0, look=(0, 0), wide=.7, brow=.6, tilt=.08 * math.sin(lt * 6), arms=(2.6 + .3 * math.sin(lt * 10), 1.8), blink=lt - 2.4)
        b.location = P + Vector((-.55 * math.sin(a), .55 * math.cos(a), 1.46))
        b.rotation_euler = (0, 0, a)
        for sd, o in zip((-1, 1), TR):
            v = []
            for w_ in (-.13, .13):
                for i in range(N):
                    q = s * i / (N - 1)
                    p, p2 = at(q), at(min(d[-1], q + .05))
                    e = (p2 - p)
                    e = e.normalized() if e.length > 1e-4 else Vector((0, 1, 0))
                    nrm = Vector((-e.y, e.x, 0))
                    v.append(p + nrm * (sd * .50 + w_) + Vector((0, 0, .10)))
            o.data.vertices.foreach_set("co", np.array(v, np.float32).ravel())
            o.data.update()
        for i, o in enumerate(DT):
            o.scale = (max(1e-3, ease(seg(u, .34 + .05 * i, .40 + .05 * i))),) * 2 + (1,)
        f = (lt * 1.4 + A[:, 0]) % 1
        PW.set(np.column_stack([P.x - dr.x * 2 * f + (A[:, 1] - .5) * 1.8, P.y - dr.y * 2 * f + (A[:, 2] - .5) * 1.2, .1 + .8 * f * A[:, 3]]), .06 * (1 - f) * A[:, 3] * (u < .9))
        q = ease(seg(u, .50, .88))
        cam((lerp(0, -.7, q), lerp(2.5, -3.2, q), lerp(19, 1.9, q)), (lerp(0, .3, q), lerp(11.6, 1.2, q), lerp(0, 1.75, q)), 24, roll=lerp(-.10, .04, u))
        return {}
    return anim


def forest(n=520, seed=4, rx=26, y0=2, y1=46):
    """A Siberian wood: slim trunks with green crowns. Returns (set(k, c, t), P): trees fall outward from c when the ring k passes them."""
    q = np.random.default_rng(seed)
    P = np.column_stack([q.uniform(-rx, rx, n), q.uniform(y0, y1, n)])
    H = q.uniform(2.3, 4.2, n)
    bk, gr = R.mat("trb", (.20, .10, .035), .95), R.mat("trg", (.035, .17, .055), .9, bump=.5, bscale=12, col2=(.07, .25, .06), cscale=5)
    e0 = K.empty("tr0", (0, 0, -50))
    a = K.tube("tr", [(0, 0, 0), (.02, 0, .5), (0, 0, 1.)], .022, bk, e0, [1.4, 1, .4])
    pr = [(0, .20)]
    for i in range(5):
        z0, r = .22 + .15 * i, .17 - .030 * i
        pr += [(r, z0), (r * .45, z0 + .14)]
    c = V.lathe("tr", pr + [(0, 1.05)], gr, e0, n=16)
    dg = bpy.context.evaluated_depsgraph_get()
    dg.update()
    ma = bpy.data.meshes.new_from_object(a.evaluated_get(dg))
    if not ma.materials:
        ma.materials.append(bk)
    T_ = []
    for i in range(n):
        o = bpy.data.objects.new("te", None)
        K.link(o)
        for m in (ma, c.data):
            x = bpy.data.objects.new("tt", m)
            K.link(x, o)
        o.scale = (H[i],) * 3
        o.rotation_mode = "QUATERNION"
        o.location = (P[i, 0], P[i, 1], 0)
        T_.append(o)
    for o in (a, c):
        o.hide_render = True
    from mathutils import Quaternion

    def set_(r, cc, t, wind=.03):
        for i, o in enumerate(T_):
            v = Vector((P[i, 0] - cc[0], P[i, 1] - cc[1], 0))
            f = min(1, max(0, (r - v.length) / 5.5))
            g = f * f * (PI / 2 - .10)
            if f >= 1:
                g += .05 * math.exp(-(r - v.length - 5.5) * .5) * math.sin(t * 20)
            w = wind * math.sin(t * 2 + P[i, 0] * .3) * (1 - f)
            ax = Vector((-v.y, v.x, 0)).normalized() if v.length > .01 else Vector((1, 0, 0))
            o.rotation_quaternion = Quaternion(ax, g + w)
    return set_, P


def s_trees(S, T):
    """And in the next film... millions of trees fall down in one moment! From above, a green wood to the horizon in the early sun; a ring of wind runs outward from the middle, and all trees lie down in it like the spokes of a wheel."""
    K.world((.07, .070, .035), 1)
    H_.gradient((0, 110, -30), (420, 130), [(0, (.12, .20, .08)), (.3, (.80, .46, .12)), (.45, (.55, .50, .20)), (1, (.06, .20, .16))], 1.)
    K.terrain("gd", R.mat("gdm", (.10, .13, .035), .95, bump=.6, bscale=3, col2=(.17, .12, .035), cscale=.6), (150, 150), 120, lambda x, y: .0, None).location = (0, 30, -.02)
    st, P = forest(900, 4, 34, -6, 58)
    DU = W.Dots(2600, (.62, .40, .15), .2, "du")
    A = np.random.default_rng(3).random((2600, 4))
    K.light("SUN", (-9, 6, 6), 3.8, (1, .78, .42), .03, (0, 10, 0))
    c = (0., 22.)

    def anim(t, lt, u):
        r = 42 * seg(u, .30, .92) ** 1.1
        st(r, c, lt)
        an = 2 * PI * A[:, 0]
        q = r * (.94 + .10 * A[:, 1])
        DU.set(np.column_stack([c[0] + q * np.cos(an), c[1] + q * np.sin(an), .2 + 2.6 * A[:, 2] ** 2]), (.03 + .11 * A[:, 3]) * (r > .5) * (1 - .5 * u))
        cam((lerp(-7, 4, ease(u)), lerp(-15, -9, u), lerp(9, 21, ease(u))), (0, lerp(16, 20, u), 0), 23, roll=lerp(-.10, .06, u))
        return {}
    return anim


def s_who(S, T):
    """Who felled all that? Burghi with a tiny axe in his claw stands between fallen trunks as far as the eye can see; he hides the axe behind his back: it was not me."""
    K.world((.07, .060, .030), 1)
    H_.gradient((0, 90, -20), (340, 100), [(0, (.12, .16, .07)), (.22, (.75, .42, .12)), (.45, (.50, .46, .19)), (1, (.07, .20, .15))], 1.)
    K.terrain("gd", R.mat("gdm", (.10, .13, .035), .95, bump=.6, bscale=3, col2=(.17, .12, .035), cscale=.6), (120, 120), 120, lambda x, y: .08 * K.fbm(x * .4, y * .4, 3, 3), None).location = (0, 30, -.05)
    st, P = forest(420, 7, 24, 2.6, 46)
    st(200, (0, 70), 0)
    b = M.burghi(cap=True)
    AX = K.empty("ax", (0, 0, 0))
    K.tube("ax", [(0, 0, -.18), (0, 0, .24)], .018, M.WOOD(), AX)
    K.mesh("ax", [(-.02, -.02, .22), (-.02, -.02, .12), (.16, -.004, .07), (.16, -.004, .27), (-.02, .02, .22), (-.02, .02, .12), (.16, .004, .07), (.16, .004, .27)], [(0, 1, 2, 3), (7, 6, 5, 4), (0, 3, 7, 4), (1, 5, 6, 2), (2, 6, 7, 3), (0, 4, 5, 1)], M.STEEL(), AX, smooth=False)
    K.light("SUN", (-9, 2, 7), 3.2, (1, .78, .42), .04, (0, 6, 0))
    M.key(.9, (0, 1, 1.1))

    def anim(t, lt, u):
        k = ease(seg(u, .52, .66))
        s = math.sin(lt * 3)
        bu(T, t, lt, b, 0, 1.1, .1, look=(.7 * math.sin(lt * 2.4) * (1 - k), .1), wide=.9, brow=lerp(-.4, .5, k), tilt=.06 * s, arms=(lerp(1.5, .5, k), 1.6 - .5 * k), blink=lt - 1.1)
        bpy.context.view_layer.update()
        h = bpy.data.objects["b_hand.1"].matrix_world.translation
        AX.location = h + Vector((0, .35 * k - .05, .04))
        AX.rotation_euler = (0, .25 * s * (1 - k), 0)
        cam((lerp(-1.1, .7, ease(u)), lerp(-1.6, -2.1, u), lerp(1.2, 1.9, u)), (.05, 1.6, lerp(1.10, 1.02, u)), 23, roll=lerp(-.07, .05, u))
        return {}
    return anim


def s_sky(S, T):
    """Something came from the sky... and left no crater! A ball of fire draws a line over the morning sky above the wood; a flash; when the smoke is gone, in the middle the trees stand upright like telegraph poles round a small round lake as smooth as a mirror: no hole. The camera goes nearer and nearer to the water."""
    K.world((.06, .055, .030), 1)
    H_.gradient((0, 110, -30), (420, 130), [(0, (.10, .18, .08)), (.28, (.72, .42, .12)), (.42, (.42, .42, .18)), (1, (.05, .17, .14))], 1.)
    K.terrain("gd", R.mat("gdm", (.10, .13, .035), .95, bump=.6, bscale=3, col2=(.17, .12, .035), cscale=.6), (150, 150), 120, lambda x, y: .0, None).location = (0, 30, -.02)
    st, P = forest(620, 9, 30, 3, 54)
    c = (0., 22.)
    for i in range(26):
        a, r = i * 2.4, 3.4 + 2.2 * ((i * .618) % 1)
        K.tube("po", [(c[0] + r * math.cos(a), c[1] + r * math.sin(a), 0), (c[0] + r * math.cos(a) + .05, c[1] + r * math.sin(a), 3 + (i % 4) * .4)], .065, R.mat("trb", (.20, .10, .035), .95), None, [1.3, .4])
    K.prim("cylinder", "wa", R.mat("wat", (.012, .075, .050), .03, coat=1.), None, loc=(c[0], c[1], .02), radius=2.7, depth=.03, vertices=90)
    FB = K.prim("ico_sphere", "fb", K.pbr("fbm", (1, .6, .2), .5, emit=(1, .56, .16), es=9), None, radius=.8, subdivisions=4)
    TL = W.Dots(520, (1, .42, .06), 2.6, "tl")
    SM = W.Dots(1800, (.42, .27, .10), .2, "sm")
    A, A2 = np.random.default_rng(3).random((520, 4)), np.random.default_rng(4).random((1800, 4))
    fl = K.light("POINT", (0, 22, 12), 0, (1, .72, .30), 2.)
    K.light("SUN", (-9, 6, 6), 3.2, (1, .78, .42), .03, (0, 10, 0))
    a0, b0 = Vector((-34, 66, 40)), Vector((0, 22, 12))

    def anim(t, lt, u):
        k = seg(u, .0, .36)
        p = a0.lerp(b0, k)
        ex = seg(u, .36, .50)
        FB.location = p
        q = 1 + 5 * ex
        FB.scale = (q * (1 - ex) + 1e-3,) * 3
        f = A[:, 0] * min(1, k * 3)
        d = (b0 - a0).normalized()
        TL.set(np.column_stack([p[j] - d[j] * 16 * f + (A[:, j + 1] - .5) * (.6 + 2 * f) for j in range(3)]), (.10 + .35 * A[:, 3]) * (1 - A[:, 0]) * (1 - ex) + 1e-5)
        fl.data.energy = 90000 * math.sin(PI * min(1, ex * 1.0)) ** 2 * (ex < 1) + 6000 * k * (ex == 0)
        r = 60 * seg(u, .40, .66)
        st(r if r > 0 else 0, c, lt)
        g = seg(u, .38, .80)
        an = 2 * PI * A2[:, 0]
        rr = 26 * g * (.5 + .5 * A2[:, 1])
        SM.set(np.column_stack([c[0] + rr * np.cos(an), c[1] + rr * np.sin(an), .4 + 4 * A2[:, 2] ** 2]), (.06 + .26 * A2[:, 3] ** 2) * math.sin(PI * g) + 1e-5)
        m = ease(seg(u, .46, 1))
        cam((lerp(3.5, .6, m), lerp(-9, 13.5, m), lerp(3.2, 4.6, m)), (lerp(-2.5 * (1 - k), 0, m), 22, lerp(8.5 - 1.5 * k, .3, m)), 21, roll=lerp(.08, -.05, u))
        return {}
    return anim
