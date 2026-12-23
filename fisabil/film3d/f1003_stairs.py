"""FILM 10, scene 3: down the wall of the old sea, two kilometres of steps. No lift. And one sentence that nobody should ever say on a staircase.

Lines: 0 Z now we walk on the wall of the sea | 1 B how many steps are left? | 2 Z the water went down about two kilometres in the east | 3 B two kilometres?! and where is the lift?! | 4 Z and in the west less than one | 5 B then I move the hotel to the west!
6 Z and the deeper we go, the hotter it gets | 7 B Ziad... my wheel sticks to the ground! | 8 Z do not look down | 9 B why do you always say that? now I have looked! | (he slides down on his tray)
"""
import math
import random

try:
    import bpy
    import cast as C
    import hotel as H_
    import kit as K
    import nerves as W
    import numpy as np
    import space3 as S3
    import tambora as TB
    import villa as V
    from f402_crowd import place
    from mathutils import Vector
    from m001_knock import HANG, UP, cam, hands, live
    seg, ease, lerp = K.seg, K.ease, K.lerp
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
FULL = ("s_slide",)
SOURCES = [(2, 2, "CNRS 2024"), (4, 4, "CNRS 2024")]


def shots(T):
    w = T.w
    return [dict(t0=0, f=live(s_wall)), dict(t0=w(1) - .3, f=live(s_count)), dict(t0=w(2) - .3, f=live(s_two)), dict(t0=w(3) - .3, f=live(s_lift)), dict(t0=w(4) - .3, f=live(s_west)), dict(t0=w(5) - .3, f=live(s_move)),
            dict(t0=w(6) - .3, f=live(s_hot)), dict(t0=w(7) - .3, f=live(s_stick)), dict(t0=w(8) - .3, f=live(s_dont)), dict(t0=w(9) - .3, f=live(s_look)), dict(t0=T.we(9) + .25, f=live(s_slide))]


def sun_on_wall(k=1., tgt=(0, 0, 1)):
    K.world((.10, .10, .085), 1)
    K.light("SUN", (0, 0, 9), 3.4 * k, (1, .80, .54), .03, None).rotation_euler = (.75, -.55, 0)
    for loc, p, c, s in (((-2.4, -4.2, 3.2), 190, (1, .84, .60), 1.8), ((3.4, -3.0, 1.4), 90, (.44, .86, .82), 1.8)):
        K.light("AREA", (tgt[0] + loc[0], tgt[1] + loc[1], tgt[2] + loc[2] - 1), p * k, c, s, tgt).visible_glossy = False


def far_side(y=46., z=-16., look="day"):
    H_.gradient((0, y, z - 6), (y * 4, y * 1.5), H_.SKY[look]["sky"], .95)


def s_wall(S, T):
    """Two small figures on a staircase in a huge striped wall: shells in the stone, a boat hanging by its rope, and the hotel is a yellow tooth far up on the edge."""
    sun_on_wall()
    far_side()
    zf, E = H_.ledge(0, .58, 1.5, 40, .42, 1, H=11.)
    HT = H_.Hotel((-10.5, 5.2, 14.2), .62, 0)
    BT = H_.rowboat((2.7, .72, -1.55 + 2.1), (1.25, .3, .12), 1.15)
    K.tube("rp", [(2.2, .9, 2.6), (2.3, .7, 1.6), (2.0, .55, 1.0)], .02, K.pbr("ropb", (.62, .46, .24), .9))
    z = H_.ziad((0, 0, 0), 1.15)
    b = H_.burghi()

    def anim(t, lt, u):
        v = .55
        for o, x0 in ((z, -.1), (b, -1.15)):
            x = x0 + v * lt
            h = .43 * .58 * ((x / .42 + .5) % 1)
            o.location = (x, -.10, zf(x) + .02 + .07 * abs(math.sin(PI * (x / .42 + .5))) * (o is b) - 0 * h)
        b.rotation_euler = (0, 0, PI / 2 - .45)
        C.act(t, 0, look=(.3, -.5), wide=.7, brow=-.6, arms=(1.2 + .3 * math.sin(lt * 8), 1.2 - .3 * math.sin(lt * 8)), blink=lt - 1.2)
        hands(z, ((.36, -.14 + .10 * math.sin(lt * 5), 1.02, .1, .8), (-.36, -.14 - .10 * math.sin(lt * 5), 1.02, .1, .8)), None, 1)
        K.face(z, brows=.3, jaw=T.amp(t, "Z"), yaw=-.45, pitch=.05, blink=lt - 1.8)
        S3.wear(z)
        x = -.6 + v * lt
        k = ease(u)
        cam((lerp(x + 1.6, x + 1.2, k), lerp(-3.4, -11.5, k ** 1.3), lerp(zf(x) + 1.2, 1.6, k)), (lerp(x, x + .2, k), .3, lerp(zf(x) + 1.0, .5, k)), 25, roll=lerp(-.05, .04, u))
        return {}
    return anim


def s_count(S, T):
    """How many steps are left? He hops from step to step and counts on his claws, a tray under his arm; each hop, a cloud of dust and a small snail looks out of its shell."""
    sun_on_wall()
    far_side()
    zf, E = H_.ledge(0, .58, 1.6, 26, .42, 2)
    b = H_.burghi()
    TR = K.prim("cylinder", "try", K.pbr("5s", (.75, .78, .80), .15, 1.), None, radius=.30, depth=.018, vertices=70, bevel=.007)
    PF = [K.prim("uv_sphere", "pf", K.pbr("dst", (.90, .66, .40), 1., alpha=.28), None, segments=18, ring_count=12) for _ in range(12)]
    P = .62

    def anim(t, lt, u):
        n, f = int(lt / P), (lt / P) % 1
        x = -1.0 + .42 * (n + ease(seg(f, .35, .85)))
        x0, x1 = -1.0 + .42 * n, -.58 + .42 * n
        z_ = lerp(zf(x0 + .01), zf(x1 + .01), seg(f, .35, .85)) + .30 * math.sin(PI * seg(f, .35, .85))
        place(b, x, -.15, z_ + .01, .55)
        b.rotation_euler.y = .06 * math.sin(lt * 9)
        sq = math.exp(-7 * f) if n else 0
        b.scale = (1 + .05 * sq, 1 + .05 * sq, 1 - .08 * sq)
        C.act(t, T.amp(t, "B"), look=(.2, -.6), wide=.5, brow=-.5, yaw=.10, nod=.10, arms=(2.1 + .4 * math.sin(lt * 10), .55), blink=lt - 1.1)
        bpy.context.view_layer.update()
        h = bpy.data.objects["b_hand.1"].matrix_world.translation
        TR.location, TR.rotation_euler = (h.x + .02, h.y + .08, h.z - .05), (1.35, .3, .4)
        for i, o in enumerate(PF):
            a = i * 2 * PI / 12
            r = .12 + .5 * f
            o.location = (x0 + r * math.cos(a), -.15 + .6 * r * math.sin(a), zf(x0 + .01) + .05 + .10 * f)
            o.scale = (.10 * math.sin(PI * min(1, f * 1.4 + .05)) * (n > 0) + .0005,) * 3
        cx = -1.0 + .42 * lt / P
        cam((cx + lerp(1.7, .2, ease(u)), lerp(-3.0, -2.7, u), -.58 * cx + lerp(.9, 1.5, u)), (cx + .15, 0, -.58 * cx + lerp(.92, .85, u)), 25, roll=lerp(-.09, .05, u))
        return {}
    return anim


def s_two(S, T):
    """Two kilometres. The wall as a ruler: a rope runs down it with a red knot at every hundred metres, a lift of seven towers stands on the bottom and still does not reach the edge."""
    H_.air("day", tgt=(0, -4, 6), sunx=-16, y=70, z=-3, disc=False)
    H_.salt((160, 90), 0., .8, mat=K.pbr("sfl", (.78, .46, .19), .9, bump=.6, bscale=3., col2=(.98, .86, .58), cscale=.25))
    n, m = 220, 90
    v = []
    for j in range(m):
        for i in range(n):
            X, Z = lerp(-34, 34, i / (n - 1)), 13.0 * j / (m - 1)
            v.append((X, 7.5 + .20 * Z + 2.4 * K.fbm(X * .12, 2., 1, 5) + .8 * K.fbm(X * .4, Z * .4, 5, 5) + .25 * math.sin(Z * 4.4), Z))
    o = K.mesh("wl", v, [(j * n + i, j * n + i + 1, (j + 1) * n + i + 1, (j + 1) * n + i) for j in range(m - 1) for i in range(n - 1)], TB.painted("wlm", .95, .8, 2., emit=.38), None)
    TB.paint(o, lambda c, nn: (*H_.strata(c.z, c.x, c.y, 1.0), 1.))
    H_.Hotel((3.4, 11.4, 13.0), .42)
    rp = K.pbr("rop2", (.92, .80, .52), .9)
    K.tube("rp", [(1.6, 6.6, 0), (1.6, 6.9, 6.5), (1.6, 8.6, 13.1)], .045, rp)
    RD = K.pbr("prt", H_.RED, .55)
    KN = []
    for i in range(21):
        q = i / 20
        KN.append((K.prim("uv_sphere", "kn", RD if i % 5 else K.pbr("kny", (.95, .55, .04), .4, emit=(1, .5, .05), es=.6), None, loc=(1.6, lerp(lerp(6.6, 6.9, min(1, q * 2)), 8.6, max(0, q * 2 - 1)) - .02, 13.0 * q), segments=20, ring_count=14, radius=.13 if i % 5 else .22), 13. * q))
    GR = K.pbr("twr", (.05, .24, .24), .35, .2, coat=.4)
    LT = K.pbr("twl", (1, .8, .4), .4, emit=(1, .66, .25), es=1.2)
    TW = []
    for j in range(2):                                                                     # two of the highest towers on Earth, one on the other
        E = K.empty("tw", (-2.6, 5.4, 5.35 * j))
        z0 = 0
        for k, (r, h) in enumerate(((.62, 1.2), (.52, 1.1), (.42, 1.0), (.32, .8), (.20, .6), (.07, .65))):
            K.prim("cylinder", "tw", GR, E, loc=(0, 0, z0 + h / 2), radius=r, depth=h, vertices=9)
            for a in range(9):
                K.prim("cube", "tw", LT, E, loc=(r * .985 * math.cos(a * 2 * PI / 9 + .35), r * .985 * math.sin(a * 2 * PI / 9 + .35), z0 + h * .5), rot=(0, 0, a * 2 * PI / 9 + .35), scale=(.008, .035, h * .40), size=2)
            z0 += h
        TW.append(E)
    d = T.we(2) - T.w(2) + .3

    def anim(t, lt, u):
        for i, (o_, h) in enumerate(KN):
            on = lt - .25 - (20 - i) * (d * .6) / 20
            o_.scale = (max(.001, min(1, on * 7)) * (1 + .5 * math.exp(-6 * max(0, on)) * (on > 0)),) * 3
        for j, E in enumerate(TW):
            q = ease(seg(lt, .3 + .7 * j, .9 + .7 * j))
            E.scale = (1, 1, max(.001, q * (1 + .10 * math.sin(PI * seg(lt, .8 + .7 * j, 1.15 + .7 * j)))))
        k = ease(u)
        cam((lerp(2.6, -1.2, k), lerp(-5.5, -15.5, k), lerp(11.5, 2.2, k)), (lerp(1.6, .4, k), 7, lerp(11.6, 5.2, k)), 18.5, roll=lerp(.06, -.03, u))
        return {}
    return anim


def s_lift(S, T):
    """And where is the lift?! He finds a button in the rock, presses it; a golden door slides open with a bell: behind it is rock, and a crab who works here."""
    sun_on_wall(1.05)
    far_side()
    zf, E = H_.ledge(0, .0001, 1.7, 22, .42, 5)
    go, bk = H_.GOLD(), H_.BLACK()
    F = K.empty("lf", (.55, .56, .02))
    for x in (-.60, .60):
        K.prim("cube", "lf", go, F, loc=(x, 0, .92), scale=(.07, .14, .92), size=2, bevel=.02)
    K.prim("cube", "lf", go, F, loc=(0, 0, 1.90), scale=(.67, .14, .10), size=2, bevel=.02)
    V.lathe("lf", [(0, .10), (.10, .10), (.20, .04), (.22, 0), (0, 0)], go, F, n=50).location = (0, -.10, 1.98)
    K.prim("cube", "lf", bk, F, loc=(0, .10, .92), scale=(.55, .02, .92), size=2)
    DR = []
    for q in (-1, 1):
        D = K.empty("ld", (q * .27, -.03, .92), F)
        K.prim("cube", "lf", K.pbr("lfd", (.72, .42, .10), .3, .9), D, scale=(.27, .025, .90), size=2, bevel=.01)
        for i in range(4):
            K.prim("cube", "lf", go, D, loc=(0, -.03, -.66 + .44 * i), scale=(.20, .010, .16), size=2, bevel=.01)
        DR.append((D, q))
    rk = K.prim("ico_sphere", "rk", K.pbr("rks", (.55, .30, .12), .95, bump=1., bscale=5, col2=(.38, .18, .07), cscale=2), F, loc=(0, .16, .85), scale=(.62, .20, .95), subdivisions=5)
    for v in rk.data.vertices:
        v.co *= 1 + .16 * K.fbm(v.co.x * 2.4, v.co.y * 2.4, v.co.z * 2.4, 4)
    CR, mv = H_.A.crab(None, (.90, .14, .02), 1.7)
    cp = K.empty("ccp", (0, .0, .165), CR)
    V.lathe("cc", [(.055, 0), (.056, .035), (.03, .042), (0, .042)], K.pbr("prt", H_.RED, .55), cp, n=30)
    BT = K.prim("cylinder", "bt", K.pbr("btn", (1, .5, .05), .3, coat=.6, emit=(1, .45, .05), es=1.), None, loc=(-.22, .52, 1.05), rot=(PI / 2, 0, 0), radius=.05, depth=.05, vertices=30, bevel=.01)
    b = H_.burghi()
    d = T.we(3) - T.w(3) + .3

    def anim(t, lt, u):
        pr = seg(lt, d * .48, d * .52) * (1 - seg(lt, d * .56, d * .60))
        op = ease(seg(lt, d * .62, d * .78))
        BT.location.y = .52 + .03 * pr
        for D, q in DR:
            D.location.x = q * (.27 + .50 * op)
            D.scale.x = 1 - .72 * op
        mv(lt, .5 + .5 * math.sin(lt * 9))
        CR.location = (.55, .22 - .12 * op, .02 + .04 * abs(math.sin(lt * 10)) * op)
        CR.scale = (1.7 * max(.001, seg(lt, d * .60, d * .64)),) * 3
        place(b, lerp(-.75, -.52, seg(lt, d * .3, d * .45)), -.12, .02, lerp(.1, 2.2, seg(lt, d * .28, d * .40)) * (1 - op) + .75 * op)
        C.act(t, T.amp(t, "B"), look=(.5, lerp(.3, -.5, op)), wide=lerp(.6, 1., op), brow=lerp(-.6, -1, op), yaw=.1, arms=(1.2 + .5 * pr, 1.5), blink=lt - d * .5, shake=.4 * op)
        cam((lerp(-1.5, .5, ease(u)), lerp(-3.2, -3.0, u), lerp(1.0, 1.35, u)), (lerp(-.10, .18, u), .2, lerp(1.0, .95, u)), 25, roll=lerp(-.06, .06, u))
        return {}
    return anim


def s_west(S, T):
    """In the west, less than one kilometre. Two glass tubes side by side on a brass stand, one more than twice as deep as the other; the blue sinks in both, the short one is soon empty."""
    H_.room((.62, .22, .07), low=False, tgt=(0, .5, 1.1), y=2.4)
    tl = K.pbr("tbt", (.30, .11, .035), .4, coat=.5, bump=.4, bscale=6)
    K.prim("cube", "tb", tl, None, loc=(0, .6, -.05), scale=(5, 1.4, .05), size=2, bevel=.02)
    gl, wt = K.pbr("gls", (.80, .95, .92), .02, coat=1., alpha=.10), K.pbr("wtq", (.01, .34, .36), .08, coat=1., emit=(.0, .22, .22), es=.25)
    TB_ = []
    top = 2.35
    for x, dp, r in ((.62, 2.0, .20), (-.62, .85, .20)):                                   # east 2 km, west .85 km, same scale
        zb = top - dp * 1.0
        V.lathe("tu", [(0, 0), (r * .6, .02), (r, .12), (r, dp), (r * 1.10, dp + .03)], gl, None, n=60).location = (x, .6, zb)
        o = K.prim("cylinder", "wt", wt, None, radius=r * .90, depth=1., vertices=50)
        for z_ in np.arange(0, dp + .01, .25):
            K.prim("torus", "tk", H_.GOLD(), None, loc=(x, .6, top - z_ + .001), major_radius=r * 1.02, minor_radius=.006 if round(z_ * 4) % 4 else .013, major_segments=50)
        if zb > .2:
            K.tube("sd", [(x, .6, 0), (x, .6, zb * .5), (x, .6, zb)], .035, H_.GOLD())
        K.prim("cylinder", "sd", H_.GOLD(), None, loc=(x, .6, .02), radius=.24, depth=.04, vertices=60, bevel=.01)
        TB_.append((o, x, dp, zb))
    for (x, dp, r), n in zip(((.62, 2.0, .2),), ("٢",)):              # the length under each tube
        P = K.empty("nm", (x, .28, .16 if dp > 1 else .16))
        V.digits(n, K.pbr("nmm", (1, .72, .20), .3, coat=.6, emit=(1, .5, .08), es=.5), .42, .012, .004, P, (0, 0, 0))
    b = H_.burghi()
    SH = []
    for x in (.62, -.62):
        E = H_.rowboat((x, .6, 0), (0, 0, .5), .12, (.80, .20, .04))
        SH.append(E)
    d = T.we(4) - T.w(4) + .3

    def anim(t, lt, u):
        k = ease(seg(lt, .2, d * .92))
        for (o, x, dp, zb), s in zip(TB_, SH):
            L = max(.05, dp - .06 - 2.0 * k)
            o.scale.z = L
            o.location = (x, .6, zb + .03 + L / 2)
            s.location.z = zb + .03 + L - .015
            s.rotation_euler = (.10 * math.sin(lt * 5 + x), .12 * math.sin(lt * 4) if L > .06 else .5, .5 + lt * .5)
        place(b, -1.75, .85, 0, .75)
        C.act(t, 0, look=(.7, lerp(.8, -.1, k)), wide=.8, brow=lerp(-.2, .8, seg(k, .3, .5)), yaw=.15, nod=-.05, arms=(1.2, lerp(1.2, 2.2, seg(k, .4, .6))), blink=lt - 1.5)
        cam((lerp(1.4, -.5, ease(u)), lerp(-3.4, -3.7, u), lerp(1.9, 1.45, u)), (lerp(.2, -.15, u), .6, lerp(1.45, 1.28, u)), 25, roll=lerp(.05, -.05, u))
        return {}
    return anim


def s_move(S, T):
    """Then I move the hotel to the west! The whole house on roller skates, the camel pulls, the shutters clap, the laundry flies; he sits on the roof and points with his feather."""
    H_.air("dusk", tgt=(0, 0, 1.6), sunx=-9, y=50, z=-6)
    H_.salt(scale=.9)
    H_.walls(42, 6., 4, 110)
    HT = H_.Hotel((1.3, .8, .32), .46, 0)
    WH = []
    for x in (-1.1, 0, 1.1):
        for y in (-.02, .82):
            E = K.empty("wh", (1.3 + x, .8 + y, .16))
            K.prim("cylinder", "wh", K.pbr("whm", (.90, .50, .05), .4, coat=.5), E, rot=(PI / 2, 0, 0), radius=.16, depth=.10, vertices=40, bevel=.02)
            for q in range(3):
                K.prim("cube", "wh", K.pbr("whd", (.30, .10, .03), .6), E, rot=(0, q * PI / 3, 0), scale=(.13, .055, .018), size=2)
            WH.append(E)
    CM = H_.Camel((-2.0, .75, 0), -PI / 2, .95, ring=False)
    CM.E.rotation_euler.z = -PI / 2
    rp = K.pbr("ropb", (.62, .46, .24), .9)
    for z_ in (.75, .95):
        K.tube("rp", [(-1.55, .55 if z_ < .8 else .95, z_ + .1), (-.8, .75, z_ - .05), (-.12, .75, z_ - .1)], .016, rp)
    b = H_.burghi()
    b.scale = (.62,) * 3
    P = K.empty("pn", (0, 0, 0))
    K.tube("pn", [(0, 0, 0), (.02, 0, .10), (.06, 0, .22)], .010, K.pbr("pnf", (.90, .56, .10), .7), P, [.4, 1.2, 3.])
    import race as R
    DU = R.Dust(26, seed=3, size=.20)

    def anim(t, lt, u):
        x = -1.35 * lt
        HT.E.location = (1.3 + x, .8, .32 + .025 * abs(math.sin(lt * 11)))
        HT.E.rotation_euler.y = .025 * math.sin(lt * 7)
        HT.open(0, lambda i, j: .55 + .42 * math.sin(lt * 9 + i * 2 + j * 3))
        for i, E in enumerate(WH):
            E.location.x = 1.3 + (-1.1, 0, 1.1)[i // 2] + x
            E.rotation_euler.y = -lt * 1.35 / .16
        CM.E.location.x = -2.0 + x
        a = lt * 9
        CM.pose(t, look=(0, 0), nod=.10 * math.sin(a), up=.03 * abs(math.sin(a)), mouth=.4, legs=[(.5 * math.sin(a), .3 + .3 * math.cos(a)), (.5 * math.sin(a + PI), .3 + .3 * math.cos(a + PI)), (.5 * math.sin(a + PI), .3), (.5 * math.sin(a), .3)])
        for o in bpy.data.objects:
            if o.name.startswith("rp"):
                o.location.x = x
        place(b, 1.0 + x, .95, 3.42 + .03 * abs(math.sin(lt * 11)), -.75)
        C.act(t, T.amp(t, "B"), look=(-.7, .1), wide=.7, brow=1., yaw=-.1, arms=(2.1, .8 + .3 * math.sin(lt * 9)), blink=lt - 1.2)
        bpy.context.view_layer.update()
        h = bpy.data.objects["b_hand.-1"].matrix_world.translation
        P.location, P.rotation_euler = h, (0, -.7, 0)
        DU.move(t, (2.9 + x, .6), (1, 0), 1., 1.1)
        cam((x + lerp(-2.6, .6, ease(u)), lerp(-6.4, -7.4, u), lerp(.8, 2.0, u)), (x + lerp(-.2, .1, u), .6, lerp(1.6, 1.75, u)), 27, roll=lerp(-.07, .05, u))
        return {}
    return anim


def s_hot(S, T):
    """The deeper, the hotter. A thermometer as tall as a door leans on the wall; the red climbs with every step that Ziad goes down; at the end the bulb whistles steam."""
    sun_on_wall(1.15)
    far_side(look="copper")
    zf, E = H_.ledge(0, .50, 1.7, 30, .42, 7)
    z = H_.ziad((0, 0, 0), .55)
    TH = K.empty("th", (1.35, .42, zf(1.35) + .0))
    TH.rotation_euler = (-.12, .07, 0)
    K.prim("cube", "th", K.pbr("thw", H_.CREAM, .5, coat=.3), TH, loc=(0, .04, 1.05), scale=(.20, .03, 1.02), size=2, bevel=.05)
    K.prim("cylinder", "th", K.pbr("gls", (.80, .95, .92), .02, coat=1., alpha=.16), TH, loc=(0, -.02, 1.15), radius=.048, depth=1.55, vertices=30)
    rd = K.pbr("thr", (.85, .04, .01), .2, coat=1., emit=(1, .06, .01), es=.5)
    K.prim("uv_sphere", "th", rd, TH, loc=(0, -.03, .26), radius=.125, segments=36, ring_count=24)
    MR = K.prim("cylinder", "th", rd, TH, loc=(0, -.02, .3), radius=.034, depth=1., vertices=24)
    for i in range(15):
        K.prim("cube", "th", K.pbr("bli", (.05, .10, .10), .6), TH, loc=(.115, -.0, .50 + .09 * i), scale=(.045 if i % 5 == 0 else .025, .012, .006), size=2)
    ST = [(K.prim("uv_sphere", "st", K.pbr("stm", (1, .98, .92), 1., alpha=.20), None, segments=20, ring_count=12), i / 14) for i in range(14)]
    SW = W.Dots(26, (.5, .9, .9), .3, "sw")

    def anim(t, lt, u):
        x = -.95 + .42 * lt / .95
        n, f = math.floor((x / .42) + .5), ((x / .42) + .5) % 1
        za = zf(x)
        z.location = (x, -.10, za + .02 + .42 * .50 * max(0, .25 - f) / .25)
        hands(z, ((.34, -.18, 1.04, .1, .8), (-.30, -.34, 1.46 + .05 * math.sin(lt * 12), .5, .4)), None, 1)
        K.face(z, brows=-.3, lids=.35, jaw=T.amp(t, "Z"), yaw=.12, pitch=.05, blink=lt - 1.4)
        S3.wear(z)
        k = ease(seg(lt, .2, 2.6))
        L = lerp(.35, 1.52, k) + .012 * math.sin(lt * 20)
        MR.scale.z, MR.location.z = L, .30 + L / 2
        for o, a in ST:
            s = (lt * .9 + a) % 1
            p = TH.matrix_world @ Vector((0, -.02, 1.95))
            on = seg(lt, 2.0, 2.5)
            o.location = (p.x + (.45 * s if a > .5 else -.45 * s), p.y, p.z + .45 * s ** .6)
            o.scale = ((.03 + .11 * s) * on * (1 - .3 * s) + .0005,) * 3
        hd = z.matrix_world @ Vector((0, -.10, 1.62))
        SW.set([(hd.x + .22 * math.cos(i * 2.4) * (1 + .7 * ((lt * 1.1 + i / 26) % 1)), hd.y - .05, hd.z + .14 - .5 * ((lt * 1.1 + i / 26) % 1) ** 2 + .08 * math.sin(i)) for i in range(26)], [.011] * 26)
        cam((lerp(-1.1, 1.0, ease(u)) + .2, lerp(-3.3, -3.0, u), lerp(1.35, .85, u)), (lerp(.05, .45, u), 0, lerp(1.10, .72, u)), 25, roll=lerp(-.07, .05, u))
        return {}
    return anim


def s_stick(S, T):
    """My wheel sticks to the ground! Close at the floor: rubber like chewing gum between the tyre and the rock, it stretches, sings, and pulls him back."""
    sun_on_wall(1.1)
    far_side(look="copper")
    zf, E = H_.ledge(0, .0001, 1.9, 22, .42, 9)
    b = H_.burghi()
    gm = K.pbr("gum", (.030, .028, .030), .35, coat=.6)
    N, M = 9, 7
    GU = [K.tube("gu", [(0, 0, 0), (0, 0, .5), (0, 0, 1)], .020, gm, None, [1.8, .55, 1.4]) for _ in range(N)]
    PL = K.prim("uv_sphere", "gu", gm, None, loc=(0, -.1, .012), scale=(.19, .15, .014), segments=40, ring_count=12)

    def anim(t, lt, u):
        f = (lt / .85) % 1
        h = .34 * math.sin(PI * min(1, f / .72)) ** .8 if f < .72 else 0
        sn = math.exp(-8 * (f - .72)) if f > .72 else 0
        place(b, .06 * math.sin(lt * 3), -.1, .02 + h, -.15 + .1 * math.sin(lt * 2))
        b.rotation_euler.y = .10 * math.sin(lt * 8) * (h > .05)
        b.scale = (1 + .06 * sn, 1 + .06 * sn, 1 - .10 * sn)
        C.act(t, T.amp(t, "B"), look=(0, -.9), wide=.9, brow=-1., nod=.20, arms=(1.9 + .3 * math.sin(lt * 12), 1.9 - .3 * math.sin(lt * 12)), blink=lt - 1.3, shake=.5)
        for i, o in enumerate(GU):
            a = 2 * PI * i / N
            r0, r1 = .10 + .05 * (i % 2), .035
            o.location = (b.location.x * .3 + r0 * math.cos(a), -.1 + r0 * .8 * math.sin(a), .012)
            v = Vector((b.location.x + r1 * math.cos(a) * 1.2, -.1 + r1 * 2 * math.sin(a), .05 + h)) - o.location
            o.rotation_euler = v.to_track_quat("Z", "Y").to_euler()
            o.scale = (1, 1, max(.02, v.length))
        k = ease(u)
        cam((lerp(-1.2, .6, k), lerp(-1.7, -2.7, k), lerp(.22, .85, k)), (lerp(.0, .02, u), -.05, lerp(.32, .85, k)), 26, roll=lerp(-.10, .05, u))
        return {}
    return anim


def s_dont(S, T):
    """Do not look down. From above, straight over the edge: Ziad's straw hat, the end of the path, and a very long way to a very small white bottom."""
    K.world((.10, .10, .085), 1)
    K.light("SUN", (0, 0, 9), 3.4, (1, .80, .54), .03, None).rotation_euler = (.35, -.45, 0)
    K.light("AREA", (-2, -2.5, 6), 160, (1, .84, .60), 1.8, (0, 0, 1.4)).visible_glossy = False

    def fn(x, y):
        e = -.62 + .22 * K.fbm(x * .7, 2, 0, 4)
        q = max(0, e - y)
        return -(q * 5.5 + .5 * math.sin(q * 5)) if q < 3.6 else -19.8 - .5 * math.sin(18.) - 1.2 * min(q - 3.6, 6)
    o = K.terrain("dn", TB.painted("dnm", .95, .8, 3.), (30, 22), 300, fn)
    TB.paint(o, lambda c, n: TB.mix(H_.SALT, H_.strata(c.z, c.x, c.y, 1.1), seg(c.z, -20.6, -18.5)))
    H_.salt((90, 110), -20.5, y0=-114, mat=K.pbr("sfl", (.78, .46, .19), .9, bump=.6, bscale=3., col2=(.98, .86, .58), cscale=.16))
    for i, (x, y) in enumerate(((-1.6, -7.2), (2.2, -6.2), (.4, -8.4))):
        H_.rowboat((x, y, -21.4), (.5, .1, i * 2.1), .9, ((.02, .28, .28), (.62, .14, .03), (.80, .50, .08))[i])
    z = H_.ziad((-.42, -.10, 0), .2)
    b = H_.burghi()
    PB = K.prim("ico_sphere", "pb", K.pbr("pbl", (.30, .16, .07), .9), None, subdivisions=3, radius=.05)

    def anim(t, lt, u):
        hands(z, HANG, ((.52, -.10, 1.24, .1, .2), (-.42, -.20, 1.14, .1, .4)), ease(seg(lt, .1, .5)))
        K.face(z, brows=.5, lids=.1, jaw=T.amp(t, "Z"), yaw=.3, pitch=-.15, blink=9)
        S3.wear(z)
        place(b, .50, .05, 0, .15)
        C.act(t, 0, look=(0, .6), wide=1., brow=-1, nod=-.1, arms=(.9, .9), blink=9, shake=.5)
        f = max(0, lt - .5)
        PB.location = (.15 + .1 * f, -.72 - 1.1 * f, .05 - 4.9 * f * f)
        k = ease(u)
        cam((lerp(.5, -.3, k), lerp(.9, .15, k), lerp(4.4, 5.2, k)), (lerp(.05, .0, k), lerp(-.55, -1.5, k), lerp(0, -3, k)), 24, roll=lerp(-.25, .20, u))
        return {}
    return anim


def s_look(S, T):
    """Why do you always say that? Now I have looked! His pupils go down like two lifts, the eyes grow, the cap jumps; the ground under him crumbles, one, two, and he is standing on air."""
    H_.air("day", tgt=(0, 0, 1), sunx=-10, y=62, z=-20)
    H_.walls(46, 10., 6, 120, z=-9)
    H_.salt((140, 90), -9., y0=-20, mat=K.pbr('sfl', (.78, .46, .19), .9, bump=.6, bscale=3., col2=(.98, .86, .58), cscale=.16))
    TPm = K.pbr("ldm", (.70, .46, .22), .95, bump=.8, bscale=6, col2=(.52, .28, .11), cscale=1.2)
    CH = []
    q = random.Random(4)
    for i in range(7):
        for j in range(4):
            x, y = -1.05 + .34 * i, -.45 + .34 * j
            o = K.prim("cube", "ch", TPm, None, loc=(x, y, -.25), rot=(0, 0, q.uniform(-.1, .1)), scale=(.175, .175, .25), size=2, bevel=.03)
            CH.append((o, x, y, math.hypot(x - 0, y) + q.uniform(0, .25), q.uniform(-3, 3)))
    b = H_.burghi()
    CP = bpy.data.objects["cap"]
    d = T.we(9) - T.w(9) + .3

    def anim(t, lt, u):
        dn = seg(lt, d * .50, d * .62)
        big = seg(lt, d * .62, d * .70)
        for o, x, y, r, s in CH:
            f = max(0, lt - (d * .74 + .16 * (2.0 - min(1.9, r)) * 1.2))
            o.location.z = -.25 - 4.9 * f * f
            o.rotation_euler.x = s * f
        place(b, 0, .05, 0, .12 * math.sin(lt * 1.4) * (1 - dn))
        C.act(t, T.amp(t, "B"), look=(lerp(.8, 0, dn), lerp(.2, -1.1, dn)), wide=lerp(.1, 1.15, big), brow=lerp(.4, -1, dn), yaw=lerp(.35, 0, dn), nod=.10 * dn, arms=(lerp(1.0, .5, dn) + 1.6 * big, lerp(1.0, .5, dn) + 1.6 * big), blink=lt - d * .3, shake=big)
        CP.location.z = .435 + .22 * math.sin(PI * seg(lt, d * .62, d * .82))
        k = ease(u)
        cam((lerp(-.9, .25, k), lerp(-2.7, -1.9, k), lerp(1.35, .75, k)), (0, 0, lerp(1.12, 1.18, u)), 25, roll=lerp(-.05, .07, u))
        return {}
    return anim


def s_slide(S, T):
    """Down on the tray: over layers, jumps, through a ship's rib cage, past a startled gull, two kilometres in four seconds."""
    H_.air("day", tgt=(0, 0, 1), sunx=-14, y=90, z=-30, disc=True)
    H_.gradient((-60, 0, -30), (200, 112), H_.SKY["day"]["sky"], .95).rotation_euler.z = PI / 2
    s = .55
    path = lambda x: (.55 * math.sin(x * .32), .45 * math.sin(x * .9) + .20 * math.sin(x * 2.1))

    def fn(x, y):
        yc, bz = path(x)
        r = abs(y - yc)
        return bz * math.exp(-(r / 3) ** 2) + .22 * min(3, r) ** 1.6 + .5 * K.fbm(x * .3, y * .3, 3, 5) * seg(r, .5, 2.) - .05
    nx, ny = 420, 90
    xs, ys = np.linspace(-6, 46, nx), np.linspace(-6, 14, ny)
    G = K.empty("gr", (0, 0, 0))
    v = [(x, y, fn(x, y) - s * x) for y in ys for x in xs]
    o = K.mesh("sl", v, [(j * nx + i, j * nx + i + 1, (j + 1) * nx + i + 1, (j + 1) * nx + i) for j in range(ny - 1) for i in range(nx - 1)], TB.painted("slm", .95, .8, 3.), G)
    TB.paint(o, lambda c, n: H_.strata(c.z, c.x, c.y, .75))
    rb = K.pbr("rib", (.24, .11, .04), .8, bump=.6, bscale=8)
    for i in range(7):                                                                     # the ribs of an old ship
        x = 14 + 1.1 * i
        yc, bz = path(x)
        z0 = bz - s * x
        h = 2.3 - .10 * abs(i - 3)
        K.tube("rb", [(x, yc - .5, z0 - .1), (x, yc - 1.35, z0 + h * .45), (x, yc - .8, z0 + h), (x, yc, z0 + h * 1.12), (x, yc + .8, z0 + h), (x, yc + 1.35, z0 + h * .45), (x, yc + .5, z0 - .1)], .085, rb, G)
    GL = H_.gull((9.3, path(9.3)[0] - .75, 0), 1.6, -.6)
    GL[0].location.z = fn(9.3, path(9.3)[0] - .75) - s * 9.3
    b = H_.burghi()
    TR = K.prim("cylinder", "try", K.pbr("5s", (.75, .78, .80), .15, 1.), None, radius=.42, depth=.020, vertices=70, bevel=.008)
    V.lathe("try", [(.40, 0), (.45, .05)], K.pbr("5s", (.75, .78, .80), .15, 1.), TR, n=60)
    SP = [(K.prim("ico_sphere", "sp", K.pbr("spk", (.62, .36, .15), .95), None, subdivisions=2, radius=.05), random.Random(i).random(), random.Random(i + 50).uniform(-1, 1)) for i in range(26)]

    def anim(t, lt, u):
        def pos(q):
            x = -3.5 + 7.6 * max(0, q) + .9 * max(0, q) ** 2
            yc, bz = path(x)
            return Vector((x, yc, bz - s * x))
        p = pos(lt)
        j = .55 * math.sin(PI * seg(lt, .85, 1.35)) + .8 * math.sin(PI * seg(lt, 2.1, 2.75))
        p.z += .03 + j
        a = pos(lt + .03) - pos(lt - .03)
        TR.location, TR.rotation_euler = p, (0, -math.atan2(a.z, a.x) + .35 * (j > .02), 0)
        place(b, p.x - .05, p.y, p.z + .02, .85)
        b.rotation_euler = (.0, .42 - .5 * (j > .02) * j + .05 * math.sin(lt * 25), .85)
        C.act(t, .6 + .4 * math.sin(lt * 23), look=(.4, -.1), wide=1.1, brow=-1., nod=-.1, arms=(2.7 + .2 * math.sin(lt * 21), 2.7 - .2 * math.sin(lt * 21)), blink=9, shake=1.)
        GL[1].rotation_euler = (0, 0, lerp(.8, -1.6, seg(p.x, 7, 11)))
        GL[0].location.z = fn(9.3, path(9.3)[0] - .75) - s * 9.3 + .5 * math.sin(PI * seg(p.x, 8.6, 11))
        for o_, q, y in SP:
            f = (lt * 2.4 + q) % 1
            r = pos(lt - .45 * f)
            o_.location = (r.x - .1, r.y + y * (.3 + .8 * f), r.z + .7 * f - .9 * f * f + .04)
            o_.scale = ((1 - f) * (j < .05) + .001,) * 3
        c = pos(lt - .02)
        cam((c.x + lerp(3.4, 2.7, u), c.y - lerp(2.9, 2.3, ease(u)), c.z + lerp(.55, .9, u)), (c.x + .2, c.y, c.z + .72 + .4 * j), 24, roll=lerp(-.12, .12, u) + .03 * math.sin(lt * 9))
        return {}
    return anim
