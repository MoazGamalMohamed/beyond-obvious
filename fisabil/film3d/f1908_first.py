"""FILM 19, scene 8: the first traveller.

Lines: 0 B and now the borders are open! Where are the travellers? | 1 Z there is nothing alive here; no herb, not even an ant | 2 B this is very boring! I will sleep a little | (snoring; foam; plip) 3 Z Burghi! Get up! A traveller has arrived! | 4 B where is he? I see nobody! | 5 Z under your foot; a small seed, it came with the sea |
6 B what is your name? Where do you come from? How many days will you stay? | 7 Z this is the sea rocket; the first plant on the island | 8 B welcome, Rashad! You are my first citizen! | 9 Z and it grew here while the volcano had not calmed down yet! | 10 B he is braver than me! Don't tell anybody.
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
SOURCES = [(5, 5, "Christian Science Monitor"), (7, 7, "Environment Agency of Iceland"), (9, 9, "All About Birds")]


def shots(T):
    w, e = T.w, T.we
    return [dict(t0=0, f=live(s_open)), dict(t0=w(1) - .3, f=live(s_bare)), dict(t0=w(2) - .3, f=live(s_bored)), dict(t0=e(2) + .25, f=live(s_foam)), dict(t0=w(3) - .3, f=live(s_wake)), dict(t0=w(4) - .3, f=live(s_spy)), dict(t0=w(5) - .3, f=live(s_seed)),
            dict(t0=w(6) - .3, f=live(s_quiz)), dict(t0=w(7) - .3, f=live(s_plant)), dict(t0=w(8) - .3, f=live(s_citizen)), dict(t0=w(9) - .3, f=live(s_bombs)), dict(t0=w(10) - .3, f=live(s_under))]


def beach(seed=3, k=1.4, look="sea", clear=2.4, amp=.07):
    """Black beach: the sea lies in front of us to the left; foam runs up. Returns h, tick(t, reach)."""
    h = I.lava(look=look, k=k, amp=amp, seed=seed, up=lambda x, y: I.cones(x, y) - .55 * max(0, math.tanh((-x - 1.7 + .3 * math.sin(y * .7)) * .9)), clear=clear)
    X, Y = np.meshgrid(np.linspace(-34, 1.4, 150), np.linspace(-4, 60, 110))
    S_ = M.sheet("bs", 150, 110, lambda a, b: (0, 0, 0), K.pbr("bsm", (.012, .10, .072), .08, coat=1., bump=.3, bscale=2.5), None)
    F_ = W.Dots(15000, (.80, .84, .66), .22, "bf")
    d = np.random.default_rng(seed).random((15000, 5))
    HG = np.array([[h(x, y) for x in np.linspace(-3.4, 1.4, 60)] for y in np.linspace(-1, 12, 60)])

    def ground(x, y):
        i = np.clip((x + 3.4) / 4.8 * 59, 0, 59).astype(int)
        j = np.clip((y + 1) / 13 * 59, 0, 59).astype(int)
        return HG[j, i]

    def tick(t, reach=None):
        r = (.5 + .5 * math.sin(t * 1.1)) if reach is None else reach
        lv = lambda x, y: -.36 + .30 * r + .035 * np.sin(X * 1.6 + t * 1.7) * 0 + .03 * np.sin(x * 2.1 + t * 1.6) + .03 * np.sin(y * 1.3 - t * 1.2 + x)
        A.put(S_, np.column_stack([X.ravel(), Y.ravel(), lv(X, Y).ravel() if False else (-.36 + .30 * r + .03 * np.sin(X * 2.1 + t * 1.6) + .03 * np.sin(Y * 1.3 - t * 1.2 + X)).ravel()]))
        y = -.8 + 12 * d[:, 0] ** 1.5
        xs = np.linspace(-3.4, 1.4, 60)
        G = np.stack([ground(np.full(15000, x), y) for x in xs])
        L_ = -.36 + .30 * r
        dry = G > L_
        e = xs[np.argmax(dry, 0)]
        x = e - .55 * d[:, 1] ** 1.7 + .05
        F_.set(np.column_stack([x, y, np.maximum(L_ + .03, ground(x, y) + .01) + .03 * d[:, 2]]), .004 + .012 * d[:, 3] ** 2)
        return L_
    return h, tick


def s_open(S, T):
    """Now the borders are open! The barrier goes up; a red carpet rolls down to the waterline; Burghi beside it salutes; nobody, only wind."""
    h, tick = beach(3)
    B = I.Barrier((.55, 2.9, h(.5, 2.9)), 2.3, rot=PI, h=1.05)
    b = I.burghi()
    n = 60
    CP = M.sheet("cp", 12, n, lambda a, c: (0, 0, 0), R.mat("crp", (.55, .040, .010), .95, bump=.6, bscale=60), None)
    RL = K.prim("cylinder", "rl", bpy.data.materials["crp"], None, rot=(PI / 2, 0, 0), radius=.16, depth=.92, vertices=50)
    I.key(1.35, (0, 2.3, 1.2))

    def anim(t, lt, u):
        tick(t)
        k = ease(seg(u, .05, .75))
        B.set(1.25 * ease(seg(u, .02, .28)) + .02 * math.sin(lt * 7))
        x1 = lerp(1.1, -1.75, k)
        q = np.linspace(0, 1, n)
        X = lerp(1.6, x1, q)
        Z = np.array([h(x, 2.0) for x in X]) + .05
        V_ = np.stack([np.stack([X, np.full(n, 1.62 + .76 * j / 11), Z], 1) for j in range(12)], 1)
        A.put(CP, V_.reshape(-1, 3))
        r = lerp(.20, .06, k)
        RL.location, RL.rotation_euler, RL.scale = (x1, 2.0, h(x1, 2.0) + r + .04), (PI / 2, 0, 0), (r / .16, r / .16, .86)
        bu(T, t, lt, b, 1.05, 1.35, -.35 - .3 * seg(u, .6, .8), z=h(1.05, 1.35) + .03, look=(-.6, .1), wide=.4 + .3 * seg(u, .6, .8), brow=.3, tilt=.03 * math.sin(lt * 2), arms=(1.0, lerp(2.6, 1.2, seg(u, .7, .85))), blink=lt - 1.5)
        cam((lerp(-1.0, .15, ease(u)), lerp(-1.9, -1.4, u), lerp(1.7, 1.35, u)), (lerp(-.1, .1, u), 2.4, lerp(.85, .95, u)), 21, roll=lerp(-.06, .04, u))
        return {}
    return anim


def s_bare(S, T):
    """There is nothing alive here; no herb, not even an ant. Ziad turns a stone round: nothing; shows us the empty underside; the bare black land steams to the horizon."""
    h = I.lava(look="mist", k=1.5, seed=31, clear=2)
    z = I.ziad((-.35, 1.7, h(-.35, 1.7) + .01), .15)
    ST = M.chunk(None, .20, 4, I.LAVA(), .6, 5)
    PK = I.steam(2600, ((-3, 7), (2.6, 6), (5, 11), (-6, 12)))
    I.key(1.45, (0, 1.6, 1.2))

    def anim(t, lt, u):
        PK(lt)
        s = math.sin(lt * 2.4)
        k = ease(seg(u, .40, .55))
        g = Vector((.30, -.42, 1.12 + .03 * s))
        zi(T, t, z, (.42, -.30, 1.22 + .22 * k + .03 * s, -1.4, .9), (.06, -.44, 1.05 + .03 * s, .9, .5), 1., yaw=.12, pitch=.18 * (1 - k), brows=.1 + .4 * k, blink=lt - 1.3)
        bpy.context.view_layer.update()
        ST.location = z.matrix_basis @ Vector((.12, -.50, 1.18 + .03 * s))
        ST.rotation_euler = (2.8 * k, .3 * s, .5)
        cam((lerp(.85, -.55, ease(u)), lerp(-1.0, -.75, u), lerp(1.35, 1.5, u)), (.0, 1.9, lerp(1.20, 1.28, u)), 23, roll=lerp(.05, -.05, u))
        return {}
    return anim


def s_bored(S, T):
    """This is very boring! Burghi at his desk builds a tower out of stamps and passports; it falls; his head sinks on the desk: tock."""
    h, tick = beach(5, look="lemon", k=1.3)
    D_ = I.post((0, 1.05, h(0, 1.05)), 0., lamp=False)
    b = I.burghi()
    PS = [K.prim("cube", "ps", (I.VERM, I.OFFI, A.LEATH, I.YEL)[i % 4](), None, scale=(.095, .010, .065) if i % 2 else (.065, .012, .05), size=2, bevel=.004) for i in range(9)]
    I.key(1.4, (0, 1, 1.2))

    def anim(t, lt, u):
        tick(t)
        f = seg(u, .42, .62)
        sl = ease(seg(u, .66, .86))
        for i, o in enumerate(PS):
            z0 = .78 + (.14 if i % 2 else .0) + .155 * (i // 2)
            y0 = h(0, 1.05)
            q = (-1) ** i
            g = max(0, f - .03 * i)
            o.location = (.34 + .02 * math.sin(i * 3 + lt * 2 * (f <= 0)) + q * .55 * g * (.5 + i / 9), .92 - .5 * g, y0 + max(.77, z0 - 1.9 * g * g) if g < .75 else y0 + max(.05, z0 - 1.9 * g * g))
            o.rotation_euler = (5 * g * q, (PI / 2 if i % 2 == 0 else 0) + 4 * g, .3 * q)
        bu(T, t, lt, b, -.02, 1.52, .06, z=h(0, 1.5) + .03 + .02 * (1 - sl), look=(.5, .1 - .6 * f), wide=lerp(.3, .0, sl), brow=.3, nod=lerp(.05, .50, sl), tilt=lerp(.10 * math.sin(lt * 1.6), .28, sl), arms=(1.35, lerp(1.6, 1.15, sl)), blink=9 if sl < .8 else .09)
        cam((lerp(-.95, .50, ease(u)), lerp(-1.05, -.85, u), lerp(1.45, 1.25, u)), (.05, 1.2, lerp(1.08, 1.0, u)), 23, roll=lerp(-.05, .06, u))
        return {}
    return anim


def s_foam(S, T):
    """Low at the water line: foam runs up, leaves something small and golden, runs back; the seed rolls, plip, against the wheel of the sleeping officer; behind him his snore is a bubble that grows and shrinks."""
    h, tick = beach(6, look="lemon", k=1.3, amp=.05)
    b = I.burghi()
    D_ = I.post((.75, 2.0, h(.75, 2.0)), .35, lamp=False)
    SD = seed_(.055)
    BB = K.prim("uv_sphere", "bb", K.pbr("bbl", (.70, .92, .70), .03, alpha=.25, coat=1.), None, radius=1, segments=40, ring_count=26)
    I.key(1.35, (0, 1.6, .9))

    def anim(t, lt, u):
        tick(t, .95 * math.sin(PI * min(1, .25 + u * .95)))
        k = ease(seg(u, .40, .85))
        x = lerp(-1.0, .20, k)
        y = lerp(.60, .95, k)
        SD.location, SD.rotation_euler = (x, y, h(x, y) + .085), (0, 9 * k, .4)
        SD.scale = (1.7 * (u > .30) + 1e-4,) * 3
        bu(T, t, lt, b, .55, 1.45, -.35, z=h(.55, 1.45) + .03, look=(0, 0), wide=0, nod=.42, tilt=.26 + .03 * math.sin(lt * 2), arms=(1.0, 1.0), blink=.09)
        bpy.context.view_layer.update()
        p = bpy.data.objects["b_head"].matrix_world @ Vector((0, -.36, .10))
        r = .05 + .10 * (.5 + .5 * math.sin(lt * 2.6))
        BB.location, BB.scale = p + Vector((-.5 * r, -r, -.3 * r)), (r, r, r)
        cam((lerp(-1.3, -.35, ease(u)), lerp(-1.0, -.75, u), lerp(.42, .50, u)), (lerp(-.25, .22, u), 1.4, lerp(.55, .58, u)), 21, roll=lerp(-.05, .04, u))
        return {}
    return anim


def seed_(r=.05):
    """The seed: a corky golden nut with a ridge and two shy eyes."""
    E = K.empty("sed", (0, 0, 0))
    m = R.mat("sdm", (.62, .36, .09), .7, bump=.7, bscale=60, col2=(.38, .19, .04), cscale=14)
    K.prim("uv_sphere", "sd", m, E, scale=(r, r * .8, r * 1.35), segments=40, ring_count=26)
    K.prim("torus", "sd", m, E, scale=(1, .82, 1), major_radius=r * .95, minor_radius=r * .16, major_segments=40)
    K.prim("cone", "sd", m, E, loc=(0, 0, r * 1.35), radius1=r * .35, radius2=r * .05, depth=r * .6, vertices=16)
    return E


def s_wake(S, T):
    """Get up! A traveller has arrived! Ziad shakes the desk; Burghi shoots up like a spring, papers fly, he salutes in the wrong direction, his cap turned round."""
    h, tick = beach(7, look="lemon", k=1.35)
    D_ = I.post((.45, 1.35, h(.45, 1.35)), .1, lamp=False)
    b = I.burghi()
    z = I.ziad((-.62, 1.45, h(-.62, 1.45) + .01), .65)
    PG = [K.prim("cube", "pg", A.PAPER(), None, scale=(.075, .002, .10), size=2) for _ in range(14)]
    q = random.Random(4)
    PV = [(q.uniform(-1, 1), q.uniform(-.6, .4), q.uniform(1.6, 2.8), q.uniform(-6, 6)) for _ in PG]
    I.key(1.4, (0, 1.4, 1.2))
    oc = bpy.data.objects["ocap"]

    def anim(t, lt, u):
        tick(t)
        j = seg(u, .30, .42)
        up = math.sin(PI * min(1, j)) * .42
        sh = math.sin(lt * 26) * (u < .30) * .02
        D_.location.x = .45 + sh
        a = ease(seg(u, .30, .38))
        oc.rotation_euler.z = 2.9 * a
        oc.location.z = .410 + .30 * math.sin(PI * seg(u, .30, .5))
        bu(T, t, lt, b, .52 + sh, 1.95 - .0, lerp(0, .75, seg(u, .42, .55)), z=h(.5, 1.95) + .03 + up, look=(.8, .1), wide=1.2 * a, brow=.8 * a, nod=.45 * (1 - a), tilt=.25 * (1 - a), arms=(lerp(1.0, 2.62, a), 1.0 + .4 * up), blink=lt - 2.6 if a > .5 else .09)
        zi(T, t, z, (.55, -.36, 1.02 + .02 * math.sin(lt * 26) * (u < .3) + .35 * seg(u, .5, .65), -.6, .4), (-.38, -.26, 1.12 + .3 * seg(u, .5, .65), -1.2, .5), 1., yaw=.45 - .4 * seg(u, .55, .7), brows=.6, blink=lt - 1.1)
        for o, v in zip(PG, PV):
            g = max(0, u - .30) * 2.4
            o.location = (.45 + v[0] * g, 1.3 + v[1] * g, h(.45, 1.35) + max(.03, .77 + v[2] * g - 1.7 * g * g))
            o.rotation_euler = (v[3] * g * .5, v[3] * g * .3, v[3])
            o.scale = (.075, .002, .10) if g > 0 else (1e-4,) * 3
        cam((lerp(.85, -.45, ease(u)), lerp(-1.25, -1.0, u), lerp(1.25, 1.4, u)), (.02, 1.6, lerp(1.10, 1.18, u)), 22, roll=lerp(.06, -.07, u))
        return {}
    return anim


def s_spy(S, T):
    """Where is he? I see nobody! Burghi with binoculars, both big glasses straight at us: his eyes fill them; he sweeps left, right; Ziad's hand comes from the side and turns the glasses down."""
    h, tick = beach(8, look="lemon", k=1.3)
    b = I.burghi()
    BN = K.empty("bn", (0, 0, 0))
    PP = []
    for q in (-1, 1):
        K.prim("cylinder", "bn", A.BLACK(), BN, loc=(q * .115, .06, 0), rot=(PI / 2, 0, 0), radius=.085, depth=.26, vertices=50, bevel=.01)
        K.prim("cylinder", "bn", A.BLACK(), BN, loc=(q * .115, -.12, 0), rot=(PI / 2, 0, 0), radius=.115, depth=.12, vertices=50, bevel=.01)
        K.prim("torus", "bn", I.GOLD(), BN, loc=(q * .115, -.185, 0), rot=(PI / 2, 0, 0), major_radius=.105, minor_radius=.013, major_segments=50)
        K.prim("cylinder", "bn", A.CREAM(), BN, loc=(q * .115, -.180, 0), rot=(PI / 2, 0, 0), radius=.098, depth=.012, vertices=50)
        PP.append(K.prim("uv_sphere", "bn", A.BLACK(), BN, loc=(q * .115, -.190, 0), scale=(.050, .012, .056), segments=30, ring_count=18))
        K.prim("cylinder", "bn", K.pbr("bng", (.75, .92, .70), .02, alpha=.14, coat=1.), BN, loc=(q * .115, -.200, 0), rot=(PI / 2, 0, 0), radius=.098, depth=.006, vertices=50)
    K.prim("cube", "bn", I.OFFI(), BN, loc=(0, .02, .02), scale=(.05, .08, .03), size=2, bevel=.01)
    I.key(1.4, (0, 1, 1.2))

    def anim(t, lt, u):
        tick(t)
        s = math.sin(lt * 2.7)
        dn = ease(seg(u, .74, .92))
        bu(T, t, lt, b, .0, 1.05, .45 * s * (1 - dn), z=h(0, 1.05) + .03, look=(0, -.7 * dn), wide=.8, brow=.5, nod=.02 + .28 * dn, tilt=.06 * s, arms=(2.75, 2.75), blink=9)
        bpy.context.view_layer.update()
        H = bpy.data.objects["b_head"].matrix_world
        BN.matrix_world = H @ Matrix.Translation((0, -.42, .21 - .20 * dn)) @ Matrix.Rotation(.5 * dn, 4, "X")
        for q, o in zip((-1, 1), PP):
            o.location = (q * .115 + .030 * math.sin(lt * 5), -.190, .025 * math.sin(lt * 3.1) - .03 * dn)
            o.scale = (.050, .012, .056 * (.08 if lt % 1.9 < .1 else 1))
        cam((lerp(-.65, .45, ease(u)), lerp(-1.05, -.85, u), lerp(1.35, 1.2, u)), (.0, .95, lerp(1.14, 1.10, u)), 26, roll=lerp(.08, -.06, u))
        return {}
    return anim


def s_seed(S, T):
    """Under your foot: a small seed, it came with the sea. Near the ground: black sand like boulders, the officer's wheel as big as a mill beside the seed; it cracks open; a white root goes down, two small leaves unfold."""
    h = I.lava(look="lemon", k=1.45, seed=33, amp=.05, clear=.4, stones=160, box=(-2.5, 2.5, .3, 6))
    WH = K.empty("wh", (.85, 1.95, .62))
    K.prim("torus", "wh", A.BLACK(), WH, rot=(PI / 2, 0, .65), major_radius=.50, minor_radius=.17, major_segments=80, minor_segments=30)
    K.prim("cylinder", "wh", A.STEEL(), WH, rot=(PI / 2, 0, .65), radius=.36, depth=.12, vertices=50, bevel=.02)
    K.tube("wh", [(.0, 0, 0), (.05, .02, 1.3), (.05, .02, 2.6)], .10, A.STEEL(), WH)
    SD = seed_(.12)
    y0 = .95
    SD.location = (-.15, y0, h(-.15, y0) + .11)
    SD.rotation_euler = (0, .7, .3)
    E, lv = I.sprout((-.12, y0, h(-.12, y0) + .10), 1.5)
    RT = K.tube("rt", [(-.12, y0 - .06, .14), (-.08, y0 - .16, .06), (-.05, y0 - .18, -.05)], .020, A.CREAM(), None, [1, .8, .3])
    DW = [K.prim("uv_sphere", "dw", K.pbr("dww", (.70, .92, .72), .02, alpha=.35, coat=1.), None, loc=(-.15 + dx, y0 + dy, .27 + dz), radius=r, segments=24, ring_count=16) for dx, dy, dz, r in ((.10, -.09, -.02, .022), (-.08, -.09, -.05, .016), (.03, -.11, -.10, .012))]
    I.key(1.45, (0, 1, .4))
    K.light("AREA", (.6, 2.4, 1.2), 60, (1, .88, .50), .5, (-.1, .95, .2)).visible_glossy = False

    def anim(t, lt, u):
        k = ease(seg(u, .22, .80))
        E.scale = (2.0 * max(.02, k),) * 3
        for i, e in enumerate(lv):
            q = ease(seg(k, .1 + .10 * i, .45 + .10 * i))
            e.scale = (max(.01, q),) * 3
        E.rotation_euler = (0, .10 * math.sin(lt * 1.8), .5 * k)
        SD.rotation_euler = (0, .7 + .05 * math.sin(lt * 14) * (.2 < u < .42), .3)
        RT.scale = (1, 1, max(.01, ease(seg(u, .25, .5))))
        WH.rotation_euler.y = .03 * math.sin(lt * 2)
        cam((lerp(-.85, .10, ease(u)), lerp(-.42, -.18, u), lerp(.55, .34, u)), (lerp(.02, .02, u), 1.1, lerp(.30, .36, u)), 23, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_quiz(S, T):
    """What is your name? Where from? How many days will you stay? The green sprout sits on the desk chair under the lamp; Burghi leans over the desk with form and pen; three question marks of smoke? No: three stamps come down one after the other."""
    h, tick = beach(9, look="lemon", k=1.1)
    D_ = I.post((.0, 1.35, h(0, 1.35)), 0.)
    b = I.burghi()
    PT = V.lathe("pt", [(.07, 0), (.10, .16), (.11, .165), (.095, .165), (.0, .14)], I.VERM(), None, n=40)
    PT.location = (-.38, .85, h(-.38, .85) + .50)
    I.stool((-.38, .85, h(-.38, .85)), .95).rotation_euler.z = PI / 2
    E, lv = I.sprout((-.38, .85, h(-.38, .85) + .63), 1.35)
    PN = K.tube("pn", [(0, 0, 0), (.02, .03, .22)], .012, I.GOLD(), None, [.4, 1])
    FM = K.prim("cube", "fm", A.PAPER(), None, loc=(.02, 1.20, h(0, 1.35) + .752), rot=(0, 0, .1), scale=(.11, .15, .003), size=2)
    I.key(1.3, (0, 1.2, 1.1))
    K.light("SPOT", (.3, 1.4, 1.75), 60, (1, .80, .42), .05, (-.38, .85, .75), angle=50, blend=.5)

    def anim(t, lt, u):
        tick(t)
        s = math.sin(lt * 4.2)
        bu(T, t, lt, b, .10, 1.80, -.30, z=h(.1, 1.8) + .06, look=(-.7, -.6), wide=.5, brow=-.6, nod=.26, tilt=.10 * math.sin(lt * 2.1), arms=(1.3 + .1 * s, 1.55 + .25 * max(0, s)), blink=lt - 1.4)
        bpy.context.view_layer.update()
        PN.location = bpy.data.objects["b_hand.1"].matrix_world.translation + Vector((0, -.05, -.10))
        E.rotation_euler = (.06 * math.sin(lt * 9), .10 * math.sin(lt * 2.4), .3)
        for i, e in enumerate(lv):
            e.rotation_euler.y = .06 * math.sin(lt * 9 + i)
        cam((lerp(-1.25, .30, ease(u)), lerp(-.75, -.90, u), lerp(1.05, 1.40, u)), (-.06, 1.25, lerp(.95, .98, u)), 22, roll=lerp(-.07, .06, u))
        return {}
    return anim


def s_plant(S, T):
    """This is the sea rocket; the first plant on the island. One green star in black land: the sprout in full flower fills the foreground, dew on it; far behind her smoke; Ziad kneels? stands behind it and bows a little with his hand on his heart."""
    h = I.lava(look="sea", k=1.55, seed=35, amp=.09, clear=1.5)
    VO = I.Volcano((7.5, 30, 2.6), 1.2, 14000, 0, 300, cone=False, lit=600)
    E, lv = I.sprout((.32, .62, h(.3, .6) + .01), 2.3, None, True)
    E2, l2 = I.sprout((.62, .95, h(.6, .95)), 1.2, None, True)
    z = I.ziad((-.62, 2.2, h(-.62, 2.2) + .01), .35)
    I.key(1.5, (0, 1.4, .9))
    K.light("AREA", (1.6, 2.4, 1.8), 90, (1, .92, .55), .7, (.3, .6, .3)).visible_glossy = False

    def anim(t, lt, u):
        VO.act(lt, 1, .8, .5)
        s = math.sin(lt * 1.9)
        E.rotation_euler = (0, .07 * s, .4 + .25 * u)
        E2.rotation_euler = (0, -.08 * s, 1.4)
        k = ease(seg(u, .10, .8))
        for i, e in enumerate(lv):
            e.scale = (lerp(.75, 1.06, k),) * 3
        zi(T, t, z, (.44, -.30, 1.10 + .05 * s, -1.2, .8), (.02, -.24, 1.24 + .01 * s, .3, .2), ease(seg(u, .05, .25)), yaw=.30, pitch=.16, brows=.3, blink=lt - 1.2, tilt=.05)
        cam((lerp(.95, -.25, ease(u)), lerp(-.95, -.65, u), lerp(.52, .72, u)), (lerp(.05, .02, u), 1.6, lerp(.78, .86, u)), 22, roll=lerp(.05, -.05, u))
        return {}
    return anim


def s_citizen(S, T):
    """Welcome, Rashad! You are my first citizen! Burghi puts a tiny officer's cap on the plant, hangs a medal on a leaf, shakes a leaf like a hand; confetti out of punched paper."""
    h, tick = beach(10, look="lemon", k=1.35)
    RK = M.chunk(None, .42, 4, I.LAVA(), .7, 5)
    RK.location = (-.36, .95, .15)
    E, lv = I.sprout((-.36, .92, .44), 1.75)
    CP = I.officer(None, .42)
    MD = K.prim("cylinder", "md", I.GOLD(), None, rot=(PI / 2, 0, 0), radius=.045, depth=.014, vertices=40, bevel=.004)
    b = I.burghi()
    CF = W.Dots(800, (.92, .66, .16), .4, "cf")
    CG = W.Dots(500, (.72, .09, .02), .2, "cg")
    d = np.random.default_rng(3).random((800, 5))
    I.key(1.4, (0, 1, 1.1))

    def anim(t, lt, u):
        tick(t)
        s = math.sin(lt * 8) * seg(u, .35, .45)
        k = ease(seg(u, .05, .28))
        bu(T, t, lt, b, .28, 1.30, -.55, z=h(.3, 1.3) + .03, look=(-.7, -.4), wide=.5, brow=.3, nod=.16, tilt=.08 * math.sin(lt * 3), arms=(1.8 + .3 * math.sin(lt * 5), 1.45 + .10 * s), blink=lt - 1.3)
        E.rotation_euler = (0, .06 * s, .3)
        CP.location, CP.rotation_euler = (-.36 + .02 * s, .90, lerp(1.25, .775, k)), (-.1, .18 + .06 * s, 0)
        MD.location = (-.30 + .02 * s, .74, .62)
        MD.scale = (max(.01, seg(u, .30, .36)),) * 3
        for C_, n in ((CF, 800), (CG, 500)):
            q = d[:n]
            g = np.clip((u - .30) * 1.8 - .4 * q[:, 0], 0, 1.2)
            C_.set(np.column_stack([-.1 + (q[:, 1] - .5) * (1 + 1.8 * g), 1.0 + (q[:, 2] - .5) * 1.4, 1.5 + (.7 + .5 * q[:, 3]) * g * 1.3 - 1.7 * g * g]), (.006 + .008 * q[:, 4]) * (g > 0) + 1e-5)
        cam((lerp(-1.05, .40, ease(u)), lerp(-1.0, -.72, u), lerp(1.15, 1.0, u)), (-.04, 1.1, lerp(.90, .88, u)), 24, roll=lerp(-.06, .06, u))
        return {}
    return anim


def s_bombs(S, T):
    """It grew here while the volcano had not calmed down yet! The volcano roars and throws glowing bombs; they hit left and right; the plant in front, small cap on, quite calm; Ziad dances between the hits with a frying pan over his head."""
    h = I.lava(look="fire", k=2.0, seed=37, amp=.10, clear=1.8)
    VO = I.Volcano((1.5, 19, 1.2), 1.5, 16000, 0, 900, cone=False, lit=2000)
    E, lv = I.sprout((.42, .66, h(.4, .66) + .01), 1.9, None, True)
    CP = I.officer(None, .42)
    z = I.ziad((-.55, 2.0, h(-.55, 2.0) + .01), .1)
    PA = K.empty("pa", (0, 0, 0))
    V.lathe("pa", [(0, 0), (.24, .0), (.30, .06), (.31, .06), (.25, -.02), (0, -.02)], A.STEEL(), PA, n=60).rotation_euler.x = PI
    K.tube("pa", [(.28, 0, -.03), (.42, 0, -.02), (.66, 0, 0)], .022, A.BLACK(), PA)
    q = random.Random(7)
    BM = [(M.chunk(None, q.uniform(.08, .16), i, I.HOT(), .7, 3), q.uniform(-2.2, 2.2), q.uniform(1.6, 6), i / 9) for i in range(9)]
    BM = [(o, (-1.6 if abs(x) < .9 and y < 3 else x), y, p) for o, x, y, p in BM]
    DS = W.Dots(1800, (.10, .08, .055), .0, "ds")
    d = np.random.default_rng(3).random((1800, 5))
    K.light("AREA", (-1.5, -1, 3), 130, (.72, 1, .82), 1.5, (0, 1.6, .9)).visible_glossy = False

    def anim(t, lt, u):
        VO.act(lt, 1, 1.1, 1.2)
        P, Z = [], []
        for i, (o, x, y, p) in enumerate(BM):
            g = (lt * .62 + p) % 1
            f = min(1, g / .55)
            o.location = (lerp(1.5, x, f), lerp(14, y, f), h(x, y) + .06 + 7.5 * f * (1 - f) + 2.2 * (1 - f))
            o.rotation_euler = (8 * f, 5 * f, i)
            a = d[i * 200:(i + 1) * 200]
            r = np.clip((g - .55) * 2.6, 0, 1)
            P.append(np.column_stack([x + 1.0 * r * (a[:, 0] - .5) * 2, y + .8 * r * (a[:, 1] - .5) * 2, h(x, y) + 1.5 * r * a[:, 2] - 1.4 * r * r * a[:, 2]]))
            Z.append((.008 + .030 * a[:, 3]) * (0 < r < 1) + 1e-5)
        DS.set(np.concatenate(P), np.concatenate(Z))
        s = math.sin(lt * 6)
        z.location.x = -.55 + .12 * math.sin(lt * 3)
        zi(T, t, z, (.20, -.10, 1.90 + .02 * s, -2.2, .2), (-.44, -.24, 1.24 + .10 * s, -1.2, .5), 1., yaw=.25 * math.sin(lt * 3), brows=.9, blink=9, tilt=.08 * s)
        PA.location = z.matrix_basis @ Vector((-.02, 0, 1.96 + .02 * s))
        PA.rotation_euler = (0, .08 * s, .3)
        w = math.sin(lt * 1.8)
        E.rotation_euler = (0, .05 * w, .4)
        CP.location, CP.rotation_euler = (.42 + .02 * w, .64, h(.4, .66) + .425), (-.1, .10 + .05 * w, .1)
        j = .012 * math.sin(lt * 40)
        cam((lerp(.95, -.30, ease(u)) + j, lerp(-1.05, -.80, u), lerp(.58, .85, u) + j), (lerp(.02, .0, u), 2, lerp(1.00, 1.08, u)), 21, roll=lerp(.07, -.06, u) + .4 * j)
        return {}
    return anim


def s_under(S, T):
    """He is braver than me! Don't tell anybody. Burghi under his desk, cap pulled down, a finger in front of the mouth; outside it rains small stones; he looks left and right."""
    h = I.lava(look="fire", k=1.9, seed=38, amp=.07, clear=1.8)
    VO = I.Volcano((-5, 24, 1.5), 1.4, 12000, 0, 600, cone=False, lit=1200)
    E = K.empty("tb", (0, 1.35, h(0, 1.3)))
    K.prim("cube", "tb", A.WOOD(), E, loc=(0, 0, 1.52), scale=(.95, .55, .035), size=2, bevel=.015)
    for x in (-.86, .86):
        for y in (-.44, .44):
            K.prim("cube", "tb", A.WOOD(), E, loc=(x, y, .75), scale=(.045, .045, .75), size=2, bevel=.01)
    b = I.burghi()
    q = random.Random(7)
    ST = [(M.chunk(None, q.uniform(.03, .085), i, I.LAVA(), .7, 3), q.uniform(-2.0, 2.0), q.uniform(.5, 4), q.uniform(0, 1)) for i in range(46)]
    K.light("AREA", (-1.0, -.9, 1.5), 60, (1, .86, .58), 1.0, (0, 1.2, 1)).visible_glossy = False
    K.light("POINT", (1.8, 2.6, 1.3), 60, (1, .34, .06), .3)

    def anim(t, lt, u):
        VO.act(lt, 1, 1., 1.1)
        s = math.sin(lt * 1.9)
        for i, (o, x, y, p) in enumerate(ST):
            g = (lt * .8 + p) % 1
            on = abs(x) < .95 and .8 < y < 1.9
            fl = h(0, 1.3) + 1.58 if on else h(x, y) + .02
            f = min(1, g / .6)
            r = max(0, g - .6) / .4
            o.location = (x + .35 * r * (1 if x > 0 else -1), y - .1 * r, fl + 3.2 * (1 - f * f) + .5 * math.sin(PI * r) * (r > 0))
            o.rotation_euler = (9 * g, 7 * g, i)
        bu(T, t, lt, b, .02, 1.28, .35 * s, z=h(0, 1.3) + .02 + .012 * math.sin(lt * 21), look=(.9 * s, -.05), wide=.8, brow=.8, nod=.05, tilt=.05 * s, arms=(1.0, 2.02), blink=lt - 1.7)
        cam((lerp(-.80, .45, ease(u)), lerp(-1.15, -.85, u), lerp(.80, .98, u)), (.0, 1.3, lerp(.92, .96, u)), 24, roll=lerp(-.06, .05, u))
        return {}
    return anim
