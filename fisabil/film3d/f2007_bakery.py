"""FILM 20, scene 7: the hail bakery.

Lines: 0 B here is the sweets factory! White balls! | 1 Z this is hail, Burghi: keep your head down! (tock, tock, tock) | 2 B how do they make it? | 3 Z a drop freezes, then other drops stick to it, so it grows | 4 B layer over layer, like an onion! | 5 Z exactly: a white layer and a clear layer |
6 B I know why! Because it goes up and down like us! | 7 Z that is what people thought, but it crosses the lift from side to side | 8 B so my old book was wrong! | 9 Z and the biggest one in America was twenty centimetres wide! | 10 B this is not a grain, this is a hat!
"""
import math
import random

try:
    import bpy
    import cast as C
    import clinic as M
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
SOURCES = [(3, 3, "NOAA NSSL"), (5, 5, "NOAA NSSL"), (7, 7, "NOAA NSSL"), (9, 9, "NOAA NSSL")]


def shots(T):
    w, e = T.w, T.we
    return [dict(t0=0, f=live(s_bakery)), dict(t0=w(1) - .3, f=live(s_duck)), dict(t0=e(1) + .15, f=live(s_tock)), dict(t0=w(2) - .3, f=live(s_how)), dict(t0=w(3) - .3, f=live(s_grow)), dict(t0=w(4) - .3, f=live(s_onion)), dict(t0=w(5) - .3, f=live(s_cut)),
            dict(t0=w(6) - .3, f=live(s_iknow)), dict(t0=w(7) - .3, f=live(s_cross)), dict(t0=w(8) - .3, f=live(s_book)), dict(t0=w(9) - .3, f=live(s_biggest)), dict(t0=w(10) - .3, f=live(s_wear))]


def oven(loc, s=1., rot=0.):
    """An oven of ice with a brass mouth; cold green light inside."""
    E = K.empty("ov", loc)
    E.scale, E.rotation_euler.z = (s,) * 3, rot
    I.puff((0, .25, .75), (1.0, .75, .95), "ice", E, 1)
    I.puff((0, .3, 1.55), (.42, .38, .6), "ice", E, 2)
    m = K.pbr("t_ov", (.02, .30, .16), .5, emit=(.03, .60, .28), es=.7)
    K.prim("cylinder", "ov", m, E, loc=(0, -.52, .72), rot=(PI / 2, 0, 0), radius=.36, depth=.06, vertices=60)
    K.prim("torus", "ov", I.GOLD(), E, loc=(0, -.56, .72), rot=(PI / 2, 0, 0), major_radius=.375, minor_radius=.05, major_segments=70)
    return E


def bakery(seed=1, look="cell", k=1.1):
    A.air(look, k)
    I.floor("ice", 60 + seed, flat=4.4)
    for i, (x, y, s) in enumerate(((-3.0, 4.6, 1.15), (0, 5.4, 1.3), (3.1, 4.6, 1.15))):
        oven((x, y, 0), s, -.15 * x / 3)
    I.bank([(-5.6, 6.5, 1.4, 2.1), (5.8, 6.4, 1.6, 2.2), (-1.8, 8.4, 2.6, 2.2), (2.2, 8.6, 2.8, 2.2)], "storm", seed)


def tray(n, r=(.06, .12), seed=1):
    return [I.stone((0, 0, 0), random.Random(seed + i).uniform(*r), i, None, I.FROST(), .25, 4) for i in range(n)]


def s_bakery(S, T):
    """The sweets factory! White balls! Along a brass conveyor out of ovens of ice; white balls roll past, dusted with snow; Burghi, a baker's apron over the uniform, catches one, licks it: his tongue freezes on."""
    bakery(1)
    I.belt(-3.6, 3.6, 1.45, .62)
    H = tray(18, (.08, .13), 3)
    b = I.burghi()
    B = bpy.data.objects["b_body"]
    V.lathe("ap", [(.300, .02), (.310, .10), (.300, .26), (.270, .36)], I.SILK(), B, n=60, sy=.92)
    SN = I.snowdots(260, ((-3, 3), (-.3, 4), (.2, 3.2)), 3)
    ONE = I.stone((0, 0, 0), .11, 40, None, I.FROST(), .25, 4)
    I.key(1.3, (0, .8, 1.))

    def anim(t, lt, u):
        for i, o in enumerate(H):
            x = (i * .42 + lt * .9) % 7.2 - 3.6
            o.location = (x, 1.45 + .14 * math.sin(i * 2.3), .755)
            o.rotation_euler = (.3 * i, x * 7, i)
        SN(lt, -.7, .3)
        s = math.sin(lt * 5)
        k = ease(seg(u, .40, .55))
        bu(T, t, lt, b, lerp(-.7, -.05, ease(seg(u, 0, .35))), .55, lerp(-.35, .12, k), z=.03, look=(lerp(.8, .1, k), -.3), wide=.8, brow=1., nod=.05 + .10 * k, tilt=.08 * s, arms=(1.0 + .2 * s, lerp(1.2, 1.95, k)), blink=lt - 1.6)
        bpy.context.view_layer.update()
        ONE.location = bpy.data.objects["b_hand.1"].matrix_world.translation + Vector((-.02, -.03, .02)) if k > .02 else (0, 0, -5)
        cam((lerp(1.5, -.35, ease(u)), lerp(-2.2, -1.8, u), lerp(1.55, 1.20, u)), (lerp(-.15, .05, u), .8, lerp(.98, 1.05, u)), 23, roll=lerp(.06, -.05, u))
        return {}
    return anim


def fallstones(n, box, seed=1, r=(.03, .07)):
    """Hail that falls and bounces from the floor. set(t)."""
    q = random.Random(seed)
    L = [(I.stone((0, 0, 0), q.uniform(*r), i, None, I.FROST(), .2, 3), q.uniform(*box[0]), q.uniform(*box[1]), q.random(), q.uniform(-1, 1)) for i in range(n)]

    def f(t, k=1.):
        for o, x, y, p, d in L:
            c = (t * .9 + p) % 1
            if c < .5:
                z, dx = 3.6 * (1 - (c / .5) ** 2) + .05, 0
            else:
                g = (c - .5) / .5
                z, dx = .05 + 2.0 * g * (1 - g) * (.6 + .4 * abs(d)), d * g * .8
            o.location = (x + dx, y, z)
            o.rotation_euler = (t * 5 + p * 6, t * 4, 0)
            o.scale = (1e-4 if p > k else 1,) * 3
    return f


def s_duck(S, T):
    """This is hail, keep your head down! Ziad pulls a brass tray over his head like a roof; the first grains hop from it."""
    bakery(2)
    z = I.ziad((-.10, .95, 0), .05)
    TR = K.prim("cylinder", "tr", I.GOLD(), None, radius=.40, depth=.03, vertices=80, bevel=.01)
    K.prim("torus", "tr", I.GOLD(), TR, loc=(0, 0, .02), major_radius=.40, minor_radius=.02, major_segments=80)
    F = fallstones(46, ((-2.2, 2.2), (-.2, 3.0)), 3)
    q = random.Random(2)
    HP = [(I.stone((0, 0, 0), .040, i, None, I.FROST(), .2, 3), q.random(), q.uniform(0, 6.28)) for i in range(10)]
    I.key(1.3, (0, .9, 1.3))

    def anim(t, lt, u):
        F(lt, seg(u, .1, .6))
        s = math.sin(lt * 9)
        k = ease(seg(u, .28, .44))
        zi(T, t, z, (.30, -.20, lerp(1.05, 1.86, k) + .006 * s, -.2, .5), (-.30, -.20, lerp(1.10, 1.86, k) + .006 * s, -.2, .5), ease(seg(u, .02, .15)), yaw=.35 * (1 - k), pitch=lerp(-.25, .05, k), brows=.8, blink=lt - .8, lean=.02)
        c = z.matrix_basis @ Vector((0, -.12, lerp(1.10, 1.93, k)))
        TR.location, TR.rotation_euler = c, (lerp(1.2, .08, k) + .02 * s, .03 * s, 0)
        for o, p, a in HP:
            g = (lt * 1.7 + p) % 1
            on = u > .46
            o.location = c + Vector((math.cos(a) * (.10 + .55 * g), math.sin(a) * (.10 + .4 * g), .05 + 1.5 * g * (.75 - g)))
            o.scale = (1 if on else 1e-4,) * 3
        cam((lerp(-.9, .5, ease(u)), lerp(-1.9, -1.55, u), lerp(1.30, 1.42, u)), (0, .9, lerp(1.30, 1.48, u)), 24, roll=lerp(-.05, .06, u))
        return {}
    return anim


def s_tock(S, T):
    """Tock, tock, tock on a metal head: from above; three stones, three dents of sound, Burghi's eyes jump each time, the third stays on the screw like a cherry."""
    bakery(3)
    b = I.burghi(hat=False)
    H = bpy.data.objects["b_head"]
    HT = [I.stone((0, 0, 0), .10, 50 + i, None, I.FROST(), .25, 4) for i in range(3)]
    F = fallstones(40, ((-2.2, 2.2), (.9, 3.4)), 5)
    RG = [K.prim("torus", "rg", K.pbr("t_rr", (.95, .60, .10), .5, emit=(1, .36, .03), es=.6), None, major_radius=.20, minor_radius=.010, major_segments=60) for _ in range(3)]
    I.key(1.3, (0, .7, 1.2))

    def anim(t, lt, u):
        F(lt)
        hit = [.20, .44, .68]
        j = sum(math.exp(-((u - h) / .035) ** 2) * (u > h - .02) for h in hit)
        bu(T, t, lt, b, 0, .70, .06, z=.03 - .05 * j, look=(.2 * math.sin(lt * 9), .8), wide=.5 + .9 * j, brow=-.5, nod=.02, tilt=.06 * math.sin(lt * 5), arms=(.9 + .8 * j, .9 + .8 * j))
        H.location.z -= .05 * j
        bpy.context.view_layer.update()
        top = H.matrix_world @ Vector((0, 0, .60))
        for i, (o, h, r) in enumerate(zip(HT, hit, RG)):
            a = u - h
            if a < 0:
                o.location = top + Vector((0, 0, 9 * -a))
            elif i < 2:
                g = a * 5
                o.location = top + Vector(((-1) ** i * 1.2 * g, -.5 * g, 1.6 * g - 2.6 * g * g))
            else:
                o.location = top + Vector((0, 0, .02 + .20 * abs(math.sin(a * 30)) * math.exp(-a * 14)))
            o.rotation_euler = (lt * 7 * (a < 0 or i < 2), i, 0)
            g = seg(a, 0, .14)
            r.location, r.scale = top, ((.5 + 2.0 * g) if 0 < g < 1 else 1e-4,) * 3
        cam((lerp(.7, -.4, ease(u)), lerp(-1.7, -1.45, u), lerp(2.25, 1.85, u)), (0, .65, lerp(1.25, 1.35, u)), 24, roll=lerp(-.07, .07, u))
        return {}
    return anim


def s_how(S, T):
    """How do they make it? Burghi, a lump on his head, puts a magnifying glass to the mouth of an oven of ice; through the glass one huge eye; cold green light, his breath freezes on the glass."""
    A.air("cell", 1.1)
    I.floor("ice", 66, flat=3.4)
    oven((.72, 1.55, .30), 1.25, .42)
    I.bank([(-3.4, 4.6, 1.2, 1.9), (3.6, 4.8, 1.3, 1.9), (.0, 6.2, 2.0, 2.2)], "storm", 3)
    b = I.burghi(hat=False)
    H = bpy.data.objects["b_head"]
    ht = I.pillbox(H)
    ht.location, ht.rotation_euler = (.02, 0, .52), (-.05, .28, 0)
    I.stone((0, .0, .50), .13, 9, H, mat("b_teal2", (.0, .36, .40), .25, coat=.8), 0, 4)
    MG = K.empty("mg", (0, 0, 0))
    K.prim("torus", "mg", I.GOLD(), MG, rot=(PI / 2, 0, 0), major_radius=.20, minor_radius=.022, major_segments=60)
    K.prim("uv_sphere", "mg", K.pbr("t_mgl", (.75, .92, .80), .02, coat=1., alpha=.16), MG, scale=(.19, .02, .19), segments=50, ring_count=30)
    K.tube("mg", [(0, 0, -.21), (0, 0, -.36), (0, 0, -.52)], .024, A.WOOD(), MG)
    l = K.light("POINT", (.46, .75, 1.15), 30, (.20, 1, .55), .15)
    SN = I.snowdots(200, ((-.2, 1.2), (.0, 1.2), (.5, 1.9)), 6)
    I.key(1.15, (0, .6, 1.1))

    def anim(t, lt, u):
        s = math.sin(lt * 3)
        l.data.energy = 26 + 9 * math.sin(lt * 11)
        SN(lt, .5, .6)
        k = ease(seg(u, .10, .40))
        bu(T, t, lt, b, lerp(-.62, -.40, k), .45, .45, z=.03, look=(.8, 0), wide=.6 + .8 * k, brow=.5, yaw=.15, nod=.10 * k, tilt=.12 + .04 * s, arms=(.8, lerp(1.2, 2.15, k)), blink=lt - 1.4)
        bpy.context.view_layer.update()
        e = bpy.data.objects["b_eye.1"].matrix_world.translation
        q = bpy.data.objects["b_eye.1"]
        q.scale = tuple(c * (1 + .75 * k) for c in q.scale)
        MG.location = e + Vector((.07, -.13, .0))
        MG.rotation_euler = (0, -.25, .45)
        cam((lerp(1.1, .15, ease(u)), lerp(-1.65, -1.25, u), lerp(1.30, 1.18, u)), (lerp(.05, -.02, u), .5, 1.08), 25, roll=lerp(.06, -.06, u))
        return {}
    return anim


def s_grow(S, T):
    """A drop freezes, then others stick to it, so it grows. Over Ziad's open hands: one drop turns white with a click; from all sides drops fly to it, splash, freeze; the ball swells until he has to hold it with both arms."""
    A.air("cell", 1.15)
    I.floor("ice", 67, flat=3.2)
    I.bank([(-3.6, 4.6, 1.2, 1.9), (3.4, 4.4, 1.3, 1.8), (.1, 6.2, 2.0, 2.2)], "ice", 3)
    z = I.ziad((0, 1.05, 0), .0)
    CR = I.stone((0, 0, 0), 1., 12, None, I.FROST(), .22, 5)
    GS = K.prim("ico_sphere", "gs", K.pbr("t_gc", (.14, .55, .40), .03, coat=1., alpha=.35), None, subdivisions=5)
    n = 420
    q = np.random.default_rng(6)
    d = q.normal(size=(n, 3))
    d[:, 1] = -np.abs(d[:, 1]) * .5 + d[:, 1] * .3
    d /= np.linalg.norm(d, axis=1)[:, None]
    ph, rr = q.random(n), q.uniform(.6, 1.3, n)
    DR = W.Dots(n, (.45, .86, .72), .2, "dr")
    DR.o.data.materials[0] = K.pbr("t_dr", (.36, .78, .64), .04, coat=1., emit=(.26, .80, .58), es=.2)
    I.key(1.3, (0, .9, 1.4))

    def anim(t, lt, u):
        k = ease(seg(u, .26, .90))
        R_ = lerp(.055, .31, k) * (1 + .03 * math.sin(lt * 14) * (0 < k < 1))
        c = Vector((0, .55 - .05 * k, lerp(1.26, 1.00, k) + .02 * math.sin(lt * 2.5)))
        fz = seg(u, .16, .20)
        CR.location, CR.scale = c, (R_ * .97 * fz + 1e-4,) * 3
        GS.location, GS.scale = c, (R_ * (1.02 + .04 * math.sin(lt * 9)),) * 3
        CR.rotation_euler = GS.rotation_euler = (lt * .4, 0, lt * .7)
        g = (ph + lt * .75) % 1
        rad = R_ + (1.55 - R_) * (1 - g) ** 1.2
        on = np.clip((u - .24) / .08, 0, 1) * (1 - np.clip((u - .88) / .06, 0, 1))
        DR.set(np.array(c)[None] + d * rad[:, None] + np.column_stack([0 * g, 0 * g, .12 * np.sin(g * 6 + ph * 9) * (1 - g)]), .017 * rr * on * np.minimum(1, g * 5) + 1e-5)
        s = math.sin(lt * 2.6)
        w = lerp(.13, .30, k)
        zi(T, t, z, (w, -.46, lerp(1.06, .92, k) + .01 * s, -1.4, .2), (-w, -.46, lerp(1.06, .92, k) - .01 * s, -1.4, .2), ease(seg(u, .0, .12)), .5 * seg(u, .7, .9), yaw=.12 * s, pitch=lerp(.22, .0, seg(u, .6, .8)), brows=.5 + .4 * k, blink=lt - 1.4, lean=-.04 * k)
        cam((lerp(.9, -.3, ease(u)), lerp(-1.6, -1.55, u), lerp(1.65, 1.62, u)), (0, .8, lerp(1.32, 1.28, u)), 24, roll=lerp(.05, -.05, u))
        return {}
    return anim


def s_onion(S, T):
    """Layer over layer, like an onion! Burghi has an onion on one claw and a hail stone on the other, compares; from the onion a great tear shoots out of his glass eye."""
    bakery(5)
    b = I.burghi()
    ON = K.empty("on", (0, 0, 0))
    V.lathe("on", [(0, -.13), (.07, -.125), (.135, -.06), (.15, .01), (.115, .09), (.045, .15), (.022, .20), (.028, .27)], K.pbr("t_on", (.62, .25, .035), .3, coat=.6, bump=.2, bscale=20), ON, n=60)
    for i in range(16):
        a = i * PI / 8
        K.tube("on", [(.068 * math.cos(a), .068 * math.sin(a), -.126), (.151 * math.cos(a), .151 * math.sin(a), .01), (.046 * math.cos(a), .046 * math.sin(a), .15)], .0025, mat("t_ol", (.34, .11, .015), .5), ON)
    E, RG = I.halfstone((0, 0, 0), .17)
    TR = [wt for wt in (K.prim("uv_sphere", "tr", K.pbr("t_te", (.40, .84, .68), .03, coat=1.), None, radius=1., segments=26, ring_count=16) for _ in range(9))]
    I.key(1.3, (0, .7, 1.))

    def anim(t, lt, u):
        s = math.sin(lt * 4)
        k = seg(u, .45, .60)
        bu(T, t, lt, b, 0, .62, .05 * s, z=.03, look=(lerp(-.8, .8, seg(u, .22, .34)), .1), wide=.6 + .5 * k, brow=lerp(.7, -1, k), nod=.03, tilt=.10 * s, arms=(2.0 + .10 * s, 2.0 - .10 * s), blink=lt - 2.4)
        bpy.context.view_layer.update()
        ON.location = bpy.data.objects["b_hand.-1"].matrix_world.translation + Vector((-.02, -.03, .16))
        E.location = bpy.data.objects["b_hand.1"].matrix_world.translation + Vector((.02, -.05, .13))
        E.rotation_euler = (0, .2 * s, -.12)
        for i, o in enumerate(TR):
            q = (lt * 1.1 + i / 9) % 1
            sd = -1 if i % 2 else 1
            p = bpy.data.objects["b_eye.%d" % sd].matrix_world.translation
            o.location = p + Vector((sd * (.05 + .50 * q), -.06 - .10 * q, .75 * q - 1.6 * q * q))
            r = .030 * k * (1 - q) ** .4 + 1e-4
            o.scale = (r, r, r * 1.4)
        cam((lerp(-.9, .45, ease(u)), lerp(-1.65, -1.35, u), lerp(1.12, 1.25, u)), (0, .6, lerp(1.10, 1.14, u)), 24, roll=lerp(-.06, .06, u))
        return {}
    return anim


def s_cut(S, T):
    """Exactly: a white layer, a clear layer. Ziad draws a brass saw: the great stone falls in two; the cut turns into the light: white ring, glass ring, white ring, glass ring; his finger counts them from the outside in."""
    A.air("cell", 1.15)
    I.floor("ice", 69, flat=3.2)
    I.bank([(-3.6, 4.6, 1.2, 1.9), (3.4, 4.4, 1.3, 1.8), (.1, 6.2, 2.0, 2.2)], "storm", 3)
    z = I.ziad((-.62, 1.0, 0), .28)
    V.lathe("tb", [(0, .66), (.40, .66), (.41, .62), (.08, .58), (.06, .1), (.26, 0)], A.WOOD(), None, n=70).location = (.40, .80, 0)
    HF = K.empty("hf", (.40, .80, 1.10))
    E, RG = I.halfstone((0, 0, 0), .42, HF, 6)
    BK = I.stone((0, .10, 0), .41, 4, HF, None, .10)
    FR = I.stone((.40, .62, 1.10), .42, 4, None, None, .10)
    import bmesh
    bm = bmesh.new()
    bm.from_mesh(FR.data)
    bmesh.ops.bisect_plane(bm, geom=bm.verts[:] + bm.edges[:] + bm.faces[:], plane_co=(0, 0, 0), plane_no=(0, 1, 0), clear_outer=True)
    bm.to_mesh(FR.data)
    I.key(1.3, (0, .8, 1.3))

    def anim(t, lt, u):
        k = ease(seg(u, .06, .26))
        FR.location = (.40 + .95 * k, .74 - .5 * k, 1.10 - .55 * k ** 2)
        FR.rotation_euler = (0, 1.4 * k, .7 * k)
        HF.rotation_euler = (0, 0, lerp(.0, .18, k) + .16 * math.sin(lt * .9))
        BK.scale = (.93, .8, .93)
        c = seg(u, .34, .86)
        r = lerp(.40, .06, c)
        a = lerp(2.4, 2.9, c)
        p = Vector((.40 + r * math.cos(a), .66, 1.10 + r * math.sin(a)))
        s = math.sin(lt * 2.4)
        zi(T, t, z, A.grip(z, p + Vector((-.05, -.08, 0)), -1.0, .8), (-.36, -.24, 1.12 + .03 * s, -1.1, .3), ease(seg(u, .12, .3)), yaw=.45 - .3 * seg(u, .55, .62) + .25 * seg(u, .74, .8), pitch=.10, brows=.5, blink=lt - 1.0)
        for i, o in enumerate(RG):
            o.location.y = -.03 * math.exp(-((c * 6 - i - .5) / .5) ** 2) * (u > .34)
        cam((lerp(-.8, .35, ease(u)), lerp(-1.75, -1.05, ease(u)), lerp(1.45, 1.25, u)), (lerp(0, .18, u), .8, lerp(1.22, 1.16, u)), 24, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_iknow(S, T):
    """I know why! Because it goes up and down like us! Burghi stands on a bath scale of a trampoline of cloud and bounces up and down beside a stone; both get a white coat with every jump."""
    bakery(7)
    b = I.burghi()
    TP = K.empty("tp", (0, .75, 0))
    K.prim("torus", "tp", I.RED(), TP, loc=(0, 0, .42), major_radius=.95, minor_radius=.055, major_segments=90)
    for i in range(8):
        a = i * PI / 4
        K.tube("tp", [(.95 * math.cos(a), .95 * math.sin(a), .42), (1.0 * math.cos(a), 1.0 * math.sin(a), .2), (1.02 * math.cos(a), 1.02 * math.sin(a), 0)], .030, I.GOLD(), TP)
    N = 30
    X, Y = np.meshgrid(np.linspace(-1, 1, N), np.linspace(-1, 1, N))
    rr = np.maximum(1e-6, np.hypot(X, Y))
    sc = np.maximum(np.abs(X), np.abs(Y)) / rr
    MT = M.sheet("mt", N, N, lambda a, c: (0, 0, 0), mat("t_mt", (.030, .060, .045), .8, bump=.3, bscale=60), TP)
    O = I.stone((0, 0, 0), 1., 14, None, I.FROST(), .25, 5)
    I.key(1.3, (0, .7, 1.3))

    def anim(t, lt, u):
        f = 1.35
        c1, c2 = (lt * f) % 1, (lt * f + .5) % 1
        h1, h2 = 4 * c1 * (1 - c1), 4 * c2 * (1 - c2)
        d1, d2 = max(0, .22 - h1) / .22, max(0, .22 - h2) / .22
        x, y = X * sc * .93, Y * sc * .93
        A.put(MT, np.column_stack([x.ravel(), y.ravel(), (.42 - .20 * d1 * np.exp(-((x + .36) ** 2 + y ** 2) / .10) - .13 * d2 * np.exp(-((x - .45) ** 2 + y ** 2) / .06)).ravel()]))
        s = math.sin(lt * 6)
        bu(T, t, lt, b, -.36, .75, .20 * math.sin(lt * 2), z=.42 + .80 * h1 - .16 * d1, look=(.6, .5 - h1), wide=.9, brow=1., tilt=.10 * s, arms=(1.2 + 1.4 * h1, 1.2 + 1.4 * h1), blink=lt - 1.5)
        R_ = lerp(.12, .25, u)
        O.scale = (R_,) * 3
        O.location = (.45, .75, .42 + R_ * .9 + 1.0 * h2 - .11 * d2)
        O.rotation_euler = (lt * 2, 0, lt)
        cam((lerp(-1.1, .4, ease(u)), lerp(-2.7, -2.4, u), lerp(.95, 1.25, u)), (.02, .75, lerp(1.30, 1.42, u)), 23, roll=lerp(-.06, .06, u))
        return {}
    return anim


def s_cross(S, T):
    """That is what people thought, but it crosses the lift from side to side. The whole picture is one river of amber beads going up; stones wander in from the left, get thick in the middle, leave on the right as big as heads; Ziad in front draws the arc with his arm."""
    A.air("cell", 1.05)
    SH = I.Shaft("storm", r=8., seed=71, front=-9, n=120, span=24, size=(1.5, 2.8), k2="dark")
    WM = I.warm(2200, ((-1.5, 1.5), (1.2, 4.2), (-3, 6)), 7, r=(.012, .030))
    q = random.Random(5)
    ST = [(I.stone((0, 0, 0), 1., i, None, I.FROST(), .25, 4), i / 14, q.uniform(1.6, 3.6), q.uniform(-.7, .9)) for i in range(14)]
    z = I.ziad((-.72, .55, 0), .25)
    I.puff((-.72, .6, -.55), (.9, .8, .56), "storm", None, 2)
    I.key(1.2, (0, .5, 1.4))
    K.light("AREA", (0, 0, -2.), 300, (1, .50, .10), 3, (0, 2, 2)).visible_glossy = False

    def anim(t, lt, u):
        SH.set(lt * 1.5)
        WM(lt, 4.5, .05)
        for o, p, y, dz in ST:
            c = (p + lt * .16) % 1
            x = lerp(-3.8, 3.8, c)
            r = lerp(.045, .30, ease(seg(c, .28, .72)))
            o.location = (x, y, 1.6 + dz + .75 * math.exp(-(x / 1.5) ** 2) + .06 * math.sin(lt * 5 + p * 20))
            o.scale = (r,) * 3
            o.rotation_euler = (lt * 2 + p * 5, lt * 3, 0)
        s = math.sin(lt * 2.4)
        k = ease(seg(u, .30, .80))
        zi(T, t, z, (lerp(-.10, .50, k), -.34, 1.30 + .34 * math.sin(PI * k) + .02 * s, -1.2, .3), (-.36, -.24, 1.10 + .02 * s, -1., .3), ease(seg(u, .10, .26)), yaw=lerp(-.05, .45, k) - .3 * seg(u, .85, .92), pitch=-.05, brows=.6, blink=lt - 1.4)
        cam((lerp(-1.0, .3, ease(u)), lerp(-2.4, -3.4, u), lerp(1.40, 1.55, u)), (.15, 1.2, lerp(1.42, 1.65, u)), 23, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_book(S, T):
    """So my old book was wrong! Burghi has a huge old book open on his knees, tears out one page, folds it to a hat and puts it on the stone; dust."""
    bakery(9)
    b = I.burghi()
    BK = K.empty("bo", (.0, .0, .78))
    lea = mat("t_bk", (.22, .045, .012), .7, bump=.5, bscale=30)
    for s in (-1, 1):
        K.prim("cube", "bo", lea, BK, loc=(s * .30, 0, 0), rot=(0, -s * .14, 0), scale=(.30, .24, .014), size=2, bevel=.008)
        K.prim("cube", "bo", A.PAPER(), BK, loc=(s * .28, -.005, .045), rot=(0, -s * .14, 0), scale=(.265, .225, .034), size=2, bevel=.012)
        for i in range(6):
            K.prim("cube", "bo", A.INK(), BK, loc=(s * .28, .15 - .055 * i, .082), rot=(0, -s * .14, 0), scale=(.20 - .04 * (i == 5), .005, .001), size=2)
    K.prim("cylinder", "bo", A.WOOD(), None, loc=(0, 0, .37), radius=.05, depth=.74, vertices=30)
    PG = M.sheet("pg", 14, 14, lambda a, c: (0, 0, 0), A.PAPER(), None)
    X, Y = np.meshgrid(np.linspace(-1, 1, 14), np.linspace(-1, 1, 14))
    ST = I.stone((.92, .55, .80), .19, 21, None, I.FROST(), .25, 5)
    K.prim("cylinder", "bo", I.GOLD(), None, loc=(.92, .55, .30), radius=.12, depth=.62, vertices=40, bevel=.01)
    F = Q.eyes(ST, .034, .065, -.19, .03)
    DU = I.snowdots(160, ((-.7, .7), (-.4, .4), (.8, 1.7)), 4, (.003, .007), (.80, .62, .30), .2, "du7")
    I.key(1.3, (0, .4, 1.))

    def anim(t, lt, u):
        s = math.sin(lt * 5)
        DU(lt, .3, .2, 1 - .6 * u)
        k1, k2 = ease(seg(u, .34, .46)), ease(seg(u, .54, .74))
        bu(T, t, lt, b, -.05, .42, .10 + .35 * k2, z=.03, look=(.5 * k2, lerp(-.9, .1, k1)), wide=.6 + .4 * k1, brow=lerp(.0, .9, k2), nod=lerp(.24, .0, k1), tilt=.06 * s, arms=(1.15 + .1 * s, lerp(1.15, 2.2, k1) - .3 * k2), blink=lt - 1.1)
        bpy.context.view_layer.update()
        hd = bpy.data.objects["b_hand.1"].matrix_world.translation
        p0 = Vector((.30, 0, .87)).lerp(hd + Vector((.02, -.05, .12)), k1)
        c = p0.lerp(Vector((.92, .53, 1.06)), k2)
        x, y = X.ravel(), Y.ravel()
        # a flat page that folds itself to a paper hat
        fl = np.column_stack([.20 * x, .22 * y * (1 - k1) + .02 * np.sin(x * 5 + lt * 9) * k1, .22 * y * k1])
        ht = np.column_stack([.17 * x * (1 - .5 * (y + 1)) + .0, .07 * np.sign(x + 1e-6) * (1 - np.abs(x)) * (1 - .5 * (y + 1)), .13 * (y + 1)])
        f2 = ease(seg(u, .50, .68))
        A.put(PG, fl * (1 - f2) + ht * f2 + np.array(c)[None])
        cam((lerp(-.9, .75, ease(u)), lerp(-1.85, -1.6, u), lerp(1.70, 1.30, u)), (lerp(.05, .30, u), .35, lerp(1.0, 1.05, u)), 24, roll=lerp(-.06, .05, u))
        return {}
    return anim


def s_biggest(S, T):
    """And the biggest in America was twenty centimetres wide! Ziad opens a velvet case like a jeweller: in it, with lumps like fingers, the queen of hail; a brass rule closes round it; pigeon egg, tennis ball stand small beside."""
    A.air("milk", 1.05)
    I.floor("ice", 75, flat=3.)
    I.bank([(-3.4, 4.4, 1.0, 1.6), (3.4, 4.6, 1.2, 1.7), (0, 6., 1.8, 2.)], "ice", 4)
    z = I.ziad((-.58, 1.0, 0), .26)
    CS = K.empty("cs", (.38, .55, .86))
    V.lathe("tb", [(.0, .84), (.10, .84), (.09, .80), (.07, .1), (.30, 0)], I.GOLD(), None, n=70).location = (.38, .55, 0)
    K.prim("cube", "cs", I.CARP(), CS, loc=(0, 0, .03), scale=(.40, .26, .04), size=2, bevel=.025)
    LD = K.empty("ld", (0, .26, .07), CS)
    K.prim("cube", "cs", I.CARP(), LD, loc=(0, -.26, .02), scale=(.40, .26, .022), size=2, bevel=.02)
    K.prim("torus", "cs", I.GOLD(), CS, loc=(-.12, 0, .075), major_radius=.15, minor_radius=.012, major_segments=60)
    BG = I.stone((-.12, 0, .24), .175, 33, CS, I.FROST(), 1.05, 6)
    SM = [I.stone((.15, .06, .115), .045, 5, CS, I.FROST(), .1, 4), I.stone((.28, -.02, .145), .072, 6, CS, I.FROST(), .2, 4)]
    RL = K.empty("rl", (-.12, -.22, .24), CS)
    K.prim("cube", "rl", I.GOLD(), RL, loc=(0, 0, -.20), scale=(.25, .010, .022), size=2, bevel=.004)
    J = []
    for s in (-1, 1):
        j = K.prim("cube", "rl", I.GOLD(), RL, loc=(s * .24, .05, -.06), scale=(.012, .06, .15), size=2, bevel=.004)
        J.append((j, s))
    l = K.light("SPOT", (.1, -.9, 2.5), 0, (1, .90, .66), .1, (.28, .55, 1.1), angle=26, blend=.5)
    I.key(1.2, (0, .8, 1.3))

    def anim(t, lt, u):
        k = ease(seg(u, .08, .28))
        LD.rotation_euler.x = -1.95 * k
        l.data.energy = 170 * k
        BG.rotation_euler.z = lt * .6
        BG.scale = (max(1e-3, seg(k, .3, .8)),) * 3
        c = ease(seg(u, .40, .62))
        for j, s in J:
            j.location.x = s * lerp(.25, .195, c)
        s = math.sin(lt * 2.4)
        zi(T, t, z, A.grip(z, (.02, .42, lerp(1.0, 1.42, k) + .02 * s), -1.2, .3), (-.38, -.24, 1.14 + .03 * s, -1.3, .2), ease(seg(u, .0, .10)), yaw=.42 - .32 * seg(u, .55, .65), pitch=.10, brows=.8, blink=lt - 1.7)
        cam((lerp(1.0, .1, ease(u)), lerp(-1.7, -1.05, ease(u)), lerp(1.70, 1.42, u)), (lerp(.05, .14, u), .75, lerp(1.20, 1.18, u)), 24, roll=lerp(.05, -.05, u))
        return {}
    return anim


def s_wear(S, T):
    """This is not a grain, this is a hat! Burghi puts the queen of hail on his head: it is too heavy, his spring neck squeezes together with a groan, his eyes look out from under; he models like a fashion star."""
    bakery(11)
    b = I.burghi(hat=False)
    H = bpy.data.objects["b_head"]
    BG = I.stone((0, 0, 0), .36, 33, None, I.FROST(), .95, 6)
    BND = K.prim("torus", "bd", I.RED(), BG, loc=(0, 0, -.16), scale=(1, .95, 1), major_radius=.335, minor_radius=.035, major_segments=70)
    F = fallstones(26, ((-2.4, 2.4), (1.4, 3.6)), 9)
    I.key(1.35, (0, .7, 1.2))

    def anim(t, lt, u):
        F(lt)
        k = ease(seg(u, .06, .28))
        q = ease(seg(u, .28, .40)) * (1 + .3 * math.sin(lt * 22) * math.exp(-max(0, u - .34) * 16))
        s = math.sin(lt * 4)
        tw = 2 * PI * ease(seg(u, .55, .85))
        bu(T, t, lt, b, 0, .65, .10 * s + tw, z=.03, look=(.4 * s, .7 * (1 - q)), wide=.7, brow=lerp(-.4, 1., seg(u, .45, .55)), nod=.04, tilt=.10 * s * q, arms=(lerp(2.4, 1.2 + .4 * s, seg(u, .32, .45)), lerp(2.4, 2.0, seg(u, .32, .45))), blink=lt - 2.2)
        H.location.z -= .14 * q
        bpy.context.view_layer.update()
        BG.location = H.matrix_world @ Vector((0, .0, lerp(1.1, .68, k)))
        BG.rotation_euler = (0, .10 * s * q, b.rotation_euler.z + .4)
        cam((lerp(-.8, .4, ease(u)), lerp(-2.1, -1.75, u), lerp(1.25, 1.18, u)), (0, .65, lerp(1.22, 1.18, u)), 23, roll=lerp(-.06, .06, u))
        return {}
    return anim
