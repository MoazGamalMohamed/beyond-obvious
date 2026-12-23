"""FILM 20, scene 9: blue swords.

Lines: 0 Z and Rankin was in the middle of all this | 1 B what did he see? Tell me! | 2 Z he said the lightning was like thick blue swords! | 3 B and the thunder? did he shut his ears? | 4 Z he did not only hear it: the thunder struck him in his body! (a flash inside the silk) |
5 B his parachute became a lamp! | 6 Z and when he saw its light he almost thought that he had died! | 7 B sir! You have not died! You are on the ninth floor! | 8 Z he should have arrived in ten minutes | 9 B and how many minutes have gone by? | 10 Z twenty... and he is still going up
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
SOURCES = [(2, 2, "MiGFlug"), (4, 4, "Time 1959"), (6, 6, "MiGFlug"), (8, 8, "MiGFlug")]


def shots(T):
    w, e = T.w, T.we
    return [dict(t0=0, f=live(s_middle)), dict(t0=w(1) - .3, f=live(s_tell)), dict(t0=w(2) - .3, f=live(s_swords)), dict(t0=w(3) - .3, f=live(s_ears)), dict(t0=w(4) - .3, f=live(s_struck)), dict(t0=e(4) + .15, f=live(s_flash)), dict(t0=w(5) - .3, f=live(s_lamp)),
            dict(t0=w(6) - .3, f=live(s_died)), dict(t0=w(7) - .3, f=live(s_sir)), dict(t0=w(8) - .3, f=live(s_ten)), dict(t0=w(9) - .3, f=live(s_minutes)), dict(t0=w(10) - .3, f=live(s_still))]


def hang(p, ch, x, y, z, t, lt, sw=.12, kick=.5, rot=0., s=1., k=1., wob=.8, **a):
    """The pilot under his silk at (x, y, z = his feet)."""
    a_ = sw * math.sin(lt * 2.1)
    p.E.location, p.E.rotation_euler = (x, y, z), (0, a_, rot)
    p.pose(t, ((-.26, 0, 1.80), (.26, 0, 1.80)), kick, 6)
    ch.E.location = (x + 1.42 * s * math.sin(a_), y + .05, z + 1.42 * s)
    ch.E.rotation_euler = (0, a_, 0)
    ch.set(k, lt, wob, **a)


def night(seed=1, k=1.2, r=6.2, kind="dark", k2="storm", span=20):
    A.air("volt", k)
    return I.Shaft(kind, r=r, seed=seed, front=-9, n=120, span=span, k2=k2)


def s_middle(S, T):
    """Rankin was in the middle of all this. The camera falls backwards from his eye: face, silk, cloud walls, flashes left and right, until he is a small lamp in a hall as big as a city."""
    SH = night(101, 1.1, 10., span=30)
    p, ch = I.Pilot((0, 0, 0)), I.Chute(None, 1.6, 2.1)
    BL = [I.Bolt((-6, 5, 7), (-3.6, 3, -4), 3, .040, .14, 15, 7, watt=1500), I.Bolt((6, 6, 8), (4.2, 3.4, -3), 7, .040, .14, 15, 7, watt=1500), I.Bolt((-2, 9, 8), (1.5, 8, -4), 12, .050, .14, 15, 7, watt=2200)]
    I.key(1.1, (0, 0, 1.4))

    def anim(t, lt, u):
        SH.set(lt * 1.2)
        for i, B in enumerate(BL):
            B.on(V.zap(lt, [.5 + .75 * i, 2.6 + .6 * i]))
        hang(p, ch, 0, 0, 0, t, lt, .10, .5, .1)
        p.look(.7 * math.sin(lt * 5), .3, 1, .4)
        k = ease(seg(u, .06, 1))
        cam((lerp(.12, 1.6, k), lerp(-.95, -12.5, k ** 1.3), lerp(1.62, .6, k)), (0, 0, lerp(1.56, 2.0, k)), lerp(26, 24, k), roll=lerp(.0, -.14, u))
        return {}
    return anim


def s_tell(S, T):
    """What did he see? Tell me! Burghi has a cinema seat, a bag of hail like popcorn, leans over to Ziad; the light of a flash runs over both of them."""
    A.air("volt", 1.25)
    I.floor("dark", 102, flat=2.4)
    I.bank([(-3.4, 4.4, 1.2, 1.9), (3.4, 4.6, 1.3, 1.9), (0, 6.2, 2.2, 2.3)], "dark", 3)
    b = I.burghi()
    for x in (-.45, .45):
        E = K.empty("se", (x, .85, 0))
        K.prim("cube", "se", I.CARP(), E, loc=(0, .16, .58), rot=(-.12, 0, 0), scale=(.27, .06, .46), size=2, bevel=.07)
        K.prim("cube", "se", I.CARP(), E, loc=(0, -.10, .22), scale=(.27, .24, .09), size=2, bevel=.05)
        for s in (-1, 1):
            K.prim("cube", "se", I.GOLD(), E, loc=(s * .31, -.06, .36), scale=(.035, .24, .025), size=2, bevel=.012)
    z = I.ziad((.48, .52, 0), -.22)
    BG = K.empty("bg", (0, 0, 0))
    V.lathe("bg", [(0, 0), (.095, 0), (.13, .24), (.125, .24), (.09, .02)], I.SILK(), BG, n=40)
    for i in range(6):
        a = i * PI / 3
        K.tube("bg", [(.098 * math.cos(a), .098 * math.sin(a), .01), (.115 * math.cos(a), .115 * math.sin(a), .12), (.132 * math.cos(a), .132 * math.sin(a), .23)], .012, I.RED(), BG)
    q = random.Random(4)
    for i in range(26):
        a, d = i * 2.4, .105 * math.sqrt(i / 26)
        I.stone((d * math.cos(a), d * math.sin(a), .235 + .03 * q.random()), .030, i, BG, I.FROST(), .3, 3)
    FL = K.light("AREA", (-1.2, -2.6, 2.2), 0, (.50, .92, 1), 2, (0, .7, 1.1))
    FL.visible_glossy = False
    I.key(1.05, (0, .6, 1.2))

    def anim(t, lt, u):
        FL.data.energy = 260 * V.zap(lt, [.4, 1.35, 2.3])
        s = math.sin(lt * 5)
        bu(T, t, lt, b, lerp(-.48, -.36, ease(seg(u, .1, .3))), .62, .45, z=.03, look=(.8, .4), wide=1., brow=.4, nod=-.05, tilt=.18 + .05 * s, arms=(1.35, .9 + .3 * s), blink=lt - 1.1)
        bpy.context.view_layer.update()
        BG.location = bpy.data.objects["b_hand.-1"].matrix_world.translation + Vector((.06, -.08, -.10))
        s2 = math.sin(lt * 2.4)
        zi(T, t, z, (.36, -.28, 1.18 + .02 * s2, -1.2, .3), (-.34, -.28, 1.10 - .02 * s2, -.9, .3), ease(seg(u, .0, .15)), yaw=-.45, pitch=.10, brows=.5, blink=lt - .7)
        cam((lerp(.7, -.4, ease(u)), lerp(-1.9, -1.65, u), lerp(1.40, 1.32, u)), (.02, .6, lerp(1.12, 1.18, u)), 24, roll=lerp(.05, -.05, u))
        return {}
    return anim


def s_swords(S, T):
    """He said the lightning was like thick blue swords! Ziad on a stage of cloud; from above huge swords of blue glass light with brass hilts drive into the floor left and right, one after the other, each with a thud of light."""
    A.air("volt", 1.1)
    I.floor("dark", 103, flat=2.8)
    I.bank([(-4.4, 5.4, 1.4, 2.1), (4.4, 5.6, 1.5, 2.2), (0, 7.4, 2.4, 2.6)], "dark", 3)
    z = I.ziad((0, .85, 0), .0)
    m = K.pbr("t_sw", (.10, .55, .75), .10, coat=1., emit=(.06, .55, .85), es=1.6)
    SW = []
    for i, (x, y, r) in enumerate(((-1.15, 1.7, .10), (1.10, 1.6, -.12), (-2.1, 2.9, .16), (2.05, 3.0, -.15), (-.55, 3.4, .05), (.75, 3.6, -.06))):
        E = K.empty("sw", (x, y, 0))
        E.rotation_euler = (0, r, .4 * r)
        v = [(-.11, 0, .30), (0, -.045, .30), (.11, 0, .30), (0, .045, .30), (-.13, 0, 1.75), (0, -.05, 1.75), (.13, 0, 1.75), (0, .05, 1.75), (0, 0, -.35)]
        K.mesh("sw", v, [(0, 4, 5, 1), (1, 5, 6, 2), (2, 6, 7, 3), (3, 7, 4, 0), (4, 7, 6, 5), (8, 0, 1), (8, 1, 2), (8, 2, 3), (8, 3, 0)], m, E, smooth=False)
        K.prim("cube", "sw", I.GOLD(), E, loc=(0, 0, 1.80), scale=(.34, .055, .05), size=2, bevel=.025)
        K.prim("cylinder", "sw", A.LEATH(), E, loc=(0, 0, 2.02), radius=.045, depth=.40, vertices=30)
        K.prim("uv_sphere", "sw", I.GOLD(), E, loc=(0, 0, 2.27), radius=.075, segments=30, ring_count=18)
        SW.append((E, K.light("POINT", (x, y - .3, .5), 0, (.30, .85, 1), .15)))
    n = 240
    q = np.random.default_rng(3).random((n, 4))
    SP = W.Dots(n, (.45, .90, 1), 3., "ssp")
    I.key(1.05, (0, .8, 1.4))

    def anim(t, lt, u):
        s = math.sin(lt * 2.4)
        P = np.zeros((n, 3))
        r = np.zeros(n) + 1e-5
        sh = 0
        for i, (E, l) in enumerate(SW):
            t1 = .24 + .10 * i
            a = seg(u, t1 - .06, t1)
            b_ = max(0, u - t1)
            E.location.z = 6 * (1 - a ** 2) + .02 * math.sin(lt * 37) * math.exp(-b_ * 30)
            l.data.energy = 26 * (a > 0) + 300 * math.exp(-b_ * 26) * (a >= 1)
            sh += .035 * math.sin(lt * 70) * math.exp(-b_ * 30) * (a >= 1)
            j = slice(i * 40, i * 40 + 40)
            g = seg(u, t1, t1 + .16)
            an = q[j, 0] * 6.283
            P[j] = np.column_stack([E.location.x + 1.1 * g * q[j, 1] * np.cos(an), E.location.y + .8 * g * q[j, 1] * np.sin(an), .1 + 2.2 * g * q[j, 2] - 2.0 * g * g])
            r[j] = .012 * (0 < g < 1) * (1 - g) + 1e-5
        SP.set(P, r)
        k = ease(seg(u, .12, .24))
        zi(T, t, z, (.44, -.18, lerp(1.10, 1.52, k) + .03 * s, -1.4, .2), (-.44, -.18, lerp(1.10, 1.48, k) - .03 * s, -1.4, .2), ease(seg(u, .02, .12)), yaw=.35 * math.sin(lt * 1.5), pitch=-.06, brows=.9, blink=lt - 1.6)
        cam((lerp(-1.0, .4, ease(u)) + sh, lerp(-1.9, -2.6, u), lerp(1.0, 1.35, u) + sh), (0, 1.0, lerp(1.45, 1.40, u)), 22, roll=lerp(-.07, .05, u))
        return {}
    return anim


def s_ears(S, T):
    """And the thunder? Did he shut his ears? Burghi shows it: two cake moulds as ear muffs, a scarf round the head, hat on top; behind him a drum of cloud booms."""
    A.air("volt", 1.25)
    I.floor("dark", 104, flat=2.2)
    PF = I.bank([(-1.9, 2.8, 1.0, 1.0), (1.9, 2.8, 1.0, 1.0), (0, 3.6, 1.9, 1.4)], "storm", 3)
    I.bank([(-4, 4.8, 1.8, 2.), (4, 4.8, 1.8, 2.)], "dark", 6)
    b = I.burghi()
    H = bpy.data.objects["b_head"]
    for s in (-1, 1):
        V.lathe("mu", [(.0, .10), (.07, .10), (.10, .06), (.12, .0), (.135, -.005), (.13, .015)], I.GOLD(), H, n=40).location = (s * .355, 0, .22)
        bpy.context.view_layer.update()
    for o in [o for o in bpy.data.objects if o.name.startswith("mu")]:
        o.rotation_euler = (0, PI / 2 * (1 if o.location.x > 0 else -1), 0)
    K.tube("sf", [(-.35, -.02, .10), (-.26, -.16, -.03), (0, -.22, -.06), (.26, -.16, -.03), (.35, -.02, .10)], .045, I.SAFF(), H)
    K.tube("sf", [(-.35, .0, .32), (-.24, .02, .46), (0, .03, .53), (.24, .02, .46), (.35, .0, .32)], .045, I.SAFF(), H)
    bpy.data.objects["phat"].location = (.05, 0, .54)
    I.key(1.25, (0, .6, 1.1))

    def anim(t, lt, u):
        c = (lt * 1.25) % 1
        q = math.exp(-c * 7)
        for i, o in enumerate(PF):
            o.scale = ((1.4 if i == 2 else 1.) * (1 + .16 * q),) * 3
        s = math.sin(lt * 5)
        bu(T, t, lt, b, 0, .62, .10 * s, z=.03 + .05 * q, look=(.5 * s, 0), wide=.8, brow=-.6 + .3 * s, tilt=.10 * s, arms=(2.35, 2.35), blink=lt - 1.0)
        cam((lerp(-.9, .4, ease(u)) + .015 * q, lerp(-1.75, -1.45, u), lerp(1.05, 1.22, u)), (0, .6, 1.16), 24, roll=lerp(-.06, .06, u) + .012 * q)
        return {}
    return anim


def s_struck(S, T):
    """He did not only hear it: the thunder struck him in his body! From the left a wave of brass rings rolls on; it goes through the pilot: he bends like a bow, his silk is pressed flat, then swings back."""
    SH = night(105, 1.25, 7.)
    p, ch = I.Pilot((0, 0, 0)), I.Chute(None, 1.5, 2.0)
    RG = [K.prim("torus", "rg", K.pbr("t_sr", (.90, .46, .06), .4, emit=(1, .30, .02), es=.45), None, rot=(0, PI / 2, 0), major_radius=1., minor_radius=.020, major_segments=90) for _ in range(9)]
    WD = W.Dots(700, (.60, .86, .72), .3, "wd")
    q = np.random.default_rng(3).random((700, 4))
    B = I.Bolt((-6, 5, 7), (-4.4, 3, -3), 5, .05, .14, 15, 7, watt=2000)
    I.key(1.2, (0, 0, 1.5))

    def anim(t, lt, u):
        SH.set(lt * 1.5)
        B.on(V.zap(lt, [.35, .9]))
        h = .46
        hit = math.exp(-max(0, u - h) * 7) * seg(u, h - .02, h + .03)
        sw = 1.15 * hit * math.cos(max(0, u - h) * 22)
        x = .8 * hit
        p.E.location, p.E.rotation_euler = (x, 0, .1), (.10 * hit * math.sin(lt * 50), -sw * .8, .3 - .4 * hit)
        p.pose(t, ((-.30, -.2 * hit, 1.80), (.30, -.2 * hit, 1.80)), .5 + 1.2 * hit, 6, bend=1.6 * hit)
        p.look(-.8 * (1 - hit), .2, lerp(1, .15, hit), hit)
        ch.E.location, ch.E.rotation_euler = (x - 1.35 * math.sin(sw * .5) * .5, .05, 1.52), (0, -sw * .5, 0)
        ch.set(lerp(1, .72, hit), lt, .8 + 2 * hit, flat=.6 * hit)
        for i, r in enumerate(RG):
            g = seg(u, .16 + .018 * i, .78 + .018 * i)
            r.location = (lerp(-6.5, 7, g), .4, 1.7)
            r.scale = (1.5 + .10 * i if 0 < g < 1 else 1e-4,) * 3
        g = (q[:, 0] + lt * 1.4) % 1
        on = seg(u, .30, .45)
        WD.set(np.column_stack([-4 + 8.5 * g, -1.5 + 4 * q[:, 1], -.5 + 4.2 * q[:, 2]]), (.004 + .010 * q[:, 3]) * on + 1e-5)
        sh = .05 * hit * math.sin(lt * 70)
        cam((lerp(-1.1, .7, ease(u)) + sh, lerp(-5.0, -4.4, u), lerp(1.2, 1.6, u) + sh), (.12, 0, 1.95), 22, roll=lerp(-.05, .08, u) + sh)
        return {}
    return anim


def s_flash(S, T):
    """A flash inside the silk. From below through the lines: a small bolt crawls over the hem, dives in; the whole canopy lights up amber-white like a lantern, every seam black against it."""
    SH = night(106, .9, 7.)
    p, ch = I.Pilot((0, 0, 0)), I.Chute(None, 1.7, 2.2, 16)
    B = I.Bolt((1.6, .3, 3.6), (-1.0, -.2, 3.3), 21, .020, .14, 15, 6, watt=300)
    l = K.light("POINT", (0, 0, 3.6), 0, (1, .80, .42), .3)
    I.key(.8, (0, 0, 1.4))

    def anim(t, lt, u):
        SH.set(lt * 1.5)
        hang(p, ch, 0, 0, 0, t, lt, .06, .5, .1)
        p.look(0, 1, 1, .8)
        f = V.zap(lt, [.30, .62])
        B.on(f)
        g = ease(seg(lt, .34, .6))
        ch.glow((.50 + .10 * math.sin(lt * 29)) * g + 1.2 * f * (lt > .5))
        l.data.energy = 130 * g + 700 * f
        cam((lerp(1.2, .3, u), lerp(-2.4, -2.0, u), lerp(-.7, -.45, u)), (0, 0, lerp(2.4, 2.7, u)), 20, roll=lerp(-.14, .08, u))
        return {}
    return anim


def s_lamp(S, T):
    """His parachute became a lamp! Burghi on a cloud under the glowing silk, reads a newspaper in its light, slippers on, as if in his living room; moths of snow circle the lamp."""
    A.air("volt", 1.1)
    SH = I.Shaft("dark", r=6.4, seed=107, front=-9, n=110, span=20, k2="storm")
    b = I.burghi()
    I.bank([(-.55, .75, -.42, .80), (.15, .95, -.50, .75), (-1.1, 1.0, -.40, .7), (-.4, 1.5, -.1, .8)], "storm", 3)
    p, ch = I.Pilot((1.25, 1.0, 0), 0, .78), I.Chute(None, 1.25, 1.5, 16)
    ch.glow(.42)
    l = K.light("POINT", (1.2, .9, 3.0), 150, (1, .76, .38), .35)
    NP = M.sheet("np", 18, 10, lambda a, c: (0, 0, 0), A.PAPER(), None)
    X, Y = np.meshgrid(np.linspace(-1, 1, 18), np.linspace(-1, 1, 10))
    LN = [K.tube("nl", [(0, 0, 0)] * 2, .004, A.INK()) for _ in range(12)]
    MO = W.Dots(46, (1, .86, .50), 1.2, "mo")
    q = np.random.default_rng(3).random((46, 4))
    I.key(1., (-.2, .6, 1.2))

    def pt(x, y, lt):
        return Vector((-.46 + .29 * x, .30 + .10 * abs(x) + .012 * math.sin(lt * 6 + x * 4), 1.0 + .19 * y))

    def anim(t, lt, u):
        SH.set(lt * 1.2)
        a = .10 * math.sin(lt * 1.8)
        p.E.location, p.E.rotation_euler = (1.25, 1.0, .35), (0, a, -.4)
        p.pose(t, ((-.26, 0, 1.80), (.26, 0, 1.80)), .4, 5)
        p.look(-.8, .1, 1, .3)
        ch.E.location, ch.E.rotation_euler = (1.25 + 1.1 * math.sin(a), 1.05, 1.46), (0, a, 0)
        ch.set(1, lt, .6)
        g = .42 + .05 * math.sin(lt * 23)
        ch.glow(g)
        l.data.energy = 150 + 26 * math.sin(lt * 23)
        s = math.sin(lt * 3)
        pk = ease(seg(u, .45, .58))
        bu(T, t, lt, b, -.45, .72, .12, z=.12, look=(lerp(.3 * s, .9, pk), lerp(-.5, .7, pk)), wide=.3 + .7 * pk, brow=.8, nod=.12 - .16 * pk, tilt=.05 * s, arms=(1.35, 1.35), blink=lt - 1.0)
        A.put(NP, [tuple(pt(x, y, lt)) for x, y in zip(X.ravel(), Y.ravel())])
        for i, o in enumerate(LN):
            sd = -1 if i % 2 else 1
            y = .7 - .26 * (i // 2)
            A.pts(o, [pt(sd * .14, y, lt) + Vector((0, -.008, 0)), pt(sd * .85, y, lt) + Vector((0, -.008, 0))])
        th = q[:, 0] * 6.283 + lt * (1.5 + 2 * q[:, 1])
        r = .55 + .7 * q[:, 2]
        MO.set(np.column_stack([1.2 + r * np.cos(th), .6 + .7 * r * np.sin(th), 2.1 + .5 * np.sin(th * 1.7 + q[:, 3] * 6)]), .006 + .007 * q[:, 3])
        cam((lerp(-1.3, .1, ease(u)), lerp(-2.7, -2.4, u), lerp(1.2, 1.4, u)), (.28, .6, lerp(1.35, 1.52, u)), 22, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_died(S, T):
    """And when he saw its light he almost thought that he had died. The pilot's face in the soft amber light of the silk, mouth open, eyes up; the noise is gone; feather-light snow; he slowly folds his hands; Ziad speaks quietly from the side."""
    SH = night(108, 1.0, 6.6, "storm", "lemon")
    p, ch = I.Pilot((.42, 1.1, 0), -.1), I.Chute(None, 1.6, 2.1)
    ch.glow(.5)
    K.light("AREA", (.42, .9, 3.6), 260, (1, .80, .44), 1.8, (.42, .9, 1.)).visible_glossy = False
    z = I.ziad((-.62, .55, 0), .35)
    I.puff((-.62, .6, -.56), (.85, .8, .56), "storm", None, 2)
    SN = I.snowdots(200, ((-2, 2), (-.5, 3), (0, 3.4)), 4, (.005, .012), (1, .86, .52), .7, "sn9")
    I.key(.9, (0, .6, 1.4))

    def anim(t, lt, u):
        SH.set(lt * .5)
        SN(lt, -.25, .2)
        ch.glow(.46 + .06 * math.sin(lt * 5))
        a = .05 * math.sin(lt * 1.3)
        k = ease(seg(u, .45, .70))
        p.E.location, p.E.rotation_euler = (.42, 1.1, .02), (0, a, -.10)
        p.pose(t, ((lerp(-.26, -.035, k), lerp(0, -.36, k), lerp(1.80, 1.16, k)), (lerp(.26, .035, k), lerp(0, -.36, k), lerp(1.80, 1.16, k))), .15, 3)
        p.H.rotation_euler = (-.24, 0, 0)
        p.look(0, 1, .1 if .36 < u < .385 else 1, .6 - .4 * k)
        ch.E.location, ch.E.rotation_euler = (.42, 1.15, 1.46), (0, a, 0)
        ch.set(1, lt, .3)
        s = math.sin(lt * 2.0)
        zi(T, t, z, (.42, -.24, 1.18 + .02 * s, -1.4, .15), (-.34, -.22, 1.06, -1., .3), ease(seg(u, .02, .2)), yaw=lerp(.45, -.05, seg(u, .30, .45)), pitch=lerp(-.05, .02, u), brows=.35, blink=lt - 1.5, lids=.1)
        cam((lerp(-.6, .35, ease(u)), lerp(-1.7, -1.15, ease(u)), lerp(1.35, 1.52, u)), (.02, .8, lerp(1.45, 1.52, u)), 23, roll=lerp(-.04, .04, u))
        return {}
    return anim


def s_sir(S, T):
    """Sir! You have not died! You are on the ninth floor! The cage draws level; Burghi leans out with a megaphone and the bell and shouts it into the ear of the praying pilot, who jumps."""
    SH = night(109, 1.2, 6.8, "storm", "dark")
    L_ = I.Lift(loc=(-.95, .35, 0), lamp=70)
    p, ch = I.Pilot((1.15, .1, 0), -.7), I.Chute(None, 1.5, 1.9)
    b = I.burghi()
    MG = K.empty("mg", (0, 0, 0))
    V.lathe("mg", [(.035, 0), (.045, .02), (.06, .10), (.16, .30), (.175, .31), (.155, .295), (.05, .10)], I.GOLD(), MG, n=50)
    BL = I.bell(None, (0, 0, 0), 1.0)
    I.key(1.15, (0, -.1, 1.4))

    def anim(t, lt, u):
        SH.set(lt * 2)
        q = 1 - ease(seg(u, 0, .16))
        zl = -2.2 * q
        L_.E.location.z = zl
        L_.dial(.80 + .01 * math.sin(lt * 17))
        s = math.sin(lt * 7)
        bu(T, t, lt, b, -.42, -.30, .80, z=zl, look=(.8, .2), wide=.8, brow=1., nod=-.05, tilt=.20 + .05 * s, arms=(1.6 + .5 * s, 1.9), blink=lt - 1.4)
        bpy.context.view_layer.update()
        h = bpy.data.objects["b_hand.1"].matrix_world.translation
        MG.location, MG.rotation_euler = h + Vector((-.02, -.05, .10)), (0, PI / 2 - .25, .08)
        MG.scale = (1 + .06 * T.amp(t, "B"),) * 3
        BL.location = bpy.data.objects["b_hand.-1"].matrix_world.translation + Vector((0, -.04, .02))
        BL.rotation_euler = (.5 * s, .3, 0)
        j = seg(u, .34, .38) * math.exp(-max(0, u - .38) * 6)
        a = .08 * math.sin(lt * 2) + .25 * j * math.sin(lt * 19)
        p.E.location, p.E.rotation_euler = (1.15, .1, .05 + .16 * j), (0, a, lerp(-.2, -.95, seg(u, .36, .44)))
        k = seg(u, .34, .40)
        p.pose(t, ((lerp(-.035, -.30, k), lerp(-.36, 0, k), lerp(1.16, 1.80, k)), (lerp(.035, .30, k), lerp(-.36, 0, k), lerp(1.16, 1.80, k))), .2 + .9 * j, 9)
        p.look(-.3, lerp(-.2, .1, k), .1 if u < .34 else 1, .9 * k)
        ch.E.location, ch.E.rotation_euler = (1.15, .15, 1.48), (0, a * .5, 0)
        ch.set(1, lt, .8)
        ch.glow(.10)
        cam((lerp(-.7, .3, ease(u)), lerp(-3.5, -3.0, u), lerp(1.2, 1.45, u)), (.25, -.05, lerp(1.35, 1.45, u)), 23, roll=lerp(-.05, .06, u))
        return {}
    return anim


def clock(loc=(0, 0, 0), r=.62, par=None):
    """A pocket watch as big as a table. hand(minutes)."""
    E = K.empty("wa", loc, par)
    K.prim("cylinder", "wa", I.GOLD(), E, rot=(PI / 2, 0, 0), radius=r, depth=.12, vertices=100, bevel=.03)
    K.prim("cylinder", "wa", A.CREAM(), E, loc=(0, -.062, 0), rot=(PI / 2, 0, 0), radius=r * .86, depth=.01, vertices=100)
    K.prim("torus", "wa", I.GOLD(), E, loc=(0, -.065, 0), rot=(PI / 2, 0, 0), major_radius=r * .90, minor_radius=r * .055, major_segments=100)
    for i in range(60):
        a, q = PI / 30 * i, i % 5 == 0
        K.tube("wa", [(r * (.70 if q else .77) * math.cos(a), -.070, r * (.70 if q else .77) * math.sin(a)), (r * .81 * math.cos(a), -.070, r * .81 * math.sin(a))], .013 if q else .005, A.INK(), E)
    K.prim("cylinder", "wa", I.GOLD(), E, loc=(0, 0, r * 1.10), radius=r * .10, depth=r * .22, vertices=30, bevel=.01)
    K.prim("torus", "wa", I.GOLD(), E, loc=(0, 0, r * 1.36), rot=(PI / 2, 0, 0), major_radius=r * .20, minor_radius=r * .035, major_segments=50)
    H = K.empty("wh", (0, -.085, 0), E)
    K.tube("wa", [(0, 0, -.08), (0, 0, r * .35), (0, 0, r * .74)], .018, I.RED(), H, [1.3, 1, .4])
    K.prim("uv_sphere", "wa", I.GOLD(), E, loc=(0, -.09, 0), radius=.04, segments=24, ring_count=14)
    m = K.pbr("t_wg%d" % id(E), (1, .42, .05), .5, emit=(1, .30, .02), es=.25, alpha=.75)
    SEC = K.mesh("ws", [(0, -.076, 0)] * 62, [(0, i + 1, i + 2) for i in range(60)], m, E, smooth=False)

    def f(mn):
        H.rotation_euler.y = mn / 60 * 2 * PI
        A.put(SEC, [(0, -.076, 0)] + [(r * .66 * math.sin(mn / 60 * 2 * PI * i / 60), -.076, r * .66 * math.cos(mn / 60 * 2 * PI * i / 60)) for i in range(61)])
    return E, f


def s_ten(S, T):
    """He should have arrived in ten minutes. Ziad beside a watch as big as a cart wheel: the red hand walks to ten and paints an amber slice; a tiny brass pilot stands ready at the bottom with his bag, looks up, waits."""
    A.air("volt", 1.3)
    I.floor("storm", 110, flat=2.8)
    I.bank([(-4., 5, 1.4, 2.), (4., 5.2, 1.5, 2.1), (0, 7, 2.2, 2.4)], "dark", 3)
    z = I.ziad((-.62, .95, 0), .28)
    E, F = clock((.52, .95, 1.22), .62)
    E.rotation_euler.z = -.15
    I.puff((1.0, .40, .16), (.32, .24, .17), "storm", None, 2)
    p = I.Pilot((.93, .34, .30), .0, .32)
    p.z0 = .30
    H_.suitcase((1.12, .30, .28), .16, (.30, .10, .03))
    I.key(1.25, (0, .8, 1.3))

    def anim(t, lt, u):
        F(10 * ease(seg(u, .20, .62)) + .001)
        s = math.sin(lt * 2.4)
        E.location.z = 1.22 + .015 * s
        p.walk(lt * 7 * (u > .6), .5 * (u > .6))
        p.look(-.4, .9, .1 if .5 < u < .53 else 1, 0)
        k = ease(seg(u, .20, .62))
        a = 2 * PI * 10 * k / 60
        zi(T, t, z, A.grip(z, (.22 + .24 * math.sin(a), .72, 1.20 + .30 * math.cos(a)), -1.1, .8), (-.36, -.24, 1.12 + .02 * s, -1.1, .3), ease(seg(u, .02, .16)), yaw=.42 - .40 * seg(u, .66, .76), brows=.5, blink=lt - 1.2)
        cam((lerp(-.9, .35, ease(u)), lerp(-1.75, -1.45, u), lerp(1.45, 1.22, u)), (.10, .8, lerp(1.22, 1.14, u)), 23, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_minutes(S, T):
    """And how many minutes have gone by? Burghi climbs into the works of the giant watch: his face looks out between brass wheels that turn, his hat goes round on one of them."""
    A.air("volt", 1.25)
    I.floor("storm", 111, flat=2.8)
    b = I.burghi(hat=False)
    WL = []
    for i, (x, zz, r, n) in enumerate(((-.62, 1.55, .42, 18), (.60, 1.62, .34, 14), (.70, .75, .46, 20), (-.66, .62, .36, 15), (.02, 2.12, .26, 11))):
        E = K.empty("gr", (x, .52 + .05 * (i % 2), zz))
        K.prim("torus", "gr", I.GOLD(), E, rot=(PI / 2, 0, 0), major_radius=r * .84, minor_radius=r * .10, major_segments=70)
        for j in range(n):
            a = 2 * PI * j / n
            K.prim("cube", "gr", I.GOLD(), E, loc=(r * .97 * math.cos(a), 0, r * .97 * math.sin(a)), rot=(0, -a, 0), scale=(.045, .030, r * .12), size=2, bevel=.008)
        for j in range(4):
            a = PI / 4 * (2 * j + 1)
            K.tube("gr", [(0, 0, 0), (r * .4 * math.cos(a), 0, r * .4 * math.sin(a)), (r * .8 * math.cos(a), 0, r * .8 * math.sin(a))], r * .055, I.GOLD(), E)
        K.prim("uv_sphere", "gr", I.RED(), E, loc=(0, -.03, 0), radius=r * .13, segments=24, ring_count=14)
        WL.append((E, r, 1 if i % 2 else -1))
    HT = I.pillbox(None, .8)
    K.prim("torus", "fr", I.GOLD(), None, loc=(0, .72, 1.15), rot=(PI / 2, 0, 0), major_radius=1.45, minor_radius=.10, major_segments=120)
    I.key(1.25, (0, .6, 1.2))

    def anim(t, lt, u):
        for E, r, d in WL:
            E.rotation_euler.y = d * lt * .55 / r
        E, r, d = WL[1]
        a = -d * lt * .55 / r
        HT.location = E.location + Vector((r * math.cos(a), -.10, r * math.sin(a) + .02))
        HT.rotation_euler = (0, 0, 0)
        s = math.sin(lt * 4)
        bu(T, t, lt, b, 0, .85, .08 * s, z=.03 + .03 * abs(s), look=(.7 * math.cos(a), .7 * math.sin(a) + .3), wide=.9, brow=-.4, tilt=.16 * s, arms=(2.3 + .1 * s, 1.5 + .2 * s), blink=lt - .9)
        cam((lerp(.9, -.35, ease(u)), lerp(-2.0, -1.6, u), lerp(1.05, 1.22, u)), (0, .7, 1.20), 23, roll=lerp(.08, -.08, u))
        return {}
    return anim


def s_still(S, T):
    """Twenty... and he is still going up. The hand walks on to twenty; Ziad looks up slowly; behind the watch the pilot with his silk rises past, small, higher and higher into the dark, and the camera goes after him."""
    SH = night(112, 1.15, 7.4, "storm", "dark", 24)
    z = I.ziad((-.58, .75, 0), .22)
    I.puff((-.3, .85, -.66), (1.7, 1.0, .64), "storm", None, 2)
    E, F = clock((.50, .85, 1.08), .50)
    p, ch = I.Pilot((0, 0, 0), 0, .8), I.Chute(None, 1.2, 1.5)
    ch.glow(.22)
    l = K.light("POINT", (0, 0, 0), 60, (1, .76, .38), .3)
    I.key(1.1, (0, .6, 1.3))

    def anim(t, lt, u):
        SH.set(lt * .8)
        F(10 + 10 * ease(seg(u, .06, .42)))
        zz = lerp(-1.6, 6.2, ease(seg(u, .25, 1)))
        a = .10 * math.sin(lt * 2)
        p.E.location, p.E.rotation_euler = (.75, 2.9, zz), (0, a, -.2)
        p.pose(t, ((-.26, 0, 1.80), (.26, 0, 1.80)), .5, 6)
        p.look(0, -.6, 1, .3)
        ch.E.location, ch.E.rotation_euler = (.75, 2.95, zz + 1.13), (0, a, 0)
        ch.set(1, lt, .7)
        l.location = (.75, 2.6, zz + 2.3)
        s = math.sin(lt * 2.0)
        k = ease(seg(u, .42, .72))
        zi(T, t, z, (.40, -.26, lerp(1.10, 1.42, k) + .02 * s, -1.4, .2), (-.34, -.22, 1.05, -.9, .4), ease(seg(u, .02, .18)), yaw=lerp(.38, .15, k), pitch=lerp(.06, -.42, k), brows=.3 + .5 * k, blink=lt - 1.0)
        cam((lerp(-.5, .25, ease(u)), lerp(-1.7, -2.3, u), lerp(1.35, .95, u)), (.10, 1.1, lerp(1.22, 2.35, ease(seg(u, .4, 1)))), 22, roll=lerp(-.04, .07, u))
        return {}
    return anim
