"""FILM 22, scene 15: the guard of sleep (the museum at night).

Lines: 0 B we are back. And it... is still asleep | 1 Z its name means shield of the north. And in its belly it is still summer | 2 B I came to fight it... | 3 Z and what will you do now? | 4 B I am its guard now! I want no noise! (the last pan falls; both freeze; one breath) |
5 Z Burghi... did you see its eyelid move? | 6 B no. And I will not look | 7 Z and you, if you slept all this time, what would they find in your pocket? | 8 B write to us! And follow us... quietly! | 9 Z and in the next film... a frog whose heart stops in winter! | 10 B poor thing. And when do we bury it? | 11 Z do not bury it. In spring... it will jump!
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
SOURCES = [(1, 1, "Royal Society Open Science 2020")]


def shots(T):
    w, e = T.w, T.we
    m1 = w(1) + (e(1) - w(1)) * .50
    m7 = w(7) + (e(7) - w(7)) * .52
    m9 = w(9) + (e(9) - w(9)) * .45
    return [dict(t0=0, f=live(s_back)), dict(t0=w(1) - .3, f=live(s_shield)), dict(t0=m1, f=live(s_summer)), dict(t0=w(2) - .3, f=live(s_fight)), dict(t0=w(3) - .25, f=live(s_andnow)), dict(t0=w(4) - .3, f=live(s_guard)), dict(t0=e(4) + .05, f=live(s_clang)),
            dict(t0=w(5) - .3, f=live(s_eyelid)), dict(t0=w(6) - .3, f=live(s_nolook)), dict(t0=w(7) - .3, f=live(s_you)), dict(t0=m7, f=live(s_pocket)), dict(t0=w(8) - .3, f=live(s_quiet)), dict(t0=w(9) - .3, f=live(s_frog)), dict(t0=m9, f=live(s_heart)),
            dict(t0=w(10) - .3, f=live(s_bury)), dict(t0=w(11) - .3, f=live(s_jump))]


def hall(k=.32, y=1.6, sleeper=True):
    """The museum hall at night: the round room of scene 5 with the lamps out; moonlight falls through the dome, two small floor lamps glow."""
    K.world((.030, .055, .045), .8)
    A.air("honey", .02)
    fl = mat("ha_f", (.10, .060, .028), .18, coat=.9, bump=.15, bscale=6, col2=(.17, .11, .055), cscale=1.4)
    K.prim("cylinder", "ha", fl, None, loc=(0, 1, -.05), radius=9, depth=.1, vertices=90)
    for r in (2.9, 5.5):
        K.prim("torus", "ha", Y.BRASS(), None, loc=(0, 1.6, .0), major_radius=r, minor_radius=.02, major_segments=120)
    wl = mat("ha_w", (.050, .115, .075), .7, bump=.2, bscale=14)
    for i in range(-11, 12):
        a = i * .20
        x, yy = 7.2 * math.sin(a), 1 + 6.2 * math.cos(a)
        K.prim("cube", "ha", wl, None, loc=(x, yy, 2.8), rot=(0, 0, -a), scale=(.78, .08, 2.9), size=2)
        if i % 2:
            K.prim("cylinder", "ha", mat("ha_c", (.42, .30, .14), .5, bump=.3, bscale=10), None, loc=(x * .96, 1 + 5.9 * math.cos(a), 2.3), radius=.17, depth=4.6, vertices=40)
            K.prim("cube", "ha", Y.BRASS(), None, loc=(x * .96, 1 + 5.9 * math.cos(a), 4.6), rot=(0, 0, -a), scale=(.26, .24, .10), size=2, bevel=.03)
        else:
            K.prim("cube", "ha", K.pbr("ha_n", (.10, .30, .24), .3, emit=(.10, .42, .30), es=.55), None, loc=(x * .985, 1 + 6.09 * math.cos(a), 3.1), rot=(0, 0, -a), scale=(.34, .02, 1.0), size=2, bevel=.02)
            for z in (2.5, 3.1, 3.7):
                K.prim("cube", "ha", Y.WALN(), None, loc=(x * .98, 1 + 6.05 * math.cos(a), z), rot=(0, 0, -a), scale=(.36, .03, .02), size=2)
            K.light("POINT", (x * .90, 1 + 5.5 * math.cos(a), .25), 16, (1, .60, .22), .12)
            K.prim("uv_sphere", "ha", K.pbr("ha_l", (1, .7, .3), .3, emit=(1, .54, .14), es=1.4), None, loc=(x * .93, 1 + 5.72 * math.cos(a), .16), radius=.07, segments=20, ring_count=12)
    K.prim("cylinder", "ha", Y.WALN(), None, loc=(0, y, .10), radius=2.55, depth=.2, vertices=100, bevel=.03)
    K.prim("torus", "ha", Y.BRASS(), None, loc=(0, y, .20), major_radius=2.55, minor_radius=.025, major_segments=120)
    s = K.light("SPOT", (2.4, 4.6, 7.5), 2600 * k, (.52, 1, .80), .35, (-.3, y, .3))
    s.data.spot_size, s.data.spot_blend = .75, .5
    s.visible_glossy = False
    s = K.light("SPOT", (-2.4, -1.6, 3.4), 520 * k, (1, .72, .38), .3, (-.6, y, .6))
    s.data.spot_size, s.data.spot_blend = 1., .8
    n = 260
    r_ = np.random.default_rng(8)
    W.Dots(n, (.70, .86, .60), .35, "hd").set(np.column_stack([r_.uniform(-3, 3, n), r_.uniform(-.6, 3.4, n), r_.uniform(.3, 3.6, n)]), .0022 + .003 * r_.random(n))
    if not sleeper:
        return None
    N = Y.Nodo((-.25, y, .20), -PI / 2, 1., kind="stone", front=True)
    N.set(0, lid=1.)
    return N


def s_back(S, T):
    """The eye closes behind them: a last gold light at the stone eyelid; with a pop the two land before the stage, a pan rolls off; behind them it breathes no word, still asleep."""
    hall()
    z, b = Y.ziad((0, 0, 0), 0), Y.burghi()
    L1 = K.light("POINT", (-2.35, .95, .85), 0, (1, .70, .24), .1)
    n = 340
    D_ = W.Dots(n, (1, .66, .20), 3., "gd")
    r_ = np.random.default_rng(3).random((n, 4))
    A.key(.75, (-.3, .2, 1.1))
    E = Vector((-2.38, 1.28, .82))

    def anim(t, lt, u):
        k = seg(lt, .0, .55)
        q = math.exp(-2.4 * max(0, lt - .15))
        L1.data.energy = 260 * q
        f = r_[:, 0]
        a = 6.28 * r_[:, 1] + 3 * lt
        P0 = np.column_stack([E.x + (1.6 * f + .02) * k * np.cos(a), E.y - .5 * f, E.z + (1.6 * f + .02) * k * np.sin(a)])
        D_.set(P0, .013 * q * (.4 + r_[:, 2]) + 1e-5)
        j = abs(math.sin(PI * seg(lt, .55, .8))) * .10
        zz, xx = lerp(1.2, 0, k ** 2) + j, lerp(-2.3, -.45, k)
        s = lerp(.15, 1, k)
        z.location, z.rotation_euler, z.scale = (xx, lerp(.9, .05, k), zz), (0, (1 - k) * 5, .35), (s,) * 3
        zi(T, t, z, (.42, -.20, 1.05, 0, .3), (-.42, -.20, 1.05, 0, .3), 1, yaw=lerp(0, .5, seg(u, .4, .6)), pitch=.05, brows=.9, blink=lt - 2.)
        bu(T, t, lt, b, lerp(-2.2, .55, k), lerp(.9, .10, k), lerp(5, -.35, k) + .5 * seg(u, .55, .7), z=zz * .9, look=(lerp(.2, .6, seg(u, .5, .65)), 0), wide=lerp(1, .5, u), brow=.8, tilt=.25 * math.exp(-3 * lt) * math.sin(lt * 12), arms=(lerp(2.3, 1.0, seg(lt, .7, 1.1)), lerp(2.3, 1.1, seg(lt, .7, 1.1))), blink=lt - 1.6)
        cam((lerp(.9, -.35, ease(u)), lerp(-3.4, -2.9, u), lerp(1.0, 1.35, u)), (lerp(-.2, -.15, u), .9, lerp(1.0, .98, u)), 22, roll=lerp(-.07, .04, u))
        return {}
    return anim


def s_shield(S, T):
    """Its name means shield of the north. Under the glass dome a green northern light waves over the sleeper and lays itself on the back plate by plate, like a shield; Ziad draws the shield in the air."""
    N = hall(.22)
    z = Y.ziad((0, 0, 0), 0)
    n, m = 160, 14
    am = K.pbr("au_m", (.02, .10, .05), .9, emit=(.10, 1, .42), es=.55, alpha=.34)
    AU = [K.mesh("au", np.zeros((n * m, 3)), [(j * n + i, j * n + i + 1, (j + 1) * n + i + 1, (j + 1) * n + i) for j in range(m - 1) for i in range(n - 1)], am, None) for _ in range(2)]
    a = np.linspace(-1, 1, 60)
    sh = K.pbr("sh_m", (.05, .3, .15), .3, emit=(.24, 1, .46), es=1.1)
    Q_ = [(-.30, .36), (-.10, .33), (0, .40), (.10, .33), (.30, .36), (.31, .05), (.22, -.20), (0, -.42), (-.22, -.20), (-.31, .05), (-.30, .36)]
    SH = K.tube("sh", [(x, 0, z_) for x, z_ in Q_], .010, sh)
    SH.location = (.62, .55, 1.32)
    LL = K.light("AREA", (-.4, 1.8, 3.6), 120, (.30, 1, .52), 2.5, (-.4, 1.6, .5))
    LL.visible_glossy = False
    A.key(.65, (.1, .2, 1.1))

    def anim(t, lt, u):
        X = np.linspace(-3.4, 3.2, n)
        for q, o in enumerate(AU):
            y0 = 2.2 + .9 * q + .55 * np.sin(1.3 * X + .9 * lt + q * 2) + .20 * np.sin(3.1 * X - 1.4 * lt)
            V_ = np.empty((m, n, 3))
            for j in range(m):
                f = j / (m - 1)
                V_[j] = np.column_stack([X, y0 + .3 * f, 2.05 + .35 * q + .22 * np.sin(2 * X + lt + q) + 1.5 * f * (.75 + .25 * np.sin(5 * X + 3 * lt))])
            o.data.vertices.foreach_set("co", V_.reshape(-1, 3).astype(np.float32).ravel())
            o.data.update()
        SH.data.bevel_factor_end = max(.001, ease(seg(u, .12, .62)))
        LL.data.energy = 120 * (1 + .25 * math.sin(lt * 2.3))
        i = seg(u, .12, .62) * (len(Q_) - 1)
        c = min(len(Q_) - 2, int(i))
        p = Vector(Q_[c]).lerp(Vector(Q_[c + 1]), i - c)
        g = math.sin(lt * 2)
        z.location, z.rotation_euler = (1.25, .30, 0), (0, 0, -.55)
        zi(T, t, z, (.26, -.24, 1.04 + .02 * g, .2, .3), (lerp(-.46, -.50, 0) + .5 * p.x * .5, -.36, 1.28 + p.y * .55, .0, .1), 1, yaw=-.35, pitch=-.06, brows=.6, blink=lt - 1.7)
        cam((lerp(-1.1, .5, ease(u)), lerp(-2.9, -2.6, u), lerp(.9, 1.3, u)), (lerp(.10, .28, u), 1.2, lerp(1.15, 1.22, u)), 21, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_summer(S, T):
    """And in its belly it is still summer. We go near to the stone flank: it turns to clear amber there, inside it a small round summer: ferns wave in green gold light, little seeds dance."""
    hall(.20)
    G_ = K.empty("gl", (-.35, 1.02, .86))
    sh = K.prim("uv_sphere", "gl", K.pbr("gl_m", (1, .74, .34), .03, coat=1., alpha=.13), G_, scale=(.56, .40, .46), segments=80, ring_count=50)
    K.prim("torus", "gl", mat("gl_r", (.20, .13, .07), .9, bump=1., bscale=14), G_, loc=(0, -.10, 0), rot=(PI / 2, 0, 0), scale=(1.18, .97, 1), major_radius=.475, minor_radius=.05, major_segments=90)
    K.prim("uv_sphere", "gl", K.pbr("gl_b", (.40, .24, .05), .9, emit=(1, .50, .08), es=.30), G_, loc=(0, .40, 0), scale=(.60, .08, .50), segments=50, ring_count=30)
    q = random.Random(3)
    F = Y.Ferns([(-.35 + x, 1.02 + y, .47 + .05 * abs(x), s, "f") for x, y, s in ((-.24, .0, .24), (.0, .08, .34), (.24, .02, .25), (-.12, -.10, .18), (.13, -.10, .20), (-.36, .1, .18), (.37, .08, .19))], 5)
    LS = K.light("POINT", (-.35, .98, 1.12), 11, (1, .84, .40), .06)
    n = 160
    D_ = W.Dots(n, (1, .84, .36), 2.4, "sd")
    r_ = np.random.default_rng(4).random((n, 4))
    A.key(.35, (-.4, .6, .9))

    def anim(t, lt, u):
        F.set(t, 1.5)
        a = 6.28 * r_[:, 0] + (.4 + .5 * r_[:, 1]) * lt
        rr = .42 * r_[:, 2] ** .5
        D_.set(np.column_stack([-.35 + 1.1 * rr * np.cos(a), .98 + .20 * (r_[:, 3] - .5), .86 + .85 * rr * np.sin(a)]), .0036 * (.4 + r_[:, 1]))
        LS.data.energy = 11 * (1 + .12 * math.sin(lt * 2.2))
        cam((lerp(.75, -.45, ease(u)), lerp(-1.55, -.55, ease(u)), lerp(1.25, .95, u)), (lerp(-.25, -.35, u), 1.02, lerp(.86, .84, u)), 26, roll=lerp(.08, -.03, u))
        return {}
    return anim


def s_fight(S, T):
    """I came to fight it... Burghi before the great head, spoon and lid in his claws; slowly he lowers the spoon and lays it on the edge of the stage like a flower."""
    hall()
    b = Y.burghi()
    LI, SP = Y.lid(), Y.spoon()
    A.key(.8, (-1.6, .3, 1.))

    def anim(t, lt, u):
        k = ease(seg(u, .35, .85))
        s = math.sin(lt * 2)
        bu(T, t, lt, b, -1.55, .10, .55, look=(.3, lerp(.1, -.35, k)), wide=.2, brow=1., tilt=.10 * k, nod=.10 * k, arms=(lerp(1.7, .8, k), lerp(2.2, .95, k) + .03 * s), blink=lt - 1.)
        Y.arm(b, LI, SP, yaw=.55, tip=lerp(0, 1.2, k))
        cam((lerp(-3.4, -2.6, ease(u)), lerp(-1.5, -1.9, u), lerp(1.2, 1.05, u)), (lerp(-1.75, -1.6, u), .7, lerp(.98, .92, u)), 24, roll=lerp(.05, -.04, u))
        return {}
    return anim


def s_andnow(S, T):
    """And what will you do now? Ziad leans his chin on his fist on the edge of the stage beside the stone nose and lifts one eyebrow; the moon shines on both noses."""
    hall()
    z = Y.ziad((0, 0, 0), 0)
    A.key(.8, (-2.6, .3, 1.))

    def anim(t, lt, u):
        g = math.sin(lt * 1.8)
        z.location, z.rotation_euler = (-2.95, .55, -.03 + .01 * g), (.10, .0, .40)
        zi(T, t, z, (.30, -.19, .98, 1.05, .35), (-.06, -.24, 1.30 + .01 * g, .0, .9), 1, yaw=lerp(.25, -.10, seg(u, .3, .5)), pitch=.03, tilt=.08, brows=.9, blink=lt - .9)
        cam((lerp(-2.1, -2.75, ease(u)), lerp(-1.35, -1.1, u), lerp(1.25, 1.4, u)), (lerp(-2.6, -2.75, u), .8, lerp(1.22, 1.28, u)), 26, roll=lerp(-.05, .05, u))
        return {}
    return anim


def _guard(T, t, lt, b, SP, LI, x, y, rz, **k):
    bu(T, t, lt, b, x, y, rz, **k)
    bpy.context.view_layer.update()
    h = bpy.data.objects["b_hand.-1"].matrix_world.translation
    SP.location, SP.rotation_euler = h + Vector((0, -.04, .0)), (0, 0, rz)
    h = bpy.data.objects["b_hand.1"].matrix_world.translation
    LI.location, LI.rotation_euler = h + Vector((.02, -.09, 0)), (0, 0, rz + .15)


def s_guard(S, T):
    """I am its guard now! I want no noise! Burghi marches like a palace guard along the stage, spoon like a halberd, turns on one wheel and strikes up; with every order he gets louder, his own pans rattle."""
    hall(.38)
    b = Y.burghi()
    LI, SP = Y.lid(), Y.spoon()
    A.key(.9, (0, .0, 1.1))

    def anim(t, lt, u):
        k = seg(u, 0, .42)
        tn = ease(seg(u, .42, .56))
        r = .02 * abs(math.sin(lt * 13)) * (u > .5)
        x = lerp(-1.3, .05, k)
        _guard(T, t, lt, b, SP, LI, x, -.25, lerp(1.1, 2 * PI, tn), z=.02 * abs(math.sin(lt * 9)) * (k < 1) + r, look=(.0, .05), wide=.5 + .4 * (u > .5), brow=-.9, tilt=.03 * math.sin(lt * 9), nod=-.06, arms=(1.55, 1.2), shake=.5 * (u > .5), blink=lt - 1.3)
        cam((lerp(-1.5, .55, ease(u)), lerp(-2.7, -2.1, u), lerp(.6, 1.1, u)), (lerp(-1.0, .02, ease(u)), .4, lerp(1.0, 1.10, u)), 22, roll=lerp(.06, -.05, u))
        return {}
    return anim


def s_clang(S, T):
    """The last pan falls: it slips off his head, hits the floor, turns on its edge in a circle, lower and faster, and lies; the camera sits right on the floor beside it; behind it the two have frozen, one on tiptoe with a finger at the lips."""
    hall(.36)
    b = Y.burghi(False)
    z = Y.ziad((0, 0, 0), 0)
    PN = K.empty("pn", (0, 0, 0))
    V.lathe("pn", [(0, 0), (.24, 0), (.27, .02), (.285, .13), (.272, .13), (.26, .03), (.22, .012), (0, .012)], Y.COPPER(), PN, n=90)
    K.tube("pn", [(-.27, 0, .10), (-.45, 0, .13), (-.62, 0, .13)], .018, Y.BRASS(), PN)
    A.key(.9, (0, .1, 1.0))

    def anim(t, lt, u):
        f = seg(lt, 0, .28)
        p = max(0, lt - .28)
        q = max(0., 1 - p / 1.35)
        al = .95 * q ** .5
        ph = 9 * p + 22 * p * p if q > 0 else 9 * 1.35 + 22 * 1.35 ** 2
        c = Vector((lerp(.38, .12, f), lerp(-.10, -.85, f), lerp(1.6, .0, f * f)))
        PN.location = c + Vector((0, 0, .27 * math.sin(al)))
        PN.rotation_euler = (Matrix.Rotation(ph, 3, "Z") @ Matrix.Rotation(al, 3, "X") @ Matrix.Rotation(-ph * .8, 3, "Z")).to_euler()
        fr = seg(lt, .22, .32)
        bu(T, t, lt * (1 - fr), b, .50, .10, -.15, look=(-.25, lerp(.1, -.5, fr)), wide=1, brow=1, tilt=.10 * fr, arms=(lerp(1.2, 2.2, fr), lerp(1.2, 1.9, fr)), blink=9)
        z.location, z.rotation_euler = (-.55, .25, .0), (0, .10, .2)
        zi(T, t, z, (.50, -.10, 1.22, 0, .4), (-.03, -.21, 1.36, 0, .8), 1, yaw=.15, pitch=.18, brows=1., blink=9)
        s = .012 * math.exp(-6 * p) * (p > 0)
        cam((lerp(-.75, .35, ease(u)), lerp(-2.45, -2.25, u), lerp(.22, .40, u) + s * math.sin(lt * 60)), (lerp(.05, .0, u), -.2, lerp(.55, .72, u)), 20, roll=lerp(-.08, .06, u))
        return {}
    return anim


def s_eyelid(S, T):
    """Burghi... did you see its eyelid move? The stone eye fills the picture; in its shine a tiny Ziad; and really: a hair-fine crack of gold opens under the lid for a blink; a grain of dust trickles."""
    N = hall(.30)
    z = Y.ziad((0, 0, 0), 0)
    L1 = K.light("POINT", (-2.32, 1.10, .86), 0, (1, .66, .20), .02)
    n = 70
    D_ = W.Dots(n, (.62, .46, .26), .3, "du")
    r_ = np.random.default_rng(3).random((n, 3))
    A.key(.8, (-2.4, .7, 1.))

    def anim(t, lt, u):
        k = seg(u, .56, .62) * (1 - seg(u, .72, .78))
        N.set(t, lid=1 - .16 * k, breathe=.0)
        L1.data.energy = 3.0 * k
        f = np.clip((lt - .55 * T_len(T)) * 1.2 - .5 * r_[:, 0], 0, 1)
        D_.set(np.column_stack([-2.36 + .06 * r_[:, 1], 1.22 + .03 * r_[:, 2], .84 - .5 * f * f]), .0032 * (f > 0) * (f < 1) + 1e-5)
        g = math.sin(lt * 1.6)
        z.location, z.rotation_euler = (-2.95, .72, -.36), (.14, 0, 1.15)
        zi(T, t, z, (.30, -.19, .98, 1.05, .35), (-.20, -.30, 1.06 + .01 * g, .0, .4), 1, yaw=lerp(.15, -.25, seg(u, .0, .2)) if u < .5 else lerp(-.25, .15, seg(u, .5, .56)), pitch=.16, brows=1., blink=9)
        cam((lerp(-1.9, -2.15, ease(u)), lerp(-.65, -.35, u), lerp(1.15, 1.02, u)), (lerp(-2.45, -2.50, u), 1.0, lerp(1.08, 1.02, u)), 24, roll=lerp(.05, -.04, u))
        return {}
    return anim


def T_len(T):
    return T.we(5) + .6 - T.w(5)


def s_nolook(S, T):
    """No. And I will not look. Burghi holds the soup lid before his eyes with both claws; under it his mouth; for a second one eye slides out at the side and back at once."""
    hall(.36)
    b = Y.burghi()
    LI = Y.lid()
    LI.scale = (1.05,) * 3
    A.key(1., (-1., .1, 1.1))

    def anim(t, lt, u):
        p = seg(u, .58, .66) * (1 - seg(u, .76, .82))
        s = math.sin(lt * 9)
        bu(T, t, lt, b, -1.1, .0, .1, look=(lerp(0, .9, p), 0), wide=1, brow=1., tilt=.02 * s, arms=(2.15, 2.15), shake=.5, blink=9)
        bpy.context.view_layer.update()
        H = bpy.data.objects["b_head"].matrix_world
        LI.location = H @ Vector((lerp(0, -.20, p), -.42, .06 + .004 * s))
        LI.rotation_euler = (0, .1 * s * .2, .1)
        cam((lerp(-.3, -1.35, ease(u)), lerp(-2.1, -1.8, u), lerp(1.15, 1.3, u)), (lerp(-1.05, -1.1, u), .2, lerp(1.13, 1.15, u)), 25, roll=lerp(-.06, .06, u))
        return {}
    return anim


def s_you(S, T):
    """And you, if you slept all this time? Ziad turns from the sleeper to us, comes near on tiptoe and points straight into the lens."""
    hall(.34)
    z = Y.ziad((0, 0, 0), 0)
    A.key(.9, (0, -.3, 1.2))

    def anim(t, lt, u):
        k = ease(seg(u, .0, .55))
        g = math.sin(lt * 5)
        q = ease(seg(u, .10, .35))
        z.location, z.rotation_euler = (lerp(-.7, -.05, k), lerp(.2, -.75, k), .012 * abs(g) * (k < 1)), (0, 0, lerp(-.9, .02, seg(u, 0, .3)))
        zi(T, t, z, (.30, -.19, .98, 1.05, .35), (lerp(-.26, -.12, q), lerp(-.26, -.60, q), lerp(1.05, 1.24 + .01 * g, q), .0, .1), 1, yaw=lerp(-.4, 0, seg(u, 0, .3)), pitch=.0, brows=.7, blink=lt - 1.9)
        cam((lerp(.8, .02, ease(u)), lerp(-3.2, -2.5, u), lerp(1.2, 1.38, u)), (lerp(-.2, .0, u), 0, lerp(1.20, 1.27, u)), 25, roll=lerp(.05, -.04, u))
        return {}
    return anim


def s_pocket(S, T):
    """What would they find in your pocket? A glass case of the far future: on a cushion a piece of rock with a petrified trouser pocket; out of it stick a stone telephone, a stone key ring, a stone biscuit with a bite, a bus ticket; a snail looks in."""
    hall(.26, sleeper=False)
    rk = mat("pk_r", (.24, .165, .090), .9, bump=1., bscale=11, col2=(.14, .095, .055), cscale=3)
    r2 = mat("pk_s", (.36, .26, .15), .85, bump=.7, bscale=22, col2=(.25, .175, .10), cscale=6)
    E = K.empty("pk", (0, -.2, 1.02))
    K.prim("cylinder", "pk", Y.WALN(), None, loc=(0, -.2, .48), radius=.44, depth=.96, vertices=80, bevel=.02)
    K.prim("torus", "pk", Y.BRASS(), None, loc=(0, -.2, .965), major_radius=.44, minor_radius=.018, major_segments=100)
    o = K.prim("uv_sphere", "pk", rk, E, loc=(0, .06, .16), scale=(.36, .14, .30), segments=90, ring_count=60)
    for v in o.data.vertices:
        d = v.co.normalized()
        v.co = v.co * (1 + .16 * K.fbm(d.x * 2, d.y * 2, d.z * 2, 5))
    P_ = [(-.17, .27), (.17, .27), (.175, .08), (.0, -.03), (-.175, .08)]
    n = 24
    v = []
    for i in range(n):
        for j in range(n):
            x, z_ = -1 + 2 * i / (n - 1), j / (n - 1)
            w_ = .175
            zb = lerp(-.02, .08, abs(x))
            v.append((x * w_, -.10 - .055 * (1 - x * x) * (.4 + .6 * z_), lerp(zb, .27, z_)))
    K.mesh("pk", v, [(i * n + j, (i + 1) * n + j, (i + 1) * n + j + 1, i * n + j + 1) for i in range(n - 1) for j in range(n - 1)], r2, E).modifiers.new("s", "SOLIDIFY").thickness = .014
    for k_ in (.012, .022):
        K.tube("pk", [(x * .175 * (1 - k_ * 4), -.108 - .055 * (1 - x * x) * .5, lerp(-.02, .08, abs(x)) + k_ + .01) for x in np.linspace(-1, 1, 24)], .0028, Y.BONE() if hasattr(Y, "BONE") else Y.CREAM(), E)
    K.prim("cube", "pk", r2, E, loc=(-.075, -.115, .32), rot=(-.08, -.16, 0), scale=(.050, .008, .10), size=2, bevel=.012)
    K.prim("cube", "pk", mat("pk_d", (.10, .075, .05), .5, coat=.3), E, loc=(-.076, -.1245, .325), rot=(-.08, -.16, 0), scale=(.042, .002, .085), size=2, bevel=.004)
    K.prim("torus", "pk", r2, E, loc=(.03, -.125, .30), rot=(PI / 2, 0, 0), major_radius=.034, minor_radius=.005, major_segments=40)
    for a in (-.5, .35):
        e = K.empty("ky", (.03 + .03 * math.sin(a), -.135, .272), E)
        e.rotation_euler.y = a
        K.prim("cylinder", "pk", r2, e, rot=(PI / 2, 0, 0), radius=.018, depth=.008, vertices=24)
        K.prim("cube", "pk", r2, e, loc=(0, 0, -.045), scale=(.005, .004, .034), size=2)
        for q in (0, 1):
            K.prim("cube", "pk", r2, e, loc=(.009, 0, -.055 - .016 * q), scale=(.006, .004, .004), size=2)
    BI = K.prim("cylinder", "pk", mat("pk_b", (.44, .27, .10), .9, bump=.6, bscale=40), E, loc=(.115, -.115, .315), rot=(PI / 2 - .1, 0, 0), radius=.055, depth=.016, vertices=50, bevel=.005)
    for v_ in BI.data.vertices:
        if (v_.co.x - .045) ** 2 + (v_.co.y - .040) ** 2 < .028 ** 2:
            v_.co.x -= .024
            v_.co.y -= .020
    SN = K.empty("sn", (.30, -.36, 1.0))
    K.tube("sn", [(-.05, 0, .012), (0, 0, .014), (.05, 0, .012), (.075, 0, .035), (.085, 0, .05)], .014, mat("sn_b", (.42, .34, .16), .4, coat=.6), SN, [.3, 1, 1, .9, .7])
    for i in range(3):
        K.prim("torus", "sn", mat("sn_s", (.36, .15, .035), .35, coat=.7), SN, loc=(-.005, 0, .048), rot=(PI / 2, 0, 0), major_radius=.026 - .009 * i, minor_radius=.013 - .003 * i, major_segments=40)
    for q in (-1, 1):
        K.tube("sn", [(.082, 0, .05), (.095, q * .010, .075)], .0025, mat("sn_b", (.42, .34, .16), .4), SN)
        K.prim("uv_sphere", "sn", Y.INK(), SN, loc=(.095, q * .010, .077), radius=.005, segments=12, ring_count=8)
    K.prim("cylinder", "gs", K.pbr("gs_m", (.80, .95, .86), .02, coat=1., alpha=.07), None, loc=(0, -.2, 1.33), radius=.42, depth=.72, vertices=90)
    K.prim("torus", "gs", Y.BRASS(), None, loc=(0, -.2, 1.69), major_radius=.42, minor_radius=.012, major_segments=100)
    s = K.light("SPOT", (-.7, -1.6, 2.6), 120, (1, .78, .46), .08, (0, -.2, 1.25))
    s.data.spot_size = .5
    A.key(.35, (0, -.3, 1.2))

    def anim(t, lt, u):
        E.rotation_euler.z = lerp(-.35, .30, ease(u))
        SN.location = (lerp(.33, .24, u), -.37, .985)
        SN.rotation_euler.z = PI + .3
        cam((lerp(.55, -.35, ease(u)), lerp(-1.65, -1.22, u), lerp(1.55, 1.32, u)), (.0, -.2, lerp(1.25, 1.26, u)), 27, roll=lerp(.06, -.05, u))
        return {}
    return anim


def s_quiet(S, T):
    """Write to us! And follow us... quietly! Burghi, still guard, comes to the lens; first loud with both arms up, then he claps his own claw over the mouth and whispers, eyes to the side; the sleeper behind him snores: a small cloud of dust from the stone nose."""
    hall(.36)
    b = Y.burghi()
    n = 90
    D_ = W.Dots(n, (.66, .52, .32), .3, "du")
    r_ = np.random.default_rng(3).random((n, 4))
    A.key(1., (0, -.3, 1.1))

    def anim(t, lt, u):
        k = ease(seg(u, .46, .56))
        s = math.sin(lt * 8) * (1 - k)
        bu(T, t, lt, b, lerp(.35, .15, u), lerp(-.4, -.75, u), -.10, look=(lerp(0, -.7, seg(u, .62, .70)) * (1 - seg(u, .84, .9)), lerp(.1, .0, k)), wide=lerp(.8, .3, k), brow=lerp(.8, -.3, k), tilt=lerp(.05 * s, .10, k), nod=.05 * k, arms=(lerp(2.5 + .12 * s, .9, k), lerp(2.5 - .12 * s, 2.30, k)), blink=lt - .8)
        f = (lt * .5 + .25 * r_[:, 0]) % 1.
        D_.set(np.column_stack([-2.72 - .45 * f * (.5 + r_[:, 1]), 1.55 + .22 * (r_[:, 2] - .5) * (.4 + f), .62 + .14 * (r_[:, 3] - .5) * (.4 + f) + .12 * f]), .010 * math.sin(PI * .5) * (1 - f) * (f > .02) + 1e-5)
        cam((lerp(-.9, .25, ease(u)), lerp(-3.1, -2.65, u), lerp(1.0, 1.22, u)), (lerp(.0, .05, u), 0, lerp(1.06, 1.10, u)), 24, roll=lerp(.06, -.04, u))
        return {}
    return anim


# ---------------------------------------------------------------- the frog of the next film
class Frog:
    """The wood frog, 1 unit long = .5 m here (big, for the eye). Faces +x. set(ice, leap=0): crouched; leap 0..1 stretches the legs."""

    def __init__(self, loc, s=1.):
        E = self.E = K.empty("fr", loc)
        E.scale = (s,) * 3
        sk = self.sk = K.pbr("fr_s", (.34, .19, .065), .38, coat=.7, bump=.45, bscale=26, col2=(.22, .115, .038), cscale=5, sss=.10)
        be = K.pbr("fr_b", (.62, .54, .32), .45, coat=.5, sss=.15)
        dk = mat("fr_d", (.030, .018, .010), .4, coat=.6)
        K.prim("uv_sphere", "fr", sk, E, loc=(-.02, 0, .135), rot=(0, -.38, 0), scale=(.235, .135, .105), segments=70, ring_count=44)
        K.prim("uv_sphere", "fr", be, E, loc=(.02, 0, .105), rot=(0, -.30, 0), scale=(.205, .118, .080), segments=60, ring_count=34)
        self.H = H = K.empty("fh", (.15, 0, .195), E)
        K.prim("uv_sphere", "fr", sk, H, loc=(.045, 0, .0), rot=(0, .10, 0), scale=(.130, .110, .066), segments=60, ring_count=36)
        K.prim("uv_sphere", "fr", be, H, loc=(.045, 0, -.020), scale=(.120, .100, .052), segments=50, ring_count=30)
        self.L = []
        for q in (-1, 1):
            K.prim("uv_sphere", "fr", dk, H, loc=(.030, q * .088, .004), rot=(0, 0, q * .1), scale=(.062, .022, .024), segments=30, ring_count=18)
            K.prim("uv_sphere", "fr", sk, H, loc=(.060, q * .070, .052), radius=.036, segments=36, ring_count=24)
            K.prim("uv_sphere", "fr", K.pbr("fr_e", (.80, .46, .06), .15, coat=1.), H, loc=(.066, q * .078, .055), radius=.033, segments=36, ring_count=24)
            K.prim("uv_sphere", "fr", Y.INK(), H, loc=(.078, q * .100, .057), scale=(.018, .010, .012), segments=24, ring_count=14)
            l = K.prim("uv_sphere", "fr", sk, H, loc=(.066, q * .078, .055), radius=.0365, segments=36, ring_count=24)
            self.L.append(l)
            K.tube("fr", [(-.15, q * .075, .02), (-.05, q * .100, .030), (.03, q * .088, .032)], .007, mat("fr_g", (.62, .44, .16), .5, coat=.5), E, [.6, 1, .6]).location = (.0, 0, .17)
            K.tube("fr", [(.110, q * .078, .10), (.125, q * .135, .06), (.150, q * .130, .012), (.20, q * .150, .006)], .022, sk, E, [1.2, 1, .8, .5])
            for a in (-.5, 0, .5):
                K.tube("fr", [(.165, q * .135, .008), (.165 + .062 * math.cos(a), q * .135 + .062 * math.sin(a), .006)], .008, sk, E, [1, .8])
        self.K = [(q, K.tube("fr", [(0, 0, 0)] * 5, .034, sk, E, [1.5, 1.35, .95, .8, .4])) for q in (-1, 1)]
        self.set()

    def set(self, lid=1., leap=0.):
        for l in self.L:
            l.rotation_euler.y = 0
            l.scale = (1.02, 1.02, 1.04) if lid > .5 else (.80, .80, .6)
        for q, o in self.K:
            a = [(-.17, q * .07, .11), (.0, q * .175, .13), (-.20, q * .150, .035), (-.06, q * .165, .014), (.03, q * .200, .008)]
            b_ = [(-.17, q * .07, .11), (-.32, q * .110, .03), (-.50, q * .085, -.06), (-.62, q * .080, -.12), (-.72, q * .085, -.17)]
            A.pts(o, [tuple(lerp(m, n, leap) for m, n in zip(c, d)) for c, d in zip(a, b_)])


def wood(spring=False):
    """The floor of a northern wood: brown leaves, snow and ice needles or, in spring, moss and small green shoots."""
    A.air("open" if spring else "dusk", 1.0 if spring else .55)
    g = mat("wd_g", (.10, .062, .030), .95, bump=1., bscale=8, col2=(.055, .036, .020), cscale=2) if not spring else mat("wd_h", (.075, .13, .025), .95, bump=1.4, bscale=20, col2=(.13, .17, .035), cscale=3)
    A.ground((30, 24), 8, .08, 5, g, 120)
    q = random.Random(7)
    lf = [mat("lf%d" % i, c, .7, coat=.2, bump=.3, bscale=20) for i, c in enumerate(((.30, .13, .030), (.38, .21, .050), (.20, .085, .025), (.28, .19, .07)))]
    for i in range(150):
        x, y = q.uniform(-2.6, 2.6), q.uniform(-1.0, 4.5)
        l = q.uniform(.07, .15)
        n = 9
        v = []
        for j in range(n):
            f = j / (n - 1)
            w_ = l * .42 * math.sin(PI * min(1, f * 1.02)) ** .8 * (1 + .22 * math.sin(f * 19))
            c = .25 * l * math.sin(f * 3)
            v += [((f - .5) * 2 * l, -w_, c + .3 * w_), ((f - .5) * 2 * l, 0, c), ((f - .5) * 2 * l, w_, c + .3 * w_)]
        o = K.mesh("lf", v, [(3 * j + k_, 3 * j + 3 + k_, 3 * j + 4 + k_, 3 * j + 1 + k_) for j in range(n - 1) for k_ in (0, 1)], lf[i % 4], None)
        o.location, o.rotation_euler = (x, y, .05 + .03 * q.random()), (q.uniform(-.4, .4), q.uniform(-.4, .4), q.uniform(0, 6.3))
    bk = mat("wd_t", (.12, .080, .045), .9, bump=2., bscale=9, col2=(.055, .038, .022), cscale=4)
    for i in range(16):
        x, y = q.uniform(-6, 6), q.uniform(2.6, 10)
        K.tube("wd", [(x, y, -.2), (x + .05, y, 2.5), (x + q.uniform(-.2, .2), y, 6.5)], q.uniform(.14, .30), bk, None, [1.5, 1, .9])


def s_frog(S, T):
    """And in the next film... a frog. A winter wood at blue-green dusk, at the floor between the leaves; snow falls; Ziad's hand lifts a leaf: under it sits a frog, hard as a stone, frost on its back."""
    wood()
    F = Frog((.0, .35, .05), 1.7)
    q = np.random.default_rng(4)
    n = 420
    a, th = q.uniform(0, 6.28, n), q.uniform(.1, 1.45, n)
    P = np.column_stack([-.03 + .40 * np.cos(a) * np.cos(th), .35 + .235 * np.sin(a) * np.cos(th), .27 + .20 * np.sin(th) + .20 * np.cos(a) * np.cos(th)])
    W.Dots(n, (.84, .92, .74), .25, "fz").set(P, .003 + .005 * q.random(n))
    m = 420
    D_ = W.Dots(m, (.86, .90, .74), .25, "sn")
    r_ = q.random((m, 4))
    LFM = mat("lf0", (.30, .13, .030), .7)
    v = []
    for j in range(24):
        f = j / 23
        w_ = .27 * math.sin(PI * f) ** .8 * (1 + .16 * math.sin(f * 40))
        c = .10 * math.sin(f * 3)
        v += [((f - .5) * 1.0, -w_, c + .25 * w_), ((f - .5) * 1.0, 0, c), ((f - .5) * 1.0, w_, c + .25 * w_)]
    BL = K.mesh("bl", v, [(3 * j + k_, 3 * j + 3 + k_, 3 * j + 4 + k_, 3 * j + 1 + k_) for j in range(23) for k_ in (0, 1)], LFM, None)
    A.key(.75, (0, .2, .6))

    def anim(t, lt, u):
        k = ease(seg(u, .18, .62))
        BL.location, BL.rotation_euler = (lerp(.0, -.9, k), lerp(.35, .1, k), lerp(.60, 1.3, k)), (.2 * k, -1.3 * k, .3 + 1.4 * k)
        f = (r_[:, 2] + lt * (.09 + .05 * r_[:, 3])) % 1
        D_.set(np.column_stack([-2.4 + 4.8 * r_[:, 0] + .10 * np.sin(5 * f + 9 * r_[:, 3]), -.6 + 4 * r_[:, 1], 2.4 * (1 - f)]), .004 + .007 * r_[:, 3])
        cam((lerp(1.1, .5, ease(u)), lerp(-1.75, -1.25, u), lerp(.70, .62, u)), (.0, .3, lerp(.36, .30, u)), 26, roll=lerp(-.07, .04, u))
        return {}
    return anim


def s_heart(S, T):
    """Its heart stops in winter! Very near: through the glassy flank a little red heart glows: boom... boom... slower... it stands still; ice flowers grow round it over the skin."""
    wood()
    F = Frog((.0, .35, .05), 1.7)
    HR = K.empty("hr", (.09, .02, .30))
    hm = K.pbr("hr_m", (.40, .03, .01), .3, coat=.6, emit=(1, .10, .012), es=1.)
    for q in (-1, 1):
        K.prim("uv_sphere", "hr", hm, HR, loc=(q * .020, 0, .010), rot=(0, q * .5, 0), scale=(.030, .024, .038), segments=36, ring_count=24)
    K.prim("cone", "hr", hm, HR, loc=(0, 0, -.028), rot=(PI, 0, 0), radius1=.043, radius2=.002, depth=.055, vertices=40)
    GL = K.prim("uv_sphere", "hr", K.pbr("hr_g", (1, .5, .2), .02, coat=1., alpha=.10), None, loc=(.09, .06, .30), scale=(.13, .09, .11), segments=50, ring_count=30)
    L1 = K.light("POINT", (.09, -.05, .30), 0, (1, .22, .05), .03)
    q = random.Random(3)
    ic = K.pbr("if_m", (.62, .84, .70), .12, coat=1., emit=(.4, .8, .6), es=.12)
    IF = []
    for i in range(16):
        a = 6.28 * i / 16
        p0 = Vector((.09 + .13 * math.cos(a), -.015, .30 + .11 * math.sin(a)))
        d = Vector((math.cos(a), -.05, math.sin(a)))
        l = q.uniform(.10, .22)
        n_ = Vector((-d.z, 0, d.x))
        IF.append((K.tube("if", [p0, p0 + d * l * .5, p0 + d * l], .0035, ic, None, [1, .8, .3]), .0))
        for j in range(4):
            c = p0 + d * l * (.3 + .17 * j)
            for s_ in (-1, 1):
                IF.append((K.tube("if", [c, c + (d * .6 + n_ * s_) * l * (.22 - .035 * j)], .0024, ic, None, [1, .3]), .25 + .15 * j))
    A.key(.45, (0, .2, .5))
    B_ = (.05, .22, .43, .72)

    def anim(t, lt, u):
        b_ = sum(math.exp(-((u - c) / .028) ** 2) + .6 * math.exp(-((u - c - .055) / .028) ** 2) for c in B_)
        HR.scale = (1.15 + .28 * b_,) * 3
        L1.data.energy = .5 + 7 * b_ if u < .85 else .5 * (1 - seg(u, .85, .95)) + 7 * b_
        for o, d in IF:
            o.data.bevel_factor_end = max(.001, ease(seg(u, .25 + .45 * d, .60 + .45 * d)))
        cam((lerp(.45, .12, ease(u)), lerp(-.85, -.62, u), lerp(.48, .36, u)), (.08, .1, lerp(.31, .30, u)), 32, roll=lerp(.08, -.04, u))
        return {}
    return anim


def s_bury(S, T):
    """Poor thing. And when do we bury it? Burghi in the snow, a black bow on his chest, a small shovel in one claw, a flower in the other; beside him a tiny hole already dug."""
    wood()
    F = Frog((-.42, -.05, .05), 1.15)
    b = Y.burghi(False, False)
    ea = mat("ea", (.07, .044, .022), 1., bump=1.4, bscale=20)
    K.prim("uv_sphere", "ho", ea, None, loc=(.95, -.05, .06), scale=(.20, .15, .10), segments=40, ring_count=24)
    K.prim("cylinder", "ho", mat("ho_b", (.006, .004, .003), 1.), None, loc=(.72, -.25, .075), radius=.13, depth=.01, vertices=40)
    K.prim("torus", "ho", ea, None, loc=(.72, -.25, .07), major_radius=.14, minor_radius=.03, major_segments=40)
    SV = K.empty("sv", (0, 0, 0))
    K.tube("sv", [(0, 0, .45), (0, 0, -.18)], .013, Y.WALN(), SV)
    K.prim("cube", "sv", Y.STEEL(), SV, loc=(0, 0, -.26), scale=(.055, .008, .085), size=2, bevel=.01)
    FL = K.empty("fl", (0, 0, 0))
    K.tube("fl", [(0, 0, -.10), (.01, 0, .05), (.0, -.01, .19)], .007, mat("fl_g", (.06, .22, .03), .6), FL)
    for i in range(8):
        a = 6.28 * i / 8
        K.prim("uv_sphere", "fl", mat("fl_p", (.66, .33, .02), .6, coat=.2), FL, loc=(.043 * math.cos(a), -.025, .20 + .043 * math.sin(a)), rot=(0, -a, 0), scale=(.032, .008, .016), segments=20, ring_count=12)
    K.prim("uv_sphere", "fl", mat("fl_c", (.16, .07, .015), .9), FL, loc=(0, -.03, .20), radius=.022, segments=20, ring_count=12)
    m = 380
    D_ = W.Dots(m, (.86, .90, .74), .25, "sn")
    r_ = np.random.default_rng(4).random((m, 4))
    A.key(.95, (.1, .1, .9))

    def anim(t, lt, u):
        f = (r_[:, 2] + lt * (.09 + .05 * r_[:, 3])) % 1
        D_.set(np.column_stack([-2.6 + 5.2 * r_[:, 0] + .10 * np.sin(5 * f + 9 * r_[:, 3]), -.4 + 4 * r_[:, 1], 2.8 * (1 - f)]), .004 + .008 * r_[:, 3])
        s = math.sin(lt * 1.8)
        k = seg(u, .45, .60)
        bu(T, t, lt, b, .22, .35, lerp(-.35, .05, k), look=(lerp(-.6, .0, k), lerp(-.55, .15, k)), wide=.2, brow=1., tilt=.10 + .03 * s, nod=.12 * (1 - k), arms=(1.5, 1.15), blink=lt - 1.1)
        bpy.context.view_layer.update()
        SV.location, SV.rotation_euler = bpy.data.objects["b_hand.1"].matrix_world.translation + Vector((.0, -.03, 0)), (0, -.12, 0)
        FL.location, FL.rotation_euler = bpy.data.objects["b_hand.-1"].matrix_world.translation + Vector((0, -.03, .04)), (0, -.25 + .05 * s, 0)
        cam((lerp(-1.0, .55, ease(u)), lerp(-2.25, -2.05, u), lerp(.65, .95, u)), (lerp(-.05, .12, u), .2, lerp(.62, .78, u)), 24, roll=lerp(.06, -.05, u))
        return {}
    return anim


def s_jump(S, T):
    """Do not bury it. In spring... it will jump! Sun, moss, shoots; drops roll from its back, the eye opens gold; it looks at us, crouches, and springs, over the leaves, right at the lens, until its belly fills the picture and all is dark."""
    wood(True)
    F = Frog((.0, .55, .06), 1.6)
    q = random.Random(9)
    F2 = Y.Ferns([(q.uniform(-2.4, 2.4), q.uniform(1.2, 4), .02, q.uniform(.25, .5), "f") for _ in range(26)], 4)
    gm = [mat("sh%d" % i, c, .5, coat=.3) for i, c in enumerate(((.14, .40, .04), (.26, .48, .05)))]
    pt = mat("sh_p", (.76, .42, .03), .6)
    for i in range(34):
        x, y = q.uniform(-1.7, 1.7), q.uniform(-.25, 2.8)
        if abs(x) < .45 and y < .9:
            continue
        h = q.uniform(.10, .26)
        K.tube("sh", [(x, y, 0), (x + .02, y, h * .6), (x + .05, y - .02, h)], .008, gm[i % 2], None, [1, .8, .5])
        if i % 2:
            for a in range(6):
                K.prim("uv_sphere", "sh", pt, None, loc=(x + .05 + .030 * math.cos(a * 1.047), y - .03, h + .030 * math.sin(a * 1.047)), rot=(0, -a * 1.047, 0), scale=(.024, .007, .012), segments=14, ring_count=8)
            K.prim("uv_sphere", "sh", mat("sh_c", (.44, .16, .015), .8), None, loc=(x + .05, y - .036, h), radius=.013, segments=14, ring_count=8)
    n = 90
    D_ = W.Dots(n, (.80, .95, .80), .5, "wd")
    r_ = np.random.default_rng(4).random((n, 4))
    A.key(1., (0, .3, .6))
    F.E.rotation_mode = "XYZ"

    def anim(t, lt, u):
        F2.set(t)
        op = seg(u, .22, .30)
        cr = ease(seg(u, .44, .58))
        j = seg(u, .60, .96)
        F.set(lid=1 - op, leap=ease(seg(j, 0, .25)))
        c0 = Vector((.10, -1.75, .52))
        p = Vector((.0, .55, .06 - .03 * cr * (j == 0))).lerp(c0 + Vector((0, .16, -.02)), j)
        p.z += .95 * 4 * j * (1 - j) * .35
        F.E.location = p
        F.E.rotation_euler = (0, lerp(0, -.75, ease(seg(j, 0, .3))) + 1.1 * ease(seg(j, .35, 1)), lerp(-.75, -PI / 2, seg(u, .30, .42)))
        F.E.scale = (1.6, 1.6, 1.6 * (1 - .16 * cr * (j == 0)))
        a = 6.28 * r_[:, 0]
        w_ = seg(j, .0, .5)
        D_.set(np.column_stack([.25 * np.cos(a) * (1 + 5 * w_), .55 + .2 * np.sin(a) * (1 + 3 * w_) - .4 * w_, .10 + .35 * r_[:, 1] * (1 + 2 * w_) - 1.1 * w_ * w_]), .008 * (w_ > 0) * (1 - w_) * (.4 + r_[:, 2]) + 1e-5)
        cam((lerp(.75, c0.x, ease(seg(u, 0, .5))), c0.y + .12 * (1 - u), c0.z), (lerp(.0, .02, u), .4, lerp(.34, .42, u)), 26, roll=lerp(-.06, .03, u))
        return {}
    return anim
