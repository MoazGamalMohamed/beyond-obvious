"""FILM 18, scene 10: the wall we do not see.

Lines: 0 B but what did it break on? there is nothing in the sky! | 1 Z there is the air; have you ever fallen on your belly into the water? | (a long fall; a very loud slap) | 2 B ouch! the water turned to stone! | 3 Z because you were fast; and this stone was faster than a bullet! |
4 B so the air before it became a wall? | 5 Z yes; the air pressed it and heated it, until it crumbled and burst | 6 B and where did the pieces go? | 7 Z most of it became vapour and dust | 8 B that is why they found no stone! and that is why they found no hole! | 9 Z and perhaps the dust high in the sky is what lit the night of London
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
SOURCES = [(5, 5, "APS News 2018"), (7, 7, "Scientific American")]


def shots(T):
    w, e = T.w, T.we
    return [dict(t0=0, f=live(s_net)), dict(t0=w(1) - .3, f=live(s_tower)), dict(t0=w(1) + .55 * (e(1) - w(1)), f=live(s_board)), dict(t0=e(1) + .05, f=live(s_slap)), dict(t0=w(2) - .2, f=live(s_flat)), dict(t0=w(3) - .3, f=live(s_race)),
            dict(t0=w(4) - .3, f=live(s_wall)), dict(t0=w(5) - .3, f=live(s_break)), dict(t0=w(6) - .3, f=live(s_sieve)), dict(t0=w(7) - .3, f=live(s_dust)), dict(t0=w(8) - .3, f=live(s_tick)), dict(t0=w(9) - .3, f=live(s_glow))]


def sky(k=1.):
    """High in the air: a sea of clouds below, a deep green blue above."""
    A.air("dawn", k)
    A.clouds()


def s_net(S, T):
    """But what did it break on? There is nothing in the sky! Burghi stands on the uppermost rung of a ladder over the clouds, waves a butterfly net, looks in it: empty; knocks on the air: it gives no sound."""
    sky()
    for x in (-.24, .24):
        K.tube("ld", [(x, 1.7, -6), (x, 1.62, .55)], .035, A.WOOD(), None)
    for i in range(16):
        K.tube("ld", [(-.24, 1.70 - .012 * i, -5.4 + .40 * i), (.24, 1.70 - .012 * i, -5.4 + .40 * i)], .026, A.WOOD(), None)
    b = A.burghi()
    N = K.empty("nt", (0, 0, 0))
    K.tube("nt", [(0, 0, -.35), (0, 0, .55)], .016, A.WOOD(), N)
    K.prim("torus", "nt", A.BRASS(), N, loc=(0, 0, .72), rot=(PI / 2, 0, 0), major_radius=.18, minor_radius=.010, major_segments=50)
    m = R.mat("ntm", (.50, .60, .30), .8)
    for i in range(12):
        a = i * PI / 6
        K.tube("nt", [(.18 * math.cos(a), 0, .72 + .18 * math.sin(a)), (.12 * math.cos(a), .22, .72 + .12 * math.sin(a)), (0, .42, .66)], .004, m, N)
    for r, y in ((.165, .08), (.14, .17), (.10, .28), (.05, .37)):
        K.prim("torus", "nt", m, N, loc=(0, y, .72 - .05 * y), rot=(PI / 2, 0, 0), major_radius=r, minor_radius=.004, major_segments=30)
    A.key(1.2, (0, 1.4, 1.5))

    def anim(t, lt, u):
        s = math.sin(lt * 5)
        k = seg(u, .55, .66)
        bu(T, t, lt, b, .03 * math.sin(lt * 2), 1.55, .2 * math.sin(lt * 1.7), z=.55, look=(.6 * s * (1 - k), .4 - .6 * k), wide=.9, brow=.2, tilt=.12 * math.sin(lt * 2.4), arms=(1.8 + .6 * math.sin(lt * 2.4), 2.3 + .5 * s * (1 - k)), blink=lt - 2.2)
        bpy.context.view_layer.update()
        h = bpy.data.objects["b_hand.1"].matrix_world.translation
        N.location, N.rotation_euler = h, (.3 + 1.2 * k, .5 * s * (1 - k) + .4, .3)
        cam((lerp(-1.3, .8, ease(u)), lerp(-1.6, -1.9, u), lerp(2.5, 1.35, u)), (.08, 1.6, lerp(1.45, 1.62, u)), 21, roll=lerp(-.12, .09, u))
        return {}
    return anim


def pool(z0=0.):
    """A swimming pool at evening: green tiles, amber lamps under water, a tower in the middle distance."""
    A.air("dusk", .9)
    tl = R.mat("ptl", (.05, .20, .13), .15, coat=.8)
    K.prim("cube", "pf", R.mat("pfl", (.46, .34, .16), .5, coat=.3), None, loc=(0, 11.4, -.06), scale=(18, 5.8, .06), size=2)
    for x in (-10.5, 10.5):
        K.prim("cube", "pf", R.mat("pfl", (.46, .34, .16), .5, coat=.3), None, loc=(x * 1.02, 0, -.06), scale=(5, 6, .06), size=2)
    K.prim("cube", "pt", tl, None, loc=(0, 0, -2.4), scale=(6, 5.8, .05), size=2)
    K.prim("cube", "pt", tl, None, loc=(0, 5.62, -1.2), scale=(6, .05, 1.2), size=2)
    for i in range(5):
        K.prim("cube", "ln", A.RUST(), None, loc=(-4 + 2 * i, 0, -2.34), scale=(.07, 5.6, .01), size=2)
    for i in range(6):
        x = -5 + 2 * i
        V.lathe("ps", [(.10, 0), (.06, .05), (.05, 1.1), (.15, 1.2), (.17, 1.45), (.05, 1.52), (0, 1.52)], A.BRASS(), None, n=24).location = (x, 6.6, 0)
        K.prim("uv_sphere", "ps", A.AMBER(3.), None, loc=(x, 6.6, 1.36), radius=.15, segments=24, ring_count=14)
    for i in range(9):
        x = -9 + 2.3 * i
        K.tube("pm", [(x, 9.2, 0), (x + .2, 9.2, 1.7), (x + .1, 9.2, 3.0)], .10, A.BARK(), None, [1.4, 1, .8])
        for j in range(9):
            a = j * .70
            K.tube("pm", [(x + .1, 9.2, 3.0), (x + .1 + .65 * math.cos(a), 9.2 + .65 * math.sin(a), 3.30), (x + .1 + 1.25 * math.cos(a), 9.2 + 1.25 * math.sin(a), 2.75)], .10, A.LEAF(), None, [.6, 1, .1])


def water(n=110, m=80):
    w = K.pbr("pwt", (.10, .42, .26), .04, coat=1., alpha=.80, emit=(.10, .34, .18), es=.12)
    WS = M.sheet("pws", n, m, lambda a, b_: (0, 0, 0), w, None)
    X, Y = np.meshgrid(np.linspace(-6, 6, n), np.linspace(-5.6, 5.6, m))

    def act(lt, bump=None):
        z = -.16 + .018 * np.sin(X * 2 + lt * 2) + .014 * np.sin(Y * 3 - lt * 2.4) + .010 * np.sin((X + Y) * 5 + lt * 3)
        if bump is not None:
            z = z + bump(X, Y)
        A.put(WS, np.column_stack([X.ravel(), Y.ravel(), z.ravel()]))
    return act


def bathing(b):
    """Burghi in a striped old bathing suit: rust and cream rings on the body, swimming cap over the bowler."""
    B = bpy.data.objects["b_body"]
    for o in bpy.data.objects:
        if o.name.startswith("tie"):
            o.hide_render = True
    for i in range(5):
        z = .13 + .075 * i
        r = .283 * math.sqrt(max(.05, 1 - ((z - .27) / .285) ** 2))
        K.prim("torus", "bs", (A.RUST if i % 2 == 0 else A.CREAM)(), B, loc=(0, 0, z), major_radius=r - .008, minor_radius=.026, major_segments=70)


def s_tower(S, T):
    """There is the air. Have you ever fallen on your belly...: a diving tower grows out of the picture, higher and higher; Burghi, tiny, climbs up in a striped bathing suit, and still wears the bowler."""
    pool()
    wa = water()
    st = R.mat("dtw", (.56, .40, .18), .6, bump=.3, bscale=20)
    H_t = 9.
    for x in (-.55, .55):
        K.tube("dt", [(x, 2.6, -.1), (x, 2.6, H_t)], .09, st, None)
    for i in range(19):
        K.tube("dt", [(-.55, 2.55, .2 + .48 * i), (.55, 2.55, .2 + .48 * i)], .035, st, None)
    for h in (3.2, 6.1, H_t):
        K.prim("cube", "dt", A.WOOD(), None, loc=(0, 2.2, h), scale=(.72, 1.1, .05), size=2, bevel=.02)
        for x in (-.7, .7):
            K.tube("dt", [(x, 3.2, h + .05), (x, 3.2, h + .62), (x, 1.6, h + .62), (x, 1.6, h + .05)], .024, A.BRASS(), None)
    b = A.burghi()
    bathing(b)
    A.key(1., (0, 1.9, 1.4))
    l = K.light("AREA", (0, -1, 6), 260, (1, .78, .44), 1.2, (0, 2.4, 6))
    l.visible_glossy = False

    def anim(t, lt, u):
        wa(lt)
        z_ = lerp(.8, 6.9, u)
        s = math.sin(lt * 9)
        bu(T, t, lt, b, .03 * s, 2.18, PI, z=z_ + .05 * abs(s), look=(0, .5), wide=.6, tilt=.10 * s, arms=(2.5 + .3 * s, 2.5 - .3 * s), blink=9)
        k = ease(u)
        l.location.z = z_ + 1.4
        cam((lerp(-2.8, 2.4, k), lerp(-1.6, -3.0, k), lerp(.45, 4.6, k)), (0, 2.4, z_ + lerp(.9, 1.4, u)), lerp(23, 18, k), roll=lerp(.12, -.10, u))
        return {}
    return anim


def s_board(S, T):
    """...on your belly into the water? On the board: the toes of the wheel over the edge, far below the pool as small as a stamp; he looks down, swallows, jumps up and down, spreads his arms."""
    pool()
    wa = water(70, 50)
    K.prim("cube", "dt", A.WOOD(), None, loc=(0, 1.75, 9.), scale=(.50, 1.55, .05), size=2, bevel=.02)
    for x in (-.48, .48):
        K.tube("dt", [(x, 3.2, 9.05), (x, 3.2, 9.68), (x, 1.5, 9.68), (x, 1.5, 9.05)], .024, A.BRASS(), None)
    b = A.burghi()
    bathing(b)
    K.light("AREA", (-1.6, -1.2, 11.6), 200, (1, .78, .44), 1.2, (0, .5, 10)).visible_glossy = False
    K.light("AREA", (1.9, -1.0, 10.4), 90, (.5, 1, .7), 1.2, (0, .5, 10)).visible_glossy = False

    def anim(t, lt, u):
        wa(lt)
        p = abs(math.sin(lt * 5.2)) * (u > .52)
        s = math.sin(lt * 3)
        bu(T, t, lt, b, .02 * s, .52 - .10 * seg(u, .1, .4), .0, z=9.05 + .32 * p, look=(.3 * s, -.95 + 1.4 * (u > .52)), wide=1.1, brow=-.7, nod=.28 * (u < .5), tilt=.05 * math.sin(lt * 17) * (u < .5), arms=(lerp(1.2, 1.75, ease(seg(u, .5, .7))), lerp(1.2, 1.75, ease(seg(u, .5, .7)))), blink=lt - 1.2)
        k = ease(u)
        cam((lerp(1.75, -.60, k), lerp(1.9, -1.55, k), lerp(12.3, 10.2, k)), (0, lerp(.30, .55, k), lerp(9.7, 10.05, k)), 18, roll=lerp(-.18, .10, u))
        return {}
    return anim


def s_slap(S, T):
    """A long fall, seen from below through the water: a blue green star with a bowler gets larger; then slap: a crown of water, the waves run; the bowler comes down much later."""
    pool()
    wa = water(150, 110)
    b = A.burghi()
    bathing(b)
    HA = bpy.data.objects["bow"]
    HA.parent = None
    q = np.random.default_rng(3).random((1600, 4))
    SP = W.Dots(1600, (.50, .80, .52), .35, "sp")
    K.light("AREA", (-2.6, -3.0, 4.5), 520, (1, .80, .46), 1.6, (0, .5, 1.4)).visible_glossy = False
    K.light("AREA", (2.8, -1.6, 2.6), 200, (.5, 1, .72), 1.4, (0, .5, 1)).visible_glossy = False
    tH = .40

    def anim(t, lt, u):
        f = seg(u, .0, tH)
        g = max(0, u - tH) * Du
        z_ = lerp(8.6, -.02, f ** 1.7) if u < tH else -.02 - .10 * min(1, g * 2)
        bu(T, t, lt, b, 0, .5, 0, z=0, look=(0, 0), wide=1.2, brow=-.9, arms=(1.75 + .3 * math.sin(lt * 25) * (u < tH), 1.75 - .3 * math.sin(lt * 25) * (u < tH)), blink=9)
        Q = Matrix.Rotation(PI / 2 * .98, 4, "X")
        c = Vector((0, 0, .75))
        b.location = Vector((0, .5, z_ + .30)) - (Q.to_3x3() @ c)
        b.rotation_euler = Q.to_euler()
        hz = lerp(10.2, .1, seg(u, .02, .80) ** 1.6) if u < .80 else .02 + .03 * math.sin(lt * 4)
        HA.location, HA.rotation_euler = (.05 + .18 * math.sin(lt * 2.4), .10, hz), (.2 * math.sin(lt * 3), .2 * math.cos(lt * 2.6), lt)

        def bump(X, Y):
            r = np.hypot(X, Y - .5)
            if u < tH:
                return 0 * r
            return .34 * np.exp(-((r - 2.6 * g) / .28) ** 2) * math.exp(-g * .8) * np.cos((r - 2.6 * g) * 7) - .40 * np.exp(-(r / .8) ** 2) * math.exp(-g * 3)
        wa(lt, bump)
        a = 2 * PI * q[:, 0]
        vr, vz = .8 + 2.0 * q[:, 1], 2.4 + 3.6 * q[:, 2]
        z = vz * g - 3.6 * g * g
        SP.set(np.column_stack([(.42 + vr * g) * np.cos(a), .5 + (.42 + vr * g) * np.sin(a), z]), (.005 + .018 * q[:, 3] ** 2) * (u > tH) * (z > -.05) + 1e-5)
        sh = .06 * math.sin(lt * 60) * math.exp(-g * 5) * (u > tH)
        cam((lerp(-1.6, .9, ease(u)), lerp(-3.0, -3.4, u), lerp(.55, 1.5, u) + sh), (0, .5, lerp(lerp(3.6, .7, min(1, f * 1.15)), .75, u) + sh), 20, roll=lerp(-.10, .08, u))
        return {}
    Du = T.w(2) - .2 - T.we(1)
    return anim


def s_flat(S, T):
    """Ouch! The water turned to stone! Burghi at the edge of the pool: his face is flat as a plate, the nose inside; he plops it out with the finger, the water runs from the bowler."""
    pool()
    wa = water(90, 60)
    b = A.burghi()
    bathing(b)
    H = bpy.data.objects["b_head"]
    q = np.random.default_rng(3).random((160, 4))
    DR = W.Dots(160, (.50, .80, .52), .35, "dr")
    K.prim("cube", "eg", R.mat("pfl", (.46, .34, .16), .5, coat=.3), None, loc=(0, -.62, -.06), scale=(6, .42, .08), size=2, bevel=.03)
    A.key(1.2, (0, .0, 1.1))

    def anim(t, lt, u):
        wa(lt)
        s = math.sin(lt * 3)
        fl = 1 - ease(seg(u, .56, .62)) + .35 * math.exp(-max(0, u - .62) * 14) * math.sin(lt * 30) * (u > .62)
        bu(T, t, lt, b, 0, .02, .06 * s, z=-.10, look=(.3 * s, 0), wide=1.1, brow=-.8, tilt=.12 * s, nod=-.05, arms=(1.0, lerp(1.0, 2.5, ease(seg(u, .40, .52)))), blink=lt - 1.0)
        H.scale = (1 + .16 * fl, 1 - .62 * fl, 1 + .16 * fl)
        bpy.context.view_layer.update()
        p = H.matrix_world.translation
        f = (lt * 1.2 + q[:, 0]) % 1
        a = 6.283 * q[:, 1]
        DR.set(np.column_stack([p.x + .40 * np.cos(a), p.y + .38 * np.sin(a), p.z + .45 - 1.4 * f * f]), .003 + .007 * q[:, 3])
        cam((lerp(.95, -.40, ease(u)), lerp(-1.9, -1.6, u), lerp(1.0, 1.25, u)), (0, .0, 1.05), 26, roll=lerp(.09, -.08, u))
        return {}
    return anim


def s_race(S, T):
    """Because you were fast. And this stone was faster than a bullet! A race over the clouds: a bullet with a small helmet, tongue out, streaks along; the stone with the hat overtakes it easily, and lifts the hat."""
    sky(1.)
    BL = K.empty("bl", (0, 0, 0))
    V.lathe("bl", [(0, 0), (.15, 0), (.15, .42), (.13, .55), (.07, .72), (0, .80)], A.BRASS(), BL, n=50).rotation_euler = (0, PI / 2, 0)
    K.prim("torus", "bl", A.RUST(), BL, loc=(.12, 0, 0), rot=(0, PI / 2, 0), major_radius=.152, minor_radius=.014, major_segments=50)
    for s in (-1, 1):
        K.prim("uv_sphere", "bl", A.CREAM(), BL, loc=(.50, -.115 if s < 0 else -.08, .055 if s < 0 else .10), scale=(.050, .035, .055), segments=24, ring_count=16)
        K.prim("uv_sphere", "bl", A.BLACK(), BL, loc=(.52, -.148 if s < 0 else -.110, .055 if s < 0 else .105), radius=.018, segments=16, ring_count=10)
    K.tube("bl", [(.58, -.09, -.05), (.52, -.15, -.09), (.36, -.18, -.08)], .024, A.REDB(), BL, [1, 1.1, .8])
    RK = A.Rock((0, 0, 0), .46, 3, hat=True)
    HA = bpy.data.objects["ash"]
    z0 = HA.location.copy()
    LN = W.Dots(900, (1, .80, .46), .9, "ln")
    HL = W.Dots(500, (1, .44, .06), 1.6, "hl")
    q = np.random.default_rng(3).random((900, 4))
    A.key(1.2, (0, 1.8, 1.5))

    def anim(t, lt, u):
        bx = lerp(-.4, -1.2, u) + .04 * math.sin(lt * 21)
        BL.location, BL.rotation_euler = (bx, 1.55, 1.05 + .03 * math.sin(lt * 17)), (0, .03 * math.sin(lt * 23), 0)
        k = ease(seg(u, .22, .85))
        rx = lerp(-3.6, 1.05, k)
        RK.E.location = (rx, 2.1, 1.62 + .04 * math.sin(lt * 13))
        RK.E.rotation_euler = (0, .10, .35)
        RK.act(lt, (lerp(.6, -.5, seg(u, .4, .6)), -.6 * (u > .4)), .2, .35)
        li = math.sin(PI * seg(u, .48, .72))
        HA.location = z0 + Vector((-.1, -.1, .55)) * li
        HA.rotation_euler = (-.05, .14 - .7 * li, 0)
        f = (lt * (2.2 + q[:, 0]) + q[:, 1]) % 1
        LN.set(np.column_stack([6 - 12 * f, .9 + 5 * q[:, 2], -.6 + 4.2 * q[:, 3]]), .004 + .008 * q[:, 0])
        g = q[:500, 0]
        an = 6.283 * q[:500, 1]
        r = .46 * (1 - .5 * g)
        HL.set(np.column_stack([rx - .1 - 1.7 * g ** 1.3, 2.1 + r * np.cos(an), 1.62 + r * np.sin(an)]), (.012 + .032 * q[:500, 3]) * (1 - g) + 1e-5)
        cam((lerp(.8, -.55, ease(u)), lerp(-1.9, -2.2, u), lerp(1.0, 1.55, u)), (lerp(-.35, .05, u), 1.8, 1.42), 21, roll=lerp(.10, -.08, u))
        return {}
    return anim


def s_wall(S, T):
    """So the air before it became a wall? Before the stone the air piles up brick by brick, of glass, glowing at the edges; Burghi, tied to a parachute of forms, knocks on it: this time it sounds."""
    sky(.9)
    RK = A.Rock((1.15, 1.9, 1.35), .56, 3, hat=False)
    gm = K.pbr("gbk", (.95, .75, .35), .06, coat=1., alpha=.22, emit=(1, .58, .16), es=.28)
    BK = []
    for r in range(7):
        for c in range(4):
            y = 1.15 + .42 * c + .21 * (r % 2)
            o = K.prim("cube", "gb", gm, None, loc=(.36, y, .42 + .30 * r), scale=(.07, .195, .135), size=2, bevel=.02)
            BK.append((o, r * 4 + c, o.location.copy()))
    b = A.burghi()
    CP = V.lathe("pc", [(1.0, 0), (.86, .30), (.52, .52), (0, .60)], A.PAPER(), None, n=48, wave=.03, k=12)
    SR = [K.tube("sr", [(0, 0, 0)] * 2, .006, A.CREAM(), None) for _ in range(4)]
    HL = W.Dots(500, (1, .44, .06), 1.6, "hl")
    q = np.random.default_rng(3).random((500, 4))
    A.key(1.1, (0, 1.6, 1.4))

    def anim(t, lt, u):
        s = math.sin(lt * 2)
        for o, i, p in BK:
            f = ease(seg(u, .02 + .014 * i, .10 + .014 * i))
            o.location = p + Vector((-1.6 * (1 - f), 0, .8 * (1 - f)))
            o.scale = (.07 * f + 1e-4, .195 * f + 1e-4, .135 * f + 1e-4)
        RK.E.location.x = 1.28 - .06 * abs(math.sin(lt * 7))
        RK.E.rotation_euler = (0, 0, -.55)
        RK.act(lt, (-.9, .0), .5, .1)
        kn = max(0, math.sin(lt * 14)) * (u > .52)
        bu(T, t, lt, b, -.42 + .02 * s, 1.35, .55, z=.22 + .05 * s, look=(.6, .1), wide=.9, brow=-.3, tilt=.07 * s, arms=(1.3, 1.85 + .25 * kn), blink=lt - 1.7)
        c = Vector((-.55 + .06 * s, 1.55, 2.35 + .05 * s))
        CP.location, CP.rotation_euler = c, (0, .10 * s, 0)
        for i, o in enumerate(SR):
            a = PI / 4 + i * PI / 2
            A.pts(o, [(-.42 + .16 * math.cos(a), 1.35 + .16 * math.sin(a), 1.02 + .05 * s), c + Vector((.95 * math.cos(a), .95 * math.sin(a), .03))])
        g = q[:, 0]
        an = 6.283 * q[:, 1]
        r = .55 * (1 - .4 * g)
        HL.set(np.column_stack([1.15 + 1.9 * g ** 1.3, 1.9 + r * np.cos(an), 1.35 + r * np.sin(an)]), (.012 + .032 * q[:, 3]) * (1 - g) + 1e-5)
        cam((lerp(-1.5, .3, ease(u)), lerp(-1.8, -1.6, u), lerp(1.05, 1.65, u)), (lerp(.05, .15, u), 1.6, 1.42), 20, roll=lerp(-.09, .08, u))
        return {}
    return anim


def s_break(S, T):
    """The air pressed it and heated it, until it crumbled and burst. Close: the stone's face against the glowing cushion of air; it gets flatter like a pancake, cracks glow, it glows amber: then a flower of light and pieces."""
    A.air("dusk", .7)
    RK = A.Rock((0, 1.6, 1.3), .62, 3)
    hot = K.pbr("hot", (1, .35, .05), .6, emit=(1, .36, .04), es=0.)
    CR = []
    q = random.Random(4)
    for i in range(16):
        a = i * 2 * PI / 16 + q.uniform(-.1, .1)
        P = []
        for j in range(5):
            r = .20 + .19 * j
            aa = a + q.uniform(-.14, .14)
            z_ = r * math.sin(aa)
            x_ = r * math.cos(aa)
            y_ = -math.sqrt(max(.02, 1 - min(.96, r * r))) * 1.03
            P.append((x_, y_, z_))
        CR.append(K.tube("cr", P, .010, hot, RK.E, [.4, 1, 1, .8, .3]))
    PC = [M.chunk(None, q.uniform(.05, .20), i, A.STONE() if i % 3 else hot, .9, 3) for i in range(46)]
    d = np.random.default_rng(3).random((3000, 4))
    AI = W.Dots(3000, (1, .56, .12), 1.6, "ai")
    l = K.light("POINT", (0, .3, 1.0), 0, (1, .55, .16), .3)
    A.key(.9, (0, 1.5, 1.3))
    vs = [Vector((q.gauss(0, 1), q.gauss(0, .7) - .2, q.gauss(0, 1))).normalized() * q.uniform(1.2, 3.6) for _ in PC]
    em = hot.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]

    def anim(t, lt, u):
        p = ease(seg(u, .05, .66))
        bst = u > .68
        g = max(0, u - .68) * Du
        sh = .018 * p * math.sin(lt * 47)
        RK.E.scale = (.62 * (1 + .55 * p), .62, .62 * (1 - .42 * p)) if not bst else (1e-4,) * 3
        RK.E.location = (sh, 1.6, 1.30 + sh)
        RK.act(lt, (0, -1.), .2 + .8 * p, .35 - .35 * p)
        em.default_value = 1.25 * p
        a = 6.283 * d[:, 0]
        if not bst:
            r = (.55 + .95 * d[:, 1]) * (1 + .3 * p)
            f = (lt * 1.8 + d[:, 2]) % 1
            x = r * np.cos(a) * (.3 + f)
            AI.set(np.column_stack([x, 1.4 + .45 * np.sin(a), .72 - .06 * d[:, 3] + .85 * f ** 2 * (np.abs(x) > .3)]), (.003 + .009 * d[:, 3]) * (.3 + p) * np.sin(PI * f) + 1e-5)
        else:
            b_ = np.arccos(2 * d[:, 1] - 1)
            r = 3.4 * (1 - math.exp(-g * 2.2)) * (.35 + .65 * d[:, 2])
            AI.set(np.column_stack([r * np.sin(b_) * np.cos(a), 1.6 + .7 * r * np.sin(b_) * np.sin(a), 1.3 + r * np.cos(b_)]), (.007 + .018 * d[:, 3]) * math.exp(-g * 1.2) + 1e-5)
        for o, v in zip(PC, vs):
            o.location = (Vector((0, 1.6, 1.3)) + v * (1 - math.exp(-g * 1.6)) * .9 - Vector((0, 0, .35 * g * g))) if bst else (0, -50, 0)
            o.rotation_euler = (v.x * g * 3, v.y * g * 4, v.z * g * 2)
        l.data.energy = 26 * p + 900 * math.exp(-g * 7) * bst
        ck = .05 * math.sin(lt * 57) * math.exp(-g * 5) * bst
        cam((lerp(-.9, .55, ease(u)) + ck, lerp(-1.25, -1.7, ease(seg(u, .55, 1))), lerp(1.05, 1.45, u) + ck), (0, 1.5, 1.28), 24, roll=lerp(.12, -.10, u))
        return {}
    Du = T.w(6) - T.w(5)
    return anim


def s_sieve(S, T):
    """And where did the pieces go? Burghi sieves the moss with a kitchen sieve; out fall: a beetle, a button, his own screw; behind him a row of a hundred little heaps with flags."""
    h = A.fallen(71, 200, "dawn", 7.5, 44, 1., (0, 90))
    q = random.Random(4)
    so = R.mat("soil", (.15, .075, .030), 1., bump=1., bscale=12)
    for i in range(26):
        x, y = -3.4 + .95 * (i % 8) + q.uniform(-.1, .1), 2.4 + .8 * (i // 8)
        K.prim("cone", "hp", so, None, loc=(x, y, .10), radius1=.22, radius2=.02, depth=.22, vertices=30)
        K.tube("hf", [(x, y, .2), (x, y, .48)], .008, A.WOOD(), None)
        K.mesh("hf", [(x, y, .48), (x + .14, y, .44), (x, y, .38)], [(0, 1, 2)], A.RUST(), None, smooth=False).modifiers.new("t", "SOLIDIFY").thickness = .005
    b = A.burghi()
    SV = K.empty("sv", (0, 0, 0))
    V.lathe("sv", [(.24, .10), (.25, .10), (.235, 0), (.225, 0)], A.WOOD(), SV, n=60)
    for i in range(13):
        x = -.21 + .035 * i
        r = math.sqrt(.23 ** 2 - x * x)
        K.tube("sv", [(x, -r, .01), (x, r, .01)], .003, A.STEEL(), SV)
        K.tube("sv", [(-r, x, .01), (r, x, .01)], .003, A.STEEL(), SV)
    d = np.random.default_rng(3).random((500, 4))
    SO = W.Dots(500, (.17, .085, .032), .1, "so")
    BE = K.empty("be", (0, 0, 0))
    K.prim("uv_sphere", "be", R.mat("btl", (.03, .16, .06), .1, metal=.4, coat=1.), BE, loc=(0, 0, .03), scale=(.045, .065, .035), segments=30, ring_count=18)
    K.prim("uv_sphere", "be", A.BLACK(), BE, loc=(0, -.065, .028), scale=(.028, .024, .022), segments=20, ring_count=12)
    for s in (-1, 1):
        for j in range(3):
            K.tube("be", [(s * .03, -.03 + .035 * j, .03), (s * .075, -.045 + .045 * j, .045), (s * .09, -.05 + .05 * j, 0)], .005, A.BLACK(), BE)
    BT = K.prim("cylinder", "bt", A.CREAM(), None, radius=.04, depth=.014, vertices=30, bevel=.004)
    SC = K.prim("cylinder", "sc", A.STEEL(), None, radius=.018, depth=.09, vertices=8)
    A.key(1.2, (0, 1.0, 1.0))

    def anim(t, lt, u):
        s = math.sin(lt * 13)
        bu(T, t, lt, b, 0, 1.40, .03 * s, z=.05, look=(.1 * s, -.8 + 1.3 * (u > .72)), wide=.8, brow=-.2, nod=.16 * (u < .72), tilt=.07 * s, arms=(1.55 + .1 * s, 1.55 - .1 * s), blink=lt - 1.5)
        c = Vector((.10 * s, .92, .72))
        SV.location, SV.rotation_euler = c, (.12, .08 * s, 0)
        f = (lt * 1.5 + d[:, 0]) % 1
        a, r = 6.283 * d[:, 1], .21 * np.sqrt(d[:, 2])
        SO.set(np.column_stack([c.x + r * np.cos(a), c.y + r * np.sin(a), c.z - .70 * f * f]), .004 + .009 * d[:, 3])
        for i, (o, x) in enumerate(((BE, -.22), (BT, .02), (SC, .26))):
            g = seg(u, .16 + .18 * i, .26 + .18 * i)
            o.location = (x * g, .82 - .08 * g, lerp(.74, .03, g * g)) if g > 0 else (0, -50, 0)
            o.rotation_euler = (0, 0, .4) if i == 0 else (6 * (1 - g) + (PI / 2 if i == 2 else 0), .3 * i, .4)
        if u > .30:
            BE.location.x = -.22 - .9 * (u - .30)
            BE.rotation_euler = (0, 0, -PI / 2 + .2 * math.sin(lt * 20))
        cam((lerp(-1.0, .7, ease(u)), lerp(-.85, -1.05, u), lerp(1.6, 1.15, u)), (0, 1.15, lerp(.86, .98, u)), 21, roll=lerp(.08, -.07, u))
        return {}
    return anim


def s_dust(S, T):
    """Most of it became vapour and dust. Ziad crumbles a piece of the stone between his fingers and blows: it becomes a golden veil which flies up, turns, draws a stone in the air for a moment, and is gone."""
    A.air("dusk", 1.1)
    A.ground((160, 160), 45, .08, 73)
    A.Wood(120, 73, (-16, 16, 4.6, 34), "bare", (4.6, 7.2), slim=1.1)
    z = A.ziad((-.30, 1.55, 0), .10)
    CH = M.chunk(None, .085, 4, A.STONE(), .9, 4)
    q = np.random.default_rng(3).random((5000, 4))
    DU = W.Dots(5000, (1, .66, .26), .8, "du")
    A.key(1.2, (0, 1.4, 1.3))
    th, ph = 6.283 * q[:, 0], np.arccos(2 * q[:, 1] - 1)
    SPH = np.column_stack([np.sin(ph) * np.cos(th), .6 * np.sin(ph) * np.sin(th), np.cos(ph)]) * (.34 * (1 + .12 * np.sin(th * 3) * np.sin(ph * 4)))[:, None]

    def anim(t, lt, u):
        s = math.sin(lt * 9)
        hd = Vector((.02, 1.02, 1.36))
        rub = u < .34
        CH.location = hd + Vector((.012 * s, 0, .05)) if rub else (0, -50, 0)
        CH.scale = (max(.05, 1 - .9 * seg(u, .05, .34)),) * 3
        zi(T, t, z, A.grip(z, hd + Vector((-.05, .03, -.02)), -1.2, .5), A.grip(z, hd + Vector((.05 + .012 * s, .03, .04 if rub else -.02)), -1.4, .5), 1., brows=.35, yaw=-.10, pitch=lerp(.24, -.05, ease(seg(u, .4, .6))), blink=lt - 2.4)
        f = np.clip((u - .34 - .10 * q[:, 2]) / .22, 0, 1)
        f = f * f * (3 - 2 * f)
        c = np.array([.62, 1.35, 1.86])
        st = np.array([.02, 1.0, 1.40]) + (q[:, :3] - .5) * .06
        sw = np.sin(PI * f)[:, None] * np.column_stack([.28 * np.sin(6 * f + 5 * q[:, 3]), .2 * (q[:, 1] - .5), .25 * np.cos(5 * f + 5 * q[:, 3])])
        P = st + (c + SPH - st) * f[:, None] + sw
        g = np.clip((u - .80) / .20 * (.6 + .8 * q[:, 3]), 0, 1)
        P = P + np.column_stack([.9 * g + .1 * np.sin(8 * g + 6 * q[:, 0]), .4 * g, 1.1 * g * (.3 + q[:, 1])])
        fa = np.clip((lt * 1.4 + q[:, 0]) % 1, 0, 1)
        vis = (f > 0) | (rub & (q[:, 2] < .08))
        if rub:
            P[:, 2] -= .45 * fa * (f <= 0)
        DU.set(P, (.0018 + .0048 * q[:, 3]) * vis * (1 - g) + 1e-5)
        cam((lerp(.85, -.35, ease(u)), lerp(-.75, -1.25, u), lerp(1.45, 1.35, u)), (lerp(.05, .20, u), 1.3, lerp(1.38, 1.55, u)), 24, roll=lerp(-.07, .06, u))
        return {}
    return anim


def s_tick(S, T):
    """That is why they found no stone! And that is why they found no hole! Burghi in front of the wall of his case: two big question marks of tin; at each word he hangs a little tin tick over one; the wall bows to him and falls on him."""
    A.air("dawn", 1.)
    A.ground((160, 160), 45, .08, 75)
    A.Wood(120, 75, (-16, 16, 5, 34), "bare", (4.6, 7.2), slim=1.1)
    BD = K.empty("bd", (0, 1.95, 0))
    K.prim("cube", "bd", R.mat("crk", (.42, .23, .08), .95, bump=.8, bscale=24), BD, loc=(0, 0, 1.25), scale=(1.25, .03, .72), size=2)
    A.frame([(-1.25, -.02, .53), (1.25, -.02, .53), (1.25, -.02, 1.97), (-1.25, -.02, 1.97), (-1.25, -.02, .53)], .045, A.WOOD(), BD)
    for x in (-1., 1.):
        K.tube("bd", [(x, 0, 0), (x, 0, .55)], .04, A.WOOD(), BD)
    RK = A.Rock((-.74, -.13, 1.42), .23, 3, face=False, par=BD)
    K.prim("torus", "bd", A.STONE(), BD, loc=(.74, -.07, 1.40), rot=(PI / 2, 0, 0), major_radius=.22, minor_radius=.055, major_segments=60)
    K.prim("cylinder", "bd", A.BLACK(), BD, loc=(.74, -.04, 1.40), rot=(PI / 2, 0, 0), radius=.20, depth=.02, vertices=50)
    TK = []
    for x in (-.74, .74):
        e = K.empty("tk", (x, -.42, 1.42), BD)
        A.frame([(-.24, 0, .02), (-.06, 0, -.20), (.30, 0, .28)], .045, K.pbr("tck", (.16, .52, .06), .3, coat=.8, emit=(.2, .6, .05), es=.25), e)
        TK.append(e)
    b = A.burghi()
    DU = W.Dots(420, (.60, .42, .18), .2, "du")
    q = np.random.default_rng(3).random((420, 4))
    A.key(1.2, (0, 1.4, 1.2))

    def anim(t, lt, u):
        s = math.sin(lt * 5)
        for e, a in zip(TK, (.26, .60)):
            k = seg(u, a, a + .08)
            e.scale = (1e-4 if k <= 0 else 1 + 1.2 * (1 - ease(k)),) * 3
        f = seg(u, .80, .94)
        BD.rotation_euler.x = (PI / 2 - .10) * f * f + .02 * math.sin(lt * 9) * (.66 < u < .8)
        x = lerp(-.28, .28, ease(seg(u, .40, .56)))
        dn = ease(seg(u, .885, .94))
        bu(T, t, lt, b, x, 1.10, .15 * s, z=.02 - .85 * dn, look=(-.6 * (u < .45) + .6 * (.5 < u < .75), .3), wide=.9 + .3 * (u > .8), brow=.0, tilt=.08 * s, arms=(2.4 if .16 < u < .42 else 1.4, 2.4 if .50 < u < .76 else 1.4), blink=lt - 1.6)
        g = np.clip((u - .93) * 14 * (.5 + q[:, 0]), 0, 1)
        a = 6.283 * q[:, 1]
        DU.set(np.column_stack([(.9 + .9 * g) * np.cos(a), .75 + (.7 + .8 * g) * np.sin(a), .05 + .4 * g * q[:, 2]]), (.012 + .03 * q[:, 3]) * (g > 0) * (1 - g) + 1e-5)
        cam((lerp(-.95, .75, ease(u)), lerp(-1.75, -2.2, u), lerp(1.1, 1.5, u)), (0, 1.5, lerp(1.25, 1.08, u)), 22, roll=lerp(-.07, .07, u))
        return {}
    return anim


def s_glow(S, T):
    """And perhaps the dust high in the sky is what lit the night of London. The golden veil flies over the curve of the earth into the night; below it the clock tower, the owls; the light falls down like a curtain; one owl puts on a sleeping mask."""
    A.air("night", 1.6)
    from f1803_london import terrace, tower, owl
    K.prim("cube", "rd", R.mat("cob", (.17, .14, .085), .6, bump=1., bscale=5, coat=.25), None, loc=(0, 30, -.05), scale=(60, 60, .05), size=2)
    terrace(-14, 17, 9, 2)
    terrace(2, 15, 8, 3)
    tower((-1.6, 13, 0), 1.25)
    K.tube("ob", [(-.4, 1.7, .95), (.6, 1.66, 1.0), (2.4, 1.7, 1.12)], .06, A.BARK(), None, [.8, 1, 1.2])
    OW = [owl((.35 + .56 * i, 1.66, 1.09 + .03 * i), None, (.95, 1.08)[i]) for i in range(2)]
    MK = K.empty("mk", (0, 0, 0))
    K.tube("mk", [(-.15, .02, 0), (-.08, -.10, 0), (0, -.12, .01), (.08, -.10, 0), (.15, .02, 0)], .062, R.mat("msk", (.42, .13, .02), .7, bump=.3, bscale=40), MK, [.6, 1, .7, 1, .6])
    n = 7000
    q = np.random.default_rng(3).random((n, 4))
    DU = W.Dots(n, (1, .62, .20), 1.5, "du")
    l = K.light("AREA", (0, 8, 16), 0, (1, .66, .26), 14, (0, 8, 0))
    l2 = K.light("AREA", (-1.6, -1.6, 3.6), 30, (1, .72, .34), 1.4, (.6, 1.7, 1.4))
    l2.visible_glossy = False

    def anim(t, lt, u):
        k = ease(seg(u, .02, .55))
        X = -24 + 48 * q[:, 0]
        fr = lerp(26, -26, k)
        on = 1 / (1 + np.exp(-(X - fr) * .9))
        Z = 12.5 + 2.2 * np.sin(X * .22 + lt * .5) + 4.5 * q[:, 2] ** 2 + .6 * np.sin(q[:, 1] * 20 + lt)
        DU.set(np.column_stack([X, 22 + 6 * np.sin(X * .3 + 6 * q[:, 1]) + 5 * q[:, 1], Z]), (.018 + .045 * q[:, 3]) * on + 1e-5)
        l.data.energy = 9000 * k
        l2.data.energy = 30 + 170 * k
        for i, (E, act) in enumerate(OW):
            o = ease(seg(u, .40 + .08 * i, .48 + .08 * i))
            act(lt, (1 - .9 * o, 1 - .9 * o), -.5 * o * (1 - seg(u, .72, .8)), .12 * math.sin(lt * 1.4 + i))
        m = ease(seg(u, .74, .82))
        MK.location = (.91, 1.60, 1.09 + .03 + .56 * 1.08 + .02 + .35 * (1 - m)) if m > 0 else (0, -50, 0)
        cam((lerp(1.6, .2, ease(u)), lerp(-1.3, -2.0, u), lerp(1.0, 1.5, u)), (lerp(.3, -.1, u), 5, lerp(3.4, 3.0, u)), 19, roll=lerp(.08, -.05, u))
        return {}
    return anim
