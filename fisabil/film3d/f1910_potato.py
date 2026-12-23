"""FILM 19, scene 10: the potato smugglers.

Lines: 0 B Ziad! This plant is greener than it should be! | 1 Z and it stands near the house of the scientists; come, let us dig | (digging) 2 B potatoes?! And do potatoes swim? | 3 Z no; and they did not come with the wind; a person planted them | 4 B these are the smugglers! Who are they? | 5 Z boys from a near island; they came in a boat with left-over potatoes |
6 B this is a great crime! And... have they got salt? | 7 Z the scientists took them all out; people plant nothing here | 8 B why? Potatoes hurt nobody! | 9 Z because this place is an open book; we read in it how life begins alone | 10 B and the potatoes... a spelling mistake!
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
SOURCES = [(1, 1, "Now I Know"), (3, 3, "Now I Know"), (5, 5, "Christian Science Monitor"), (7, 7, "Christian Science Monitor")]


def shots(T):
    w, e = T.w, T.we
    return [dict(t0=0, f=live(s_green)), dict(t0=w(1) - .3, f=live(s_hut)), dict(t0=e(1) + .25, f=live(s_dig)), dict(t0=w(2) - .3, f=live(s_spuds)), dict(t0=w(3) - .3, f=live(s_swim)), dict(t0=w(4) - .3, f=live(s_line)), dict(t0=w(5) - .3, f=live(s_boat)),
            dict(t0=w(6) - .3, f=live(s_salt)), dict(t0=w(7) - .3, f=live(s_out)), dict(t0=w(8) - .3, f=live(s_hug)), dict(t0=w(9) - .3, f=live(s_book)), dict(t0=w(10) - .3, f=live(s_rubber))]


def s_green(S, T):
    """This plant is greener than it should be! A row of lush plants on black ground, straight as soldiers; Burghi holds a colour card beside a leaf, bends down with suspicion."""
    h = I.lava(look="sea", k=1.55, seed=71, amp=.05, clear=2.2)
    P = [I.sprout((-1.35 + .58 * i, .75 + .05 * (i % 2), h(-1.35 + .58 * i, .75)), 1.55 + .1 * (i % 2)) for i in range(5)]
    b = I.burghi()
    CD = K.empty("cd", (0, 0, 0))
    for i, c in enumerate(((.30, .34, .10), (.16, .32, .06), (.06, .26, .04), (.02, .14, .05), (.60, .50, .12))):
        e = K.empty("cd", (0, .003 * i, 0), CD)
        e.rotation_euler.y = -.9 + .42 * i
        K.prim("cube", "cd", R.mat("cd%d" % i, c, .6), e, loc=(0, 0, .19), scale=(.050, .002, .16), size=2, bevel=.002)
        K.prim("cube", "cd", A.CREAM(), e, loc=(0, -.003, .07), scale=(.050, .001, .035), size=2)
    I.key(1.4, (0, 1.2, 1.0))

    def anim(t, lt, u):
        s = math.sin(lt * 2.6)
        for i, (E, lv) in enumerate(P):
            E.rotation_euler = (0, .05 * math.sin(lt * 1.9 + i), i * .9)
        x = lerp(-.45, .10, ease(u))
        bu(T, t, lt, b, x, 1.45, -.10, z=h(x, 1.45) + .03, look=(-.3, -.7), wide=.4, brow=-.7, nod=.30, tilt=.12 * s, arms=(1.65, 1.1), blink=lt - 1.4)
        bpy.context.view_layer.update()
        CD.location, CD.rotation_euler = bpy.data.objects["b_hand.-1"].matrix_world.translation + Vector((0, -.05, .02)), (.2, .15 * s, 0)
        cam((lerp(-1.0, .55, ease(u)), lerp(-1.05, -.75, u), lerp(.95, 1.10, u)), (lerp(-.20, .02, u), 1.2, lerp(.76, .82, u)), 23, roll=lerp(-.06, .05, u))
        return {}
    return anim


def s_hut(S, T):
    """It stands near the house of the scientists; come, let us dig. The little green hut with its red roof and one lit window under the dead craters; Ziad puts a spade over his shoulder and waves us on."""
    h = I.lava(look="sea", k=1.6, seed=72, amp=.07, clear=2.4, up=lambda x, y: I.cones(x, y, .9))
    I.hut((1.5, 5.4, h(1.5, 5.4) - .05), -.25)
    P = [I.sprout((.55 + .55 * i, 3.5, h(.5 + .55 * i, 3.5)), 1.7) for i in range(4)]
    z = I.ziad((-.55, 1.7, h(-.55, 1.7) + .01), .15)
    SP = K.empty("sp", (0, 0, 0))
    K.tube("sp", [(0, 0, -.55), (0, 0, .35)], .018, A.WOOD(), SP)
    K.tube("sp", [(-.07, 0, .36), (.07, 0, .36)], .018, A.WOOD(), SP)
    K.prim("cube", "sp", A.STEEL(), SP, loc=(0, 0, -.70), scale=(.10, .012, .15), size=2, bevel=.01)
    I.key(1.5, (0, 2, 1.3))

    def anim(t, lt, u):
        s = math.sin(lt * 2.4)
        k = ease(seg(u, .45, .62))
        zi(T, t, z, (.44 - .1 * k, -.30, 1.20 + .22 * k + .06 * math.sin(lt * 7) * k, -1.3, .8), (-.24, -.24, 1.24 + .02 * s, .3, .2), 1., yaw=.45 - .4 * ease(seg(u, .4, .55)), brows=.4, blink=lt - 1.2)
        bpy.context.view_layer.update()
        SP.location = z.matrix_basis @ Vector((-.26, -.12, 1.42 + .02 * s))
        SP.rotation_euler = (2.45, 0, .2)
        for i, (E, lv) in enumerate(P):
            E.rotation_euler = (0, .05 * math.sin(lt * 1.9 + i), i * .9)
        cam((lerp(-1.2, .30, ease(u)), lerp(-1.55, -1.15, u), lerp(1.65, 1.40, u)), (lerp(.15, .05, u), 2.6, lerp(1.15, 1.18, u)), 22, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_dig(S, T):
    """Digging: from inside the hole, looking up at the sky: earth flies, Burghi's face over the rim, claws; one golden round thing after the other flies past us."""
    I.air("sea", 1.7)
    n, m_ = 80, 30
    P = []
    for j in range(m_):
        q = j / (m_ - 1)
        for i in range(n):
            a = 2 * PI * i / n
            r = .62 + .5 * q ** 2 + .07 * K.fbm(math.cos(a) * 2.5, math.sin(a) * 2.5 + q * 3, 3, 4)
            P.append((r * math.cos(a), r * math.sin(a), 1.5 * q))
    K.mesh("hl", P, [(j * n + i, (j + 1) * n + i, (j + 1) * n + (i + 1) % n, j * n + (i + 1) % n) for j in range(m_ - 1) for i in range(n)], I.LAVA(), None)
    K.terrain("tp", I.LAVA(), (14, 14), 120, lambda x, y: 1.48 + .12 * K.fbm(x, y, 3, 4) - 6 * (math.hypot(x, y) < 1.05), None)
    b = I.burghi()
    PT = [I.potato(None, .10, i) for i in range(9)]
    EA = W.Dots(1300, (.085, .062, .038), .0, "ea")
    d = np.random.default_rng(3).random((1300, 6))
    K.light("AREA", (.3, -.6, 2.4), 60, (1, .92, .7), 1.2, (0, .6, 1.8)).visible_glossy = False
    K.light("POINT", (0, -.1, .3), 10, (1, .86, .6), .3)

    def anim(t, lt, u):
        s = math.sin(lt * 10)
        bu(T, t, lt, b, .06 * s, 1.45, .06 * s, z=1.40, look=(.1 * s, -.8), wide=1.0, brow=.5, nod=.62, tilt=.12 * math.sin(lt * 5), arms=(1.0 + .5 * s, 1.0 - .5 * s), blink=9)
        for i, o in enumerate(PT):
            g = (lt * 1.05 + i / 9) % 1
            a = i * 2.4
            o.location = (.28 * math.cos(a) * (1 + g), .30 + .25 * math.sin(a), .25 + 3.4 * g - 1.9 * g * g)
            o.rotation_euler = (9 * g + i, 7 * g, i)
        g = (d[:, 0] + lt * 1.3) % 1
        a = 6.283 * d[:, 1]
        r = (.10 + .75 * g * d[:, 2])
        EA.set(np.column_stack([r * np.cos(a), .35 + r * np.sin(a), .1 + (2.6 + 1.2 * d[:, 3]) * g - 2.4 * g * g]), .004 + .014 * d[:, 4] ** 2)
        cam((lerp(-.22, .16, u), lerp(-.28, -.22, u), .12), (.02, lerp(.62, .70, u), lerp(1.55, 1.7, u)), 17, roll=lerp(-.14, .12, u))
        return {}
    return anim


def s_spuds(S, T):
    """Potatoes?! And do potatoes swim? Burghi pulls the plant out with all its potatoes, like a bunch of balloons upside down; one drops on his cap: tock."""
    h = I.lava(look="sea", k=1.55, seed=74, amp=.06, clear=2)
    b = I.burghi()
    E, lv = I.tuber(7, .10, 3)
    PT = I.potato(None, .085, 9)
    HP = M.chunk(None, .42, 3, I.LAVA(), .45, 5)
    HP.location = (.55, .95, .05)
    CR = W.Dots(900, (.050, .042, .030), .0, "cr")
    d = np.random.default_rng(3).random((900, 5))
    I.key(1.4, (0, 1, 1.1))

    def anim(t, lt, u):
        s = math.sin(lt * 2.7)
        k = ease(seg(u, .0, .18))
        hit = max(0, u - .55) * 3
        bu(T, t, lt, b, .12, 1.20, .12 + .1 * s, z=h(.1, 1.2) + .03, look=(-.6, .3), wide=1.1, brow=.8, tilt=.08 * s + .12 * math.exp(-hit * 3) * (hit > 0), nod=.10 * math.exp(-hit * 4) * (hit > 0), arms=(lerp(1.4, 2.35, k), 1.2), blink=lt - 1.8)
        bpy.context.view_layer.update()
        p = bpy.data.objects["b_hand.-1"].matrix_world.translation
        E.location, E.rotation_euler = p + Vector((-.02, -.05, -.06)), (.05 * s, .14 * math.sin(lt * 3.3), .4 * s)
        g = seg(u, .38, .55)
        q = max(0, u - .55) * 2.4
        PT.location = Vector((.12, 1.12, 2.35 - .72 * g * g)) if q <= 0 else Vector((.12 + .55 * q, 1.12 - .5 * q, 1.63 + .75 * q - 2.6 * q * q))
        PT.rotation_euler = (3 * g + 9 * q, 0, 2 * q)
        gg = np.clip(lt * .9 - 1.2 * d[:, 0], 0, 1)
        CR.set(np.column_stack([p.x + .30 * (d[:, 1] - .5), p.y - .05 + .2 * (d[:, 2] - .5), p.z - .35 - 1.6 * gg * gg]), (.004 + .012 * d[:, 3] ** 2) * (gg > 0) * (gg < .75) + 1e-5)
        cam((lerp(-.95, .45, ease(u)), lerp(-1.15, -.85, u), lerp(1.0, 1.2, u)), (-.06, 1.1, lerp(1.10, 1.14, u)), 24, roll=lerp(-.07, .06, u))
        return {}
    return anim


def s_swim(S, T):
    """No; and they did not come with the wind. A potato with a swimming ring and goggles tries to swim and sinks like a stone; another with a small parachute falls past like a stone; plop."""
    tick, sh = I.sea(.10, look="sea", k=1.6, w=12)
    def face(e, sc=1.):
        for q in (-1, 1):
            K.prim("uv_sphere", "pe", A.CREAM(), e, loc=(q * .11 * sc, -.27 * sc, .10 * sc), scale=(.085 * sc, .05 * sc, .10 * sc), segments=30, ring_count=18)
            K.prim("uv_sphere", "pe", A.BLACK(), e, loc=(q * .11 * sc, -.315 * sc, .09 * sc), scale=(.035 * sc, .02 * sc, .045 * sc), segments=20, ring_count=12)
        K.prim("uv_sphere", "pe", A.BLACK(), e, loc=(0, -.315 * sc, -.08 * sc), scale=(.04 * sc, .02 * sc, .05 * sc), segments=20, ring_count=12)
    P1, P2 = K.empty("p1", (0, 0, 0)), K.empty("p2", (0, 0, 0))
    for P_, sd in ((P1, 3), (P2, 6)):
        I.potato(P_, .32, sd)
        face(P_)
    for i in range(10):
        a0 = i * PI / 5
        K.tube("rg", [(.40 * math.cos(a0 + j * PI / 25), .40 * math.sin(a0 + j * PI / 25), -.04) for j in range(6)], .10, (I.VERM, I.YEL)[i % 2](), P1)
    for q in (-1, 1):
        K.prim("torus", "gg", I.GOLD(), P1, loc=(q * .11, -.31, .10), rot=(PI / 2, 0, 0), major_radius=.105, minor_radius=.018, major_segments=40)
    v, f, n = [], [], 40
    for j in range(12):
        q = j / 11 * 1.35
        for i in range(n):
            a = 2 * PI * i / n
            r = .95 * math.sin(q) * (1 + .03 * math.cos(8 * a) * q)
            v.append((r * math.cos(a), r * math.sin(a), 1.35 + .85 * math.cos(q)))
    CH = K.mesh("ch", v, [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for j in range(11) for i in range(n)], I.VERM(), P2)
    CH.data.materials.append(I.YEL())
    for p in CH.data.polygons:
        p.material_index = (p.index % n) // 5 % 2
    for i in range(8):
        a = i * PI / 4
        K.tube("st", [(.90 * math.cos(a), .90 * math.sin(a), 1.55), (.1 * math.cos(a), .1 * math.sin(a), .25)], .007, A.CREAM(), P2)
    SP = W.Dots(2600, (.74, .80, .58), .25, "sp")
    d = np.random.default_rng(3).random((2600, 6))
    I.key(1.5, (0, 3, 1.4))

    def anim(t, lt, u):
        tick(t)
        s = math.sin(lt * 9)
        k = ease(seg(u, .30, .50))
        P1.location = (-1.05, 3.4, sh(-1.05, 3.4, t) + .22 + .04 * s - 1.6 * k)
        P1.rotation_euler = (.12 * s, .15 * math.cos(lt * 9), .25)
        g = seg(u, .28, .72)
        P2.location = (1.15 + .15 * math.sin(lt * 3), 4.0, lerp(3.9, -1.0, g ** 1.5))
        P2.rotation_euler = (0, .18 * math.sin(lt * 4), -.2 + lt * .4)
        PP, Z = [], []
        for j, (t1, x, y) in enumerate(((.36, -1.05, 3.4), (.62, 1.15, 4.0))):
            q = d[j * 1300:(j + 1) * 1300]
            c = np.clip((u - t1) * 3.0 - .2 * q[:, 0], 0, 1.3)
            a = 6.283 * q[:, 1]
            r = .2 + (.3 + .9 * q[:, 2]) * c
            PP.append(np.column_stack([x + r * np.cos(a), y + r * np.sin(a), (1.5 + 2.0 * q[:, 3]) * c - 2.6 * c * c]))
            Z.append((.005 + .018 * q[:, 4] ** 2) * (c > 0) + 1e-5)
        SP.set(np.concatenate(PP), np.concatenate(Z))
        cam((lerp(-.9, .65, ease(u)), lerp(-1.1, -.8, u), lerp(1.0, 1.35, u)), (.05, 3.6, lerp(1.10, .85, u)), 18, roll=lerp(-.05, .06, u))
        return {}
    return anim


def boys():
    """The three boys from the near island: striped jumpers, wool hats, rubber boots; about 1 m."""
    B_ = [A.Man((0, 0, 0), 0, c, skin=k, hat=ht, beard=None, s=sz, pants=(.035, .055, .045)) for c, k, ht, sz in (((.62, .33, .03), (.48, .25, .13), "cap", .80), ((.45, .06, .02), (.46, .23, .12), None, .70), ((.05, .24, .13), (.50, .27, .14), "ear", .62))]
    for m_ in B_:
        for j in range(3):
            K.prim("torus", "bj", A.CREAM(), m_.E, loc=(0, 0, .74 + .15 * j), scale=(1, .82, 1), major_radius=(.268, .250, .212)[j], minor_radius=.016, major_segments=50)
    return B_


def s_line(S, T):
    """These are the smugglers! Who are they? A police line-up: against a wall with height lines stand three potatoes with moustaches and dark glasses, holding number boards; Burghi points a lamp at them."""
    I.air("mist", 1.3)
    K.prim("cube", "fl", A.WOOD(), None, loc=(0, 3, -.05), scale=(6, 5, .05), size=2)
    K.prim("cube", "wl", A.CREAM(), None, loc=(0, 3.3, 1.8), scale=(5, .05, 2.0), size=2)
    for i in range(8):
        K.prim("cube", "ln", A.INK() if i % 2 else I.OFFI(), None, loc=(0, 3.24, .3 + .28 * i), scale=(5, .01, .007 if i % 2 else .016), size=2)
    PS = []
    for i, (x, r) in enumerate(((-.95, .40), (.10, .52), (1.10, .34))):
        E = K.empty("pp", (x, 2.55, .22 + r))
        o = I.potato(E, r, i + 4)
        o.scale = (.86, .8, 1.2)
        for q in (-1, 1):
            if i == 1:
                K.prim("cylinder", "gl", A.BLACK(), E, loc=(q * .17 * r / .5, -.86 * r, .42 * r), rot=(PI / 2, 0, 0), radius=.28 * r, depth=.03, vertices=40, bevel=.006)
            else:
                K.prim("uv_sphere", "gl", A.CREAM(), E, loc=(q * .26 * r, -.74 * r, .42 * r), scale=(.20 * r, .13 * r, .24 * r), segments=26, ring_count=16)
                K.prim("uv_sphere", "gl", A.BLACK(), E, loc=(q * .26 * r - .02, -.87 * r, .42 * r), scale=(.08 * r, .05 * r, .10 * r), segments=20, ring_count=12)
            K.tube("ms", [(0, -.86 * r, .02 * r), (q * .22 * r, -.90 * r, .06 * r), (q * .48 * r, -.80 * r, .16 * r)], .07 * r, R.mat("mst", (.07, .035, .015), .9, bump=.8, bscale=40), E, [1.1, 1, .15])
            K.tube("lg", [(q * .30 * r, 0, -.9 * r), (q * .32 * r, -.04, -r - .22 + .03)], .028, A.BLACK(), E)
            K.prim("uv_sphere", "lg", I.VERM(), E, loc=(q * .32 * r, -.09, -r - .19), scale=(.06, .11, .045), segments=24, ring_count=14)
        K.prim("cube", "nb", A.BLACK(), E, loc=(0, -.98 * r, -.42 * r), scale=(.40 * r, .012, .20 * r), size=2, bevel=.006)
        for j in range(i + 1):
            K.prim("cube", "nb", I.YEL(), E, loc=((j - i / 2) * .20 * r, -.98 * r - .016, -.42 * r), scale=(.030 * r, .004, .12 * r), size=2)
        PS.append(E)
    b = I.burghi()
    K.light("SPOT", (-.9, .2, 2.0), 260, (1, .88, .58), .1, (.1, 2.6, .9), angle=62, blend=.35)
    K.light("AREA", (0, -1.2, 3.0), 120, (.8, 1, .8), 2, (0, 1.6, 1)).visible_glossy = False

    def anim(t, lt, u):
        for i, E in enumerate(PS):
            E.rotation_euler = (0, .05 * math.sin(lt * 2.4 + i * 2), -.12 * (i - 1) + .1 * math.sin(lt * 1.3 + i))
            E.location.z = .22 + (.40, .52, .34)[i] + .02 * abs(math.sin(lt * 7 + i)) * (i == 2)
        x = lerp(-1.35, -.55, ease(u))
        bu(T, t, lt, b, x, 1.05, PI - .5 + .7 * seg(u, .62, .78), z=0.02, look=(.5, .1), wide=.4, brow=-.9, nod=.05, tilt=.08 * math.sin(lt * 3), arms=(1.0, 2.0 + .2 * math.sin(lt * 6)), blink=lt - 1.2)
        cam((lerp(.85, -.10, ease(u)), lerp(-1.6, -1.35, u), lerp(1.25, 1.55, u)), (lerp(-.05, .05, u), 2.4, lerp(.95, 1.0, u)), 22, roll=lerp(.06, -.05, u))
        return {}
    return anim


def s_boat(S, T):
    """Boys from a near island; they came in a boat with left-over potatoes. Moon night: three boys row toward the dark island; one has a potato for a telescope? A lantern, a sack; they duck when the beam of the hut sweeps over them."""
    tick, sh = I.sea(.13, look="pre", k=2.6, w=14, col=(.012, .075, .055))
    E = K.empty("bt", (0, 3.4, 0))
    HL = mathull(E)
    B_ = boys()
    for m_, (x, y, r) in zip(B_, ((-.72, 0, -PI / 2 - .3), (.02, .05, -PI / 2), (.78, 0, -PI / 2 + .3))):
        m_.E.parent = E
        m_.E.location, m_.E.rotation_euler.z = (x, y, -.22), r + PI / 2 + .1
    SK = M.chunk(E, .30, 4, R.mat("sck", (.42, .27, .11), .95, bump=.8, bscale=50), .85, 5)
    SK.location = (.42, -.18, .28)
    for i in range(6):
        I.potato(E, .075, i, (.36 + .08 * (i % 3), -.20 + .06 * (i // 3), .56 + .03 * (i % 2)))
    LT = K.empty("lt", (-1.15, 0, .95), E)
    K.prim("cylinder", "lt", K.pbr("lte", (1, .7, .3), .3, emit=(1, .55, .13), es=3.5), LT, radius=.055, depth=.13, vertices=30)
    for z_ in (-.08, .08):
        K.prim("cylinder", "lt", A.BRASS(), LT, loc=(0, 0, z_), radius=.075, depth=.03, vertices=30, bevel=.006)
    l = K.light("POINT", (0, 0, 0), 42, (1, .60, .22), .1)
    OA = [K.tube("oa", [(0, 0, .75), (0, q * .9, .35), (0, q * 1.7, .02)], .028, A.WOOD(), E, [.8, 1, 1.6]) for q in (-1, 1)]
    IS = K.terrain("is", I.LAVA(), (26, 14), 170, lambda x, y: 3.0 * math.exp(-((x - 4) ** 2 + y * y) / 9) + 2.3 * math.exp(-((x + 3) ** 2 + y * y) / 8) + .3 * K.fbm(x, y, 3, 4) * math.exp(-(x * x + y * y) / 50) - .5, None)
    IS.location = (0, 24, 0)
    MO = K.prim("uv_sphere", "mo", K.pbr("moon", (1, .92, .66), .6, emit=(1, .84, .50), es=1.6), None, loc=(-7, 40, 11), radius=1.5, segments=50, ring_count=30)
    K.light("SPOT", (-4, 14, 9), 5200, (.80, 1, .80), .6, (0, 3, .4), angle=30, blend=.7)
    K.light("AREA", (1.5, -1.6, 2.6), 60, (.70, 1, .85), 1.8, (0, 3.2, .8)).visible_glossy = False

    def anim(t, lt, u):
        tick(t)
        s, c = math.sin(lt * 2.8), math.cos(lt * 2.8)
        E.location = (lerp(-.35, .35, u), lerp(3.1, 3.9, u), sh(0, 3.4, t) + .06)
        E.rotation_euler = (.05 * math.sin(lt * 1.7), .06 * math.sin(lt * 1.3), .35 + .04 * s)
        for q, o in zip((-1, 1), OA):
            A.pts(o, [Vector((.10 * s, q * .10, .78)), Vector((-.02, q * .72, .52)), Vector((-.38 * s, q * 1.75, .05 + .22 * c))])
        for i, m_ in enumerate(B_):
            dk = ease(seg(u, .55, .65)) * (1 - ease(seg(u, .82, .92)))
            m_.E.location.z = -.22 - .26 * dk
            m_.look(.4 * math.sin(lt * 1.5 + i), .3, 1 if (lt + i) % 2.9 > .12 else .08, .5 * (i == 1) * abs(s))
            if i == 1:
                for q in (-1, 1):
                    m_.arm(q, (q * .14, -.42 + .08 * s, .98))
            elif i == 2:
                m_.arm(1, (.12, -.24, 1.40 if u > .3 else .9))
                m_.arm(-1, (-.2, -.3, .95))
            else:
                m_.arm(-1, (-.1, -.35, 1.05))
                m_.arm(1, (.2, -.3, .9))
        bpy.context.view_layer.update()
        l.location = LT.matrix_world.translation + Vector((0, -.12, 0))
        cam((lerp(1.5, -.8, ease(u)), lerp(-1.3, -.7, u), lerp(1.15, 1.5, u)), (lerp(.05, .0, u), 4, lerp(.98, 1.08, u)), 21, roll=lerp(.05, -.05, u))
        return {}
    return anim


def mathull(E):
    """A small rowing boat along x, 3 long, rim at z .45."""
    v, n, m = [], 34, 13
    for j in range(n):
        q = 2 * j / (n - 1) - 1
        w = .62 * max(.03, 1 - abs(q) ** 2.6) ** .7
        for i in range(m):
            a = PI * i / (m - 1)
            v.append((1.55 * q, -w * math.cos(a), .45 + .16 * q * q - .62 * math.sin(a) ** .7))
    o = K.mesh("bo", v, [(j * m + i, j * m + i + 1, (j + 1) * m + i + 1, (j + 1) * m + i) for j in range(n - 1) for i in range(m - 1)], I.VERM(), E)
    o.modifiers.new("t", "SOLIDIFY").thickness = .045
    for i in (0, m - 1):
        K.tube("bo", [v[j * m + i] for j in range(0, n, 3)] + [v[(n - 1) * m + i]], .035, A.CREAM(), E)
    return o


def s_salt(S, T):
    """This is a great crime! And... have they got salt? Burghi holds a potato like evidence, stern; looks left, right; bends to us; behind his back a steaming pot, a fork behind the ear."""
    h = I.lava(look="lemon", k=1.35, seed=75, clear=2)
    b = I.burghi()
    PO = V.lathe("po", [(0, .02), (.30, .02), (.34, .08), (.34, .42), (.37, .44), (.345, .44), (.315, .42), (.31, .10), (0, .06)], A.STEEL(), None, n=70)
    PO.location = (.95, 2.0, h(.95, 2.) + .22)
    FI = W.Dots(600, (1, .18, .01), 1.4, "fi")
    ST = W.Dots(900, (.72, .68, .50), .2, "st")
    d = np.random.default_rng(3).random((900, 5))
    for i in range(6):
        I.potato(None, .11, i, (.95 + .18 * math.cos(i), 2.0 + .18 * math.sin(i), h(.95, 2.) + .64))
    P = I.potato(None, .12, 9)
    F = K.empty("fo", (.33, -.02, .30), bpy.data.objects["b_head"])
    F.rotation_euler = (1.2, 0, .3)
    K.tube("fo", [(0, 0, -.18), (0, 0, .08)], .012, A.STEEL(), F)
    for i in range(3):
        K.tube("fo", [(0, 0, .08), ((i - 1) * .025, 0, .11), ((i - 1) * .025, 0, .20)], .007, A.STEEL(), F)
    I.key(1.4, (0, 1, 1.2))

    def anim(t, lt, u):
        k = ease(seg(u, .55, .72))
        s = math.sin(lt * 5)
        lk = math.sin((u - .42) * 40) * (.42 < u < .58)
        bu(T, t, lt, b, .0 - .05 * k, 1.15 - .18 * k, -.05, z=h(0, 1.1) + .03, look=(.9 * lk, .1), wide=.3 + .5 * k, brow=lerp(-1., .6, k), nod=.12 * k, tilt=.16 * k, arms=(1.75 + .06 * s, lerp(1.0, 1.7, k)), blink=lt - 1.1)
        bpy.context.view_layer.update()
        P.location = bpy.data.objects["b_hand.-1"].matrix_world.translation + Vector((0, -.05, .10))
        P.rotation_euler = (0, 0, lt)
        g = (d[:, 0] + lt * .6) % 1
        ST.set(np.column_stack([.95 + .3 * (d[:, 1] - .5) * (1 + g) + .06 * np.sin(6 * g + lt), 2.0 + .3 * (d[:, 2] - .5), h(.95, 2.) + .75 + .9 * g]), (.004 + .014 * g) * (1 - g) + 1e-5)
        q = d[:600]
        g = (q[:, 0] + lt * 1.6) % 1
        FI.set(np.column_stack([.95 + .5 * (q[:, 1] - .5) * (1 - .4 * g), 1.9 + .4 * (q[:, 2] - .5), h(.95, 2.) + .02 + .30 * g]), (.006 + .014 * q[:, 3]) * (1 - g) + 1e-5)
        cam((lerp(-.90, .30, ease(u)), lerp(-1.1, -.80, u), lerp(1.25, 1.12, u)), (.10, 1.2, lerp(1.04, 1.06, u)), 24, roll=lerp(-.07, .06, u))
        return {}
    return anim


def s_out(S, T):
    """The scientists took them all out; people plant nothing here. Three scientists with tweezers and sacks pull plant after plant in a row, pop, pop; behind them only black ground; Ziad carries the last bucket."""
    h = I.lava(look="sea", k=1.6, seed=76, amp=.05, clear=3)
    MS = [A.Man((0, 0, 0), 0, c, hat=ht, beard=bd, glasses=g, s=1.) for c, ht, bd, g in (((.10, .24, .15), "cap", (.42, .20, .05), True), ((.55, .30, .04), None, (.12, .06, .02), False), ((.45, .10, .03), "ear", None, True))]
    PL = [I.tuber(5, .085, i) for i in range(6)]
    z = I.ziad((1.25, 2.9, h(1.25, 2.9) + .01), -.35)
    BK = V.lathe("bk", [(0, 0), (.15, 0), (.20, .34), (.215, .345), (.195, .34), (.145, .02)], A.STEEL(), None, n=50)
    HN = K.tube("bk", [(-.20, 0, .33), (0, 0, .56), (.20, 0, .33)], .009, A.BLACK(), BK)
    for i in range(7):
        I.potato(BK, .07, i, (.08 * math.cos(i * 2), .08 * math.sin(i * 2), .30 + .03 * (i % 3)))
    I.key(1.45, (0, 2, 1.2))
    Xp = [-1.45 + .56 * i for i in range(6)]

    def anim(t, lt, u):
        for i, (E, lv) in enumerate(PL):
            m_ = i % 3
            t1 = .08 + .13 * i
            g = seg(u, t1, t1 + .10)
            E.location = (Xp[i], 1.30 - .15 * g, h(Xp[i], 1.3) + .72 * ease(g) + .02)
            E.rotation_euler = (0, .3 * math.sin(lt * 7 + i) * (g > 0), i)
            E.scale = (1.25 * (1 - .999 * seg(u, t1 + .14, t1 + .18)),) * 3
        for j, m_ in enumerate(MS):
            i = j if u < .43 else j + 3
            t1 = .08 + .13 * i
            f = ease(seg(u, .36 + .03 * j, .50 + .03 * j))
            x = lerp(Xp[j], Xp[j + 3], f)
            m_.E.location = (x, 1.75, h(x, 1.75))
            m_.walk(lt * 9, 1. * math.sin(PI * f))
            g = seg(u, t1, t1 + .10)
            for q in (-1, 1):
                m_.arm(q, (q * .07, -.40, .52 + .55 * ease(g)))
            m_.look(.1, -.6, 1 if (lt + j) % 2.7 > .12 else .08, .4 * (0 < g < 1))
        s = math.sin(lt * 2.2)
        zi(T, t, z, (.40, -.28, 1.26 + .05 * s, -1.3, .8), (-.34, -.20, .98 + .01 * s, .0, .1), 1., yaw=-.25 + .3 * seg(u, .5, .65), brows=.3, blink=lt - 1.4)
        BK.location = z.matrix_basis @ Vector((-.36, -.22, .36))
        cam((lerp(-1.4, .9, ease(u)), lerp(-1.35, -1.1, u), lerp(1.35, 1.55, u)), (lerp(-.25, .35, ease(u)), 1.9, lerp(.92, 1.0, u)), 21, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_hug(S, T):
    """Why? Potatoes hurt nobody! Burghi rocks a potato in his arms like a baby, with a little wool hat; in its face two dots; he shields it from us."""
    h = I.lava(look="lemon", k=1.4, seed=77, clear=2)
    b = I.burghi()
    E = K.empty("by", (0, 0, 0))
    I.potato(E, .17, 5).scale = (1.15, .85, .95)
    for q in (-1, 1):
        K.prim("uv_sphere", "pe", A.CREAM(), E, loc=(q * .055, -.135, .035), scale=(.040, .025, .046), segments=24, ring_count=14)
        K.prim("uv_sphere", "pe", A.BLACK(), E, loc=(q * .055, -.158, .030), scale=(.018, .010, .024), segments=18, ring_count=12)
    K.prim("uv_sphere", "pe", A.BLACK(), E, loc=(0, -.150, -.040), scale=(.015, .008, .007), segments=16, ring_count=10)
    V.lathe("wh", [(.155, .07), (.162, .10), (.14, .17), (.08, .225), (0, .24)], I.YEL(), E, n=40)
    K.prim("uv_sphere", "wh", I.VERM(), E, loc=(0, 0, .265), radius=.040, segments=20, ring_count=12)
    BL = K.prim("uv_sphere", "bl", I.OFFI(), E, loc=(0, .01, -.10), scale=(.20, .15, .13), segments=36, ring_count=20)
    I.key(1.4, (0, 1, 1.2))

    def anim(t, lt, u):
        s = math.sin(lt * 2.4)
        bu(T, t, lt, b, .05 * s, 1.05, .30 * s + .3 * seg(u, .6, .75), z=h(0, 1.05) + .03, look=(-.1, -.7 + .8 * seg(u, .5, .62)), wide=.5, brow=lerp(.8, -.4, seg(u, .5, .62)), nod=.26 * (1 - seg(u, .5, .62)), tilt=.14 * s, arms=(1.58, 1.58), blink=lt - 1.6)
        bpy.context.view_layer.update()
        a, c = (bpy.data.objects["b_hand.%d" % i].matrix_world.translation for i in (-1, 1))
        E.location, E.rotation_euler = (a + c) / 2 + Vector((0, -.10, .10)), (-.15, .3 * s, b.rotation_euler.z)
        cam((lerp(.75, -.50, ease(u)), lerp(-1.0, -.72, u), lerp(1.35, 1.15, u)), (.0, 1.0, lerp(1.0, 1.03, u)), 25, roll=lerp(.08, -.07, u))
        return {}
    return anim


def s_book(S, T):
    """Because this place is an open book; we read in it how life begins alone. The island is a pop-up book as big as a house: on its black pages rise a paper volcano, paper sea with waves, paper gulls, a green leaf; Ziad walks along the edge and turns a page."""
    I.air("lemon", 1.35)
    K.terrain("gd", I.LAVA(), (60, 40), 140, lambda x, y: .14 * K.fbm(x * .8, y * .8, 4, 4), None).location = (0, 18, -.1)
    BK = K.empty("bk", (.45, 4.2, .05))
    for q in (-1, 1):
        K.prim("cube", "bk", I.OFFI(), BK, loc=(q * 1.62, 0, .03), scale=(1.64, 1.30, .035), size=2, bevel=.015)
        for i in range(5):
            K.prim("cube", "bk", A.PAPER(), BK, loc=(q * (1.52 - .02 * i), 0, .08 + .028 * i), rot=(0, q * .012 * i, 0), scale=(1.50, 1.22, .012), size=2)
    zt = .23

    def cut(pts, m, par, t_=.03):
        n = len(pts)
        o = K.mesh("cu", [(x, 0, z_) for x, z_ in pts], [tuple(range(n))], m, par, smooth=False)
        o.modifiers.new("t", "SOLIDIFY").thickness = t_
        return o
    lay = []

    def layer(x, y, pts, m, d):
        e = K.empty("ly", (x, y, zt), BK)
        cut(pts, m, e)
        lay.append((e, d))
        return e
    q = random.Random(4)
    blk, tf = R.mat("pbk", (.045, .042, .034), .95, bump=.25, bscale=60), R.mat("ptf", (.50, .27, .07), .95, bump=.25, bscale=60)
    grn, sea_ = R.mat("pgn", (.07, .30, .06), .95, bump=.25, bscale=60), R.mat("pse", (.015, .20, .13), .95, bump=.25, bscale=60)
    red = R.mat("prd3", (.62, .07, .015), .95, bump=.25, bscale=60)
    layer(-.1, .85, [(-1.7, 0)] + [(-1.7 + 3.4 * i / 30, 1.0 + .9 * math.exp(-((i - 15) / 6) ** 2) + .05 * q.uniform(-1, 1)) for i in range(31)] + [(1.7, 0)], tf, 0)
    layer(.1, .50, [(-1.2, 0), (-.42, 1.45), (-.28, 1.38), (-.1, 1.50), (.1, 1.40), (.30, 1.48), (1.2, 0)], blk, .12)
    e = layer(.1, .53, [(-.30, 1.38), (-.5, 2.0), (-.25, 1.85), (-.12, 2.35), (.05, 1.95), (.28, 2.2), (.22, 1.8), (.42, 1.75), (.26, 1.36)], red, .22)
    for j in range(3):
        layer(0, .10 - .30 * j, [(-2.5 + .3 * j, 0)] + [(-2.5 + .3 * j + (5.0 - .6 * j) * i / 60, .50 - .13 * j + .10 * abs(math.sin(i * .42 + j))) for i in range(61)] + [(2.5 - .3 * j, 0)], sea_ if j % 2 == 0 else K.pbr("ps2", (.03, .30, .20), .9), .05 * j)
    for x, s in ((-1.35, 1.0), (1.55, .75), (-.65, .6)):
        layer(x, -.85, [(-.03 * s, 0), (-.05 * s, .4 * s), (-.40 * s, .62 * s), (-.12 * s, .72 * s), (-.30 * s, 1.05 * s), (0, .92 * s), (.28 * s, 1.1 * s), (.14 * s, .72 * s), (.42 * s, .60 * s), (.05 * s, .4 * s), (.03 * s, 0)], grn, .32)
    GU = []
    for i in range(4):
        e = K.empty("gu", (0, 0, 0), BK)
        cut([(-.34, .10), (-.16, .17), (0, .04), (.16, .17), (.34, .10), (.14, .09), (0, -.05), (-.14, .09)], A.CREAM(), e, .015)
        K.tube("gu", [(0, .02, 0), (0, .3, -.9)], .005, A.STEEL(), e)
        GU.append(e)
    PG = M.sheet("pg", 20, 6, lambda a, b: (0, 0, 0), A.PAPER(), BK)
    z = I.ziad((-1.55, 2.0, .02), .55)
    I.key(1.5, (0, 3.6, 1.4))

    def anim(t, lt, u):
        for e, d in lay:
            k = ease(seg(u, .05 + d * .8, .30 + d * .8))
            e.rotation_euler.x = lerp(PI / 2 - .02, 0, k) + .03 * math.sin(lt * 7) * (0 < k < 1)
        for i, e in enumerate(GU):
            e.location = (-1.4 + .95 * i + .10 * math.sin(lt * 1.7 + i), .35, 2.35 + .25 * math.sin(i * 2) + .08 * math.sin(lt * 2.3 + i))
            e.rotation_euler = (0, .15 * math.sin(lt * 2 + i), 0)
            e.scale = (max(.01, ease(seg(u, .35 + .05 * i, .5 + .05 * i))),) * 3
        a = lerp(.05, .75, ease(seg(u, .45, 1.)))
        r = np.linspace(0, 1, 20)
        V_ = np.stack([np.stack([3.0 - 2.7 * (1 - np.cos(a * r)) * .4 - 0 * r - .9 * a * r, np.full(20, -1.2 + .24 * j * 2), zt + 1.1 * np.sin(a) * r ** 1.5], 1) for j in range(6)], 0)
        A.put(PG, V_.reshape(-1, 3))
        s = math.sin(lt * 2.3)
        zi(T, t, z, (.46, -.30, 1.38 + .06 * s, -1.4, .8), (-.40, -.28, 1.12 - .03 * s, -1.1, .4), ease(seg(u, .03, .2)), yaw=.35 - .55 * seg(u, .55, .7), brows=.4, blink=lt - 1.3)
        cam((lerp(-1.3, .9, ease(u)), lerp(-2.1, -1.6, u), lerp(1.65, 2.15, u)), (lerp(.0, .22, u), 3.8, lerp(1.15, 1.20, u)), 20, roll=lerp(-.05, .04, u))
        return {}
    return anim


def s_rubber(S, T):
    """And the potatoes... a spelling mistake! Burghi with an eraser as big as a loaf of bread rubs a drawn potato off the black slate ground; crumbs fly; he blows, looks at us, contrite; takes a bite of the real one."""
    h = I.lava(look="lemon", k=1.35, seed=78, amp=.02, clear=2.4)
    N_ = 110
    X, Y = np.meshgrid(np.linspace(-.75, .75, N_), np.linspace(.25, 1.15, N_))
    pts = []
    qr = np.random.default_rng(4)
    for i in range(1500):                                                       # chalk line of a potato with leaves
        a = qr.random() * 6.283
        r = .30 + .035 * math.sin(3 * a + 1)
        pts.append((1.25 * r * math.cos(a), .68 + .85 * r * math.sin(a)))
    for sx in (-1, 1):
        for i in range(260):
            f = qr.random()
            pts.append((sx * .22 * math.sin(f * PI) * .6 + sx * .12 * f, .93 + .16 * f))
    for x, y in ((-.12, .72), (.12, .72), (.0, .58)):
        for i in range(90):
            a, r = qr.random() * 6.283, .035 * math.sqrt(qr.random())
            pts.append((x + r * math.cos(a), y + r * math.sin(a)))
    P0 = np.array(pts) + qr.normal(0, .007, (len(pts), 2))
    CH = W.Dots(len(P0), (.92, .88, .70), .35, "chk")
    CR = W.Dots(700, (.80, .30, .06), .1, "crb")
    d = np.random.default_rng(3).random((700, 5))
    b = I.burghi()
    ER = K.empty("er", (0, 0, 0))
    K.prim("cube", "er", I.VERM(), ER, loc=(-.10, 0, 0), scale=(.11, .09, .055), size=2, bevel=.022)
    K.prim("cube", "er", I.OFFI(), ER, loc=(.10, 0, 0), scale=(.10, .092, .057), size=2, bevel=.012)
    I.key(1.4, (0, 1, 1.0))
    Zp = np.array([h(x, y) for x, y in P0]) + .02

    def anim(t, lt, u):
        k = seg(u, .08, .70)
        s = math.sin(lt * 13) * (0 < k < 1)
        ex = lerp(-.55, .55, k)
        gone = P0[:, 0] < ex - .05
        CH.set(np.column_stack([P0, Zp]), .012 * (~gone) + 1e-5)
        up = ease(seg(u, .72, .86))
        bu(T, t, lt, b, lerp(-.25, .25, k), 1.55, .0, z=h(0, 1.5) + .03, look=(0, lerp(-.8, .15, up)), wide=.4, brow=.7, nod=.38 * (1 - up), tilt=.05 * s + .14 * up, arms=(1.05 + .15 * s, 1.0), blink=lt - 2.2)
        bpy.context.view_layer.update()
        q = bpy.data.objects["b_hand.-1"].matrix_world.translation
        ER.location = Vector((ex, .72 + .22 * s, h(0, .7) + .08)).lerp(q + Vector((0, -.08, .05)), up)
        ER.rotation_euler = (0, 0, .4 + .2 * s)
        g = np.clip(k * 3.2 - 2.4 * d[:, 0], 0, 1)
        CR.set(np.column_stack([-.55 + 1.1 * d[:, 0] * .8 + .35 * (d[:, 1] - .5) * g, .72 + .5 * (d[:, 2] - .5) - .3 * g, .04 + .6 * g * d[:, 3] - .6 * g * g * d[:, 3]]), (.005 + .009 * d[:, 4]) * (g > 0) + 1e-5)
        cam((lerp(-.75, .45, ease(u)), lerp(-1.05, -.85, u), lerp(1.75, 1.35, u)), (.02, 1.1, lerp(.66, .90, u)), 20, roll=lerp(-.06, .06, u))
        return {}
    return anim
