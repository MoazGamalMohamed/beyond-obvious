"""FILM 21, scene 12: thirty six oat flakes.

Lines: (the countdown clock; a wet drum) 0 Z and now the real work: this dish is the land of Japan | 1 B it is seventeen centimetres wide! Where do I put the train? | 2 Z every oat flake is a city. Thirty six cities round Tokyo | 3 B and the mountains? And the sea? | 4 Z we light them with a strong light, for he does not like the light | 5 B put the engineer in Tokyo! Begin! |
6 Z five hours... eight hours... he spreads everywhere! | 7 B no! No! This is not a railway! This is a stain! | 8 Z eleven... sixteen... | 9 B he has eaten the whole of Japan! I am fired! | 10 Z do not close your eyes now. Here begins the secret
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
SOURCES = [(2, 2, "Science 2010"), (4, 4, "Science 2010"), (6, 6, "Science 2010")]


def shots(T):
    w, e = T.w, T.we
    return [dict(t0=0, f=live(s_dish)), dict(t0=w(1) - .3, f=live(s_tiny)), dict(t0=w(2) - .3, f=live(s_flakes)), dict(t0=w(3) - .3, f=live(s_gear)), dict(t0=w(4) - .3, f=live(s_light)), dict(t0=w(5) - .3, f=live(s_begin)),
            dict(t0=w(6) - .3, f=live(s_spread)), dict(t0=w(7) - .3, f=live(s_stain)), dict(t0=w(8) - .3, f=live(s_over)), dict(t0=w(9) - .3, f=live(s_fired)), dict(t0=w(10) - .3, f=live(s_secret))]


def beamcone(p, q, r0=.10, r1=1.2, m=None):
    """A visible cone of light from p down to q."""
    p, q = Vector(p), Vector(q)
    d = q - p
    o = K.prim("cone", "bc", m or K.pbr("y_bcn", (1, .92, .70), 1., alpha=.035, emit=(1, .88, .60), es=.45), None, radius1=r1, radius2=r0, depth=d.length, vertices=70)
    o.location = (p + q) / 2
    o.rotation_euler = (-d).to_track_quat("Z", "Y").to_euler()
    return o


def s_dish(S, T):
    """And now the real work. The office at night, the countdown shows twenty six; Ziad lowers a black piece of land into the glowing dish; Burghi rolls up his... holds the lamp; the camera sinks over the rim until the coast is a coast."""
    O = Y.office(.8, map_=False, window=True, clock=(26,), tgt=(0, .4, 1.1))
    s = .40
    D_ = Y.Tokyo((0, .34, .845), s, oats=False, film=False)
    LD = K.empty("ld", (0, 0, 0), D_.E)
    D_.land.parent = LD
    for o in D_.edge:
        o.parent = LD
    z = Y.ziad((0, 0, 0), 0)
    b = Y.burghi()
    K.light("POINT", (.1, .1, 1.75), 26, (1, .80, .50), .12)

    def anim(t, lt, u):
        O["clock"].set(26)
        k = ease(seg(u, .34, .60))
        LD.location.z = lerp(.42, 0, k)
        LD.rotation_euler = (.12 * (1 - k), .08 * math.sin(lt * 3) * (1 - k), 0)
        z.location, z.rotation_euler = (.02, 1.04, 0), (0, 0, 0)
        g = math.sin(lt * 3)
        up = lerp(1.24, .96, k) + .2 * ease(seg(u, .66, .80))
        zi(T, t, z, (.40, -.54 + .10 * seg(u, .66, .8), up, .1, .8), (-.40, -.54 + .10 * seg(u, .66, .8), up, .1, .8), 1, yaw=.05 * g, pitch=.28, brows=.6, blink=lt - 2.2)
        bu(T, t, lt, b, -1.10, 1.05, .55, z=.24, look=(.6, -.5), wide=.7, brow=.6, tilt=.08 * g, arms=(.7, 1.5), blink=lt - 3.)
        q = ease(seg(u, .10, .98))
        cam((lerp(1.5, .10, q), lerp(-1.9, -.55, q), lerp(1.75, 1.72, q)), (lerp(-.15, .02, q), lerp(.9, .42, q), lerp(1.30, .86, q)), lerp(23, 27, q), roll=lerp(.07, -.05, u))
        return {}
    return anim


def s_tiny(S, T):
    """Seventeen centimetres! Where do I put the train? Burghi with a toy train as big as his arm: he sets it down on the dish, it hangs over both edges, tips, falls; a brass ruler lies across."""
    Y.office(.9, map_=True, window=False, clock=None, tgt=(0, .4, 1.1))
    s = .27
    D_ = Y.Tokyo((0, .30, .835), s, oats=False, film=False)
    b = Y.burghi()
    TR = Y.Train((0, 0, 0), .155, 2, None, 0)
    RL = K.empty("ru", (0, -.10, .812))
    K.prim("cube", "ru", Y.GOLD(), RL, scale=(.46, .035, .004), size=2, bevel=.002)
    for i in range(18):
        K.prim("cube", "ru", Y.INK(), RL, loc=(-.45 + .0529 * i, .012 if i % 5 else .004, .0048), scale=(.0016, .014 if i % 5 else .024, .0004), size=2)

    def anim(t, lt, u):
        k = ease(seg(u, .06, .34))
        f = seg(u, .52, .80)
        g = math.sin(lt * 4)
        x, zz = lerp(-.62, -.42, k), lerp(1.36, .885, k)
        TR.E.location = (x + .55 * f, .30, zz - .25 * f * f * (f > .5))
        TR.E.rotation_euler = (0 if f <= 0 else -.55 * f, 0, -PI / 2)
        bu(T, t, lt, b, lerp(-.30, -.05, k), 1.18, -.05, z=.28, look=(.2 * g, -.75), wide=.9, brow=lerp(.4, -.6, seg(u, .3, .4)), nod=.12, tilt=.09 * g, arms=(lerp(1.5, 1.1, k), lerp(1.0, 1.9, seg(u, .4, .5))), shake=.4 * (u > .5), blink=lt - 1.5)
        cam((lerp(-.9, .55, ease(u)), lerp(-1.35, -1.05, u), lerp(1.55, 1.4, u)), (0, .65, lerp(1.10, 1.12, u)), 25, roll=lerp(-.07, .06, u))
        return {}
    return anim


def s_flakes(S, T):
    """Every oat flake is a city. Thirty six cities round Tokyo. On the black plain it rains flakes as big as houses: they come down one after the other, each on its place, in each amber windows light up; Ziad walks among them, shades his eyes; the camera climbs until all thirty six lie there."""
    A.air("plain", 1.2)
    sp = (.10, .28)
    D_ = Y.Tokyo(Y.spot(sp, 9.), 9.)
    LP = Y.Lamps(D_, r=.0038)
    z = Y.ziad((.0, .35, 0), 0)
    A.key(1.4, (0, .4, .9))
    p0 = [o.location.copy() for o in D_.O]
    r0 = [o.rotation_euler.copy() for o in D_.O]
    q = random.Random(5)
    od = sorted(range(36), key=lambda i: (p0[i].xy - Vector((sp[0] * 9, sp[1] * 9))).length + q.uniform(0, 3) if i else 0)
    G_ = np.repeat(np.arange(36), 9)

    def anim(t, lt, u):
        dn = np.zeros(36)
        for j, i in enumerate(od):
            t0 = .04 + .72 * (j / 35) ** .8
            f = seg(u, t0, t0 + .10)
            o = D_.O[i]
            bn = .35 * abs(math.sin(PI * seg(u, t0 + .10, t0 + .15)))
            o.location = p0[i] + Vector((0, 0, 9 * (1 - f * f) + bn))
            o.rotation_euler = (r0[i].x + 3 * (1 - f), r0[i].y, r0[i].z + 2 * (1 - f))
            o.hide_render = u < t0
            dn[i] = seg(u, t0 + .13, t0 + .20)
        LP.D.set(LP.P, LP.r * dn[G_] + 1e-6)
        D_.web.set(D_.radii(0, t))
        D_.F.o.hide_render = True
        g = math.sin(lt * 2.4)
        z.rotation_euler = (0, 0, .3 * math.sin(lt * .7))
        zi(T, t, z, (.36, -.30, 1.10 + .04 * g, .0, .0), (-.10, -.26, 1.66, -1.2, -.6), 1, yaw=.4 * math.sin(lt * .9), pitch=-.12, brows=.7, blink=lt - 2.4)
        k = ease(seg(u, .30, 1.))
        cam((lerp(-.9, .4, k), lerp(-2.4, -7.6, k), lerp(.80, 15.5, k)), (lerp(.05, -.4, k), lerp(.5, -1.4, k), lerp(1.0, 0, k)), lerp(23, 27, k), roll=lerp(-.06, .08, u))
        return {}
    return anim


def s_gear(S, T):
    """And the mountains? And the sea? Burghi stands ready on the black coast: climbing rope over one shoulder, a swimming ring round his belly, a snorkel at the cap."""
    A.air("plain", 1.2)
    D_ = Y.Tokyo(Y.spot((.42, -.12), 11.), 11.)
    b = Y.burghi()
    BO = bpy.data.objects["b_body"]
    RG = K.empty("rg", (0, 0, 0))
    K.prim("torus", "rg", Y.SAFF(), RG, major_radius=.34, minor_radius=.085, major_segments=80, minor_segments=30)
    for i in range(6):
        a = i * PI / 3
        K.prim("torus", "rg", A.CREAM(), RG, loc=(.34 * math.cos(a), .34 * math.sin(a), 0), rot=(PI / 2, 0, a), major_radius=.087, minor_radius=.012, major_segments=40)
    HD = bpy.data.objects["b_head"]
    K.tube("sn", [(.10, -.33, .06), (.26, -.30, .03), (.36, -.16, .14), (.37, -.10, .40), (.35, -.06, .62)], .028, Y.RUST(), HD)
    RP = [K.prim("torus", "rp", mat("y_rp", (.50, .34, .12), .9, bump=1., bscale=60), None, major_radius=.27, minor_radius=.020, major_segments=60) for _ in range(4)]
    A.key(1.4, (0, .3, 1.))

    def anim(t, lt, u):
        D_.set(0, t)
        s = math.sin(lt * 6)
        k = seg(u, .45, .55)
        bu(T, t, lt, b, .0, .35, lerp(.35, -.35, ease(k)) + .08 * s, z=.02 + .05 * abs(s), look=(lerp(.7, -.7, k), .1), wide=.8, brow=.9, tilt=.10 * s, arms=(lerp(.8, 1.9, k), lerp(1.9, .8, k)), blink=lt - 1.2)
        bpy.context.view_layer.update()
        c = BO.matrix_world.translation
        RG.location, RG.rotation_euler = c + Vector((0, 0, -.14)), (.12 * s, .10 * s, lt)
        for i, o in enumerate(RP):
            o.location = c + Vector((.02 + .012 * i, -.02 - .02 * i, .06 + .01 * i))
            o.rotation_euler = (PI / 2 - .25 + .02 * i, .75 + .05 * i, .2)
        cam((lerp(1.0, -.7, ease(u)), lerp(-1.9, -1.6, u), lerp(.75, 1.2, u)), (.03, .4, lerp(.80, .86, u)), 23, roll=lerp(-.06, .07, u))
        return {}
    return anim


def s_light(S, T):
    """We light them with a strong light. Ziad pulls a brass lever: tock, tock, tock: great beams come down out of the dark onto the mountains and the sea; a yellow finger feels into one, jumps back into the shade."""
    A.air("plain", .9)
    D_ = Y.Tokyo(Y.spot((.38, .02), 11.), 11.)
    z = Y.ziad((0, 0, 0), 0)
    LV = K.empty("lv", (.62, .42, .55))
    K.prim("cube", "lv", Y.GREEN(), None, loc=(.62, .45, .28), scale=(.12, .12, .28), size=2, bevel=.03)
    K.prim("cylinder", "lv", Y.GOLD(), LV, loc=(0, 0, .22), radius=.016, depth=.44, vertices=24)
    K.prim("uv_sphere", "lv", Y.RUST(), LV, loc=(0, 0, .46), radius=.045, segments=30, ring_count=18)
    B = Y.Blob((-1.05, .10, 0), None, True, 5, 2)
    BM = []
    for i, (x, y, r) in enumerate(((-.05 - .30, -.55, .42), (1.7, 2.2, .95), (-2.1, 2.9, .9), (3.0, 4.6, 1.2), (-.2, 5.4, 1.2))):
        o = beamcone((x + .8 * (-1) ** i, y + 2.0, 7.0), (x, y, .0), .12, r)
        l = K.light("SPOT", (x + .8 * (-1) ** i, y + 2.0, 7.0), 0, (1, .90, .66), .1)
        l.data.spot_size = 2 * math.atan(r / 7.2) * 1.05
        l.data.spot_blend = .12
        l.rotation_euler = (Vector((x, y, 0)) - l.location).to_track_quat("-Z", "Y").to_euler()
        BM.append((o, l))
    A.key(1.25, (0, .3, 1.))

    def anim(t, lt, u):
        D_.set(2.0, t)
        n = sum(u > a for a in (.18, .26, .34, .42, .50))
        for i, (o, l) in enumerate(BM):
            o.hide_render = i >= n
            l.data.energy = 2600 if i < n else 0
        k = ease(seg(u, .12, .30))
        LV.rotation_euler = (0, lerp(-.6, .6, k), 0)
        g = math.sin(lt * 2.4)
        hd = LV.location + Vector((math.sin(LV.rotation_euler.y) * .46, 0, math.cos(LV.rotation_euler.y) * .46))
        z.location, z.rotation_euler = (.40, .95, 0), (0, 0, -.05)
        i_ = Matrix.Rotation(.05, 4, "Z") @ Matrix.Translation((-.40, -.95, 0))
        p = i_ @ hd
        zi(T, t, z, (p.x, p.y + .03, p.z, .1, 1.), (lerp(-.26, -.42, k), lerp(-.24, -.34, k), 1.06 + .03 * g, .3, .1), 1, yaw=lerp(.2, -.35, seg(u, .4, .55)), pitch=.10, brows=.6, blink=lt - 2.6)
        r = ease(seg(u, .55, .70))
        j = ease(seg(u, .72, .76))
        B.E.location.x = -1.05 + .18 * r - .22 * j
        B.set(t, .23, .32 + .06 * j, (.05 * r - .10 * j, 0), ((-.24, -.08, lerp(.24, .48, j)), (lerp(lerp(.22, .46, r), -.02, j), lerp(-.10, -.38, r) + .2 * j, lerp(lerp(.30, .16, r), .56, j))), .14, pw=3.)
        cam((lerp(1.0, -.75, ease(u)), lerp(-2.4, -2.0, u), lerp(1.3, 1.05, u)), (lerp(.30, -.30, ease(u)), .45, lerp(1.0, .72, u)), 22, roll=lerp(-.06, .06, u))
        return {}
    return anim


def s_begin(S, T):
    """Put the engineer in Tokyo! Begin! A small crane lowers the drop on a hook over the greatest flake; Burghi with a whistle and a flag; he lets the flag fall, the drop lands: smack."""
    A.air("plain", 1.2)
    D_ = Y.Tokyo(Y.spot((.0, -.04), 11.), 11.)
    c = D_.at(0)
    B = Y.Blob((c.x, c.y, 1.4), None, True, 5, 2)
    HK = K.tube("hk", [(0, 0, 0)] * 3, .010, Y.STEEL())
    HR = K.tube("hk", [(0, 0, .16), (0, 0, .08), (.045, 0, .03), (.0, 0, -.02), (-.045, 0, .02)], .014, Y.GOLD())
    Y.boxes("cr", [(c.x + .9, c.y + .9, 1.3, .07, .07, 1.3), (c.x + .25, c.y + .45, 2.62, .05, .05, .05)], Y.GREEN(), None, 0, 1, .01)
    K.tube("cr", [(c.x + .9, c.y + .9, 2.55), (c.x + .45, c.y + .45, 2.75), (c.x, c.y, 2.70)], .045, Y.GREEN())
    b = Y.burghi()
    FL = K.empty("fl", (0, 0, 0))
    K.prim("cylinder", "fl", Y.WALN(), FL, loc=(0, 0, .20), radius=.012, depth=.60, vertices=20)
    v = [(.34 * i / 10, .03 * math.sin(i * .8), .25 + .22 * j / 5) for i in range(11) for j in range(6)]
    FG = K.mesh("fl", v, [(i * 6 + j, (i + 1) * 6 + j, (i + 1) * 6 + j + 1, i * 6 + j + 1) for i in range(10) for j in range(5)], Y.SAFF(), FL)
    FG.modifiers.new("s", "SOLIDIFY").thickness = .006
    A.key(1.4, (0, .3, 1.))

    def anim(t, lt, u):
        D_.set(.2, t)
        k = seg(u, .60, .70) ** 2
        zz = lerp(lerp(1.55, 1.10, ease(seg(u, 0, .55))), .10, k)
        g = math.sin(lt * 5)
        ld = seg(u, .70, .80)
        sq = math.sin(PI * ld)
        B.E.location = (c.x + .03 * g * (1 - k), c.y, zz)
        B.set(t, .24 + .08 * sq, .36 - .14 * sq, (.03 * g * (1 - k), 0), ((-.25, -.06, .20 + .20 * k), (.25, -.06, .20 + .20 * k)), .12, pw=3.)
        hz = zz + .40 if k <= 0 else 1.5 + .3 * seg(u, .6, .8)
        HR.location = (c.x + .03 * g * (1 - k), c.y, hz)
        A.pts(HK, [(c.x, c.y, 2.70), (c.x, c.y, (2.7 + hz) / 2), (c.x + .03 * g * (1 - k), c.y, hz + .15)])
        f = ease(seg(u, .50, .60))
        bu(T, t, lt, b, c.x - .80, c.y + .15, .45, z=.05 + .03 * abs(g), look=(.6, lerp(.2, -.4, k)), wide=.5, brow=lerp(-.8, .8, k), tilt=.06 * g, arms=(.8, lerp(2.3, 1.1, f)), blink=lt - 1.4)
        bpy.context.view_layer.update()
        FL.location = bpy.data.objects["b_hand.1"].matrix_world.translation + Vector((0, -.03, 0))
        FL.rotation_euler = (0, lerp(-.2, 1.2, f), 0)
        cam((c.x + lerp(1.1, -.3, ease(u)), c.y - lerp(2.4, 2.0, u), lerp(1.35, .85, u)), (c.x - .28, c.y + .1, lerp(1.10, .82, u)), 23, roll=lerp(.07, -.06, u))
        return {}
    return anim


class Sky_:
    """A lamp that circles over the dish: its shadows run like the hours."""

    def __init__(self, w=420):
        self.l = K.light("SPOT", (0, 0, 6), w, (1, .76, .44), .25)
        self.l.data.spot_size = 1.5
        self.l.visible_glossy = False

    def set(self, k, tgt=(0, .5, 0), r=5.):
        a = k * 2 * PI
        self.l.location = (r * math.cos(a), r * math.sin(a) * .6 + 1, 3.6)
        self.l.rotation_euler = (Vector(tgt) - self.l.location).to_track_quat("-Z", "Y").to_euler()


def s_spread(S, T):
    """Five hours, eight hours: he spreads everywhere! From high above: a golden fan runs out over the black land, swallows flake after flake, amber windows wake behind it; the shadows turn like clock hands; the counter shows five, then eight."""
    A.air("plain", 1.)
    D_ = Y.Tokyo((0, 0, 0), 8.)
    LP = Y.Lamps(D_, r=.0038)
    CK = Y.Clock((0, 0, 0), 1.0, (3, 4, 5, 6, 7, 8, 9))
    CK.E.scale = (2.8,) * 3
    LL = Sky_(5200)
    LL.l.data.spot_size = 2.2
    A.key(1.2, (0, 0, 0))

    def anim(t, lt, u):
        h = float(np.interp(u, [0, .22, .40, .62, .80, 1], [2.6, 5., 5.5, 8., 8.6, 10.2]))
        D_.set(h, t)
        LP.on(h, t)
        CK.set(int(h + 1e-6) if int(h) <= 9 else 9)
        LL.set(u * 1.6 + .1, (0, 0, 0), 9.)
        LL.l.location.z = 8.
        k = ease(u)
        a = lerp(-.22, .16, k)
        cp = Vector((13.5 * math.sin(a), -13.5 * math.cos(a) + .5, lerp(12.0, 14.5, k)))
        cam(tuple(cp), (0, .9, 0), 26, roll=lerp(-.08, .06, u))
        CK.E.location = (4.0 * math.cos(a) + 1.2, 8.6, 1.9)
        CK.E.rotation_euler = (-.45, 0, a)
        return {}
    return anim


def s_stain(S, T):
    """No! No! This is not a railway! This is a stain! Burghi pushes with a mop against the shining front; it flows round the mop, round him, through his legs; he hops onto a flake."""
    A.air("plain", 1.2)
    D_ = Y.Tokyo(Y.spot((-.22, .18), 11.), 11.)
    b = Y.burghi()
    MP = K.empty("mp", (0, 0, 0))
    K.prim("cylinder", "mp", Y.WALN(), MP, loc=(0, 0, .62), radius=.016, depth=1.25, vertices=20)
    q = random.Random(3)
    for i in range(40):
        a, r = q.uniform(0, 6.28), q.uniform(.08, .20)
        K.tube("mp", [(0, 0, .06), (r * .6 * math.cos(a), r * .6 * math.sin(a), .05), (r * math.cos(a), r * math.sin(a), .012)], .016, A.CREAM(), MP, [1, 1, .6])
    h0 = Y.hour((-.22, .18))
    A.key(1.45, (0, .3, .9))

    def anim(t, lt, u):
        D_.set(h0 + lerp(-.75, .55, u), t)
        s = math.sin(lt * 8)
        k = ease(seg(u, .60, .70))
        bu(T, t, lt, b, .06 * s, .38, .25 * s, z=.05 + .28 * k + .04 * abs(s), look=(.3 * s, -.6), wide=1, brow=-1 + 1.8 * k, nod=.10 * (1 - k), tilt=.08 * s, arms=(1.5 + .5 * k, 1.35 + .7 * k), shake=.6, blink=9)
        bpy.context.view_layer.update()
        h = bpy.data.objects["b_hand.1"].matrix_world.translation
        MP.location = (.20 + .16 * s, -.18, .03 + .3 * k)
        d = h - MP.location
        MP.rotation_euler = d.to_track_quat("Z", "Y").to_euler()
        cam((lerp(-1.0, .7, ease(u)), lerp(-2.2, -1.8, u), lerp(.55, 1.15, u)), (.05, .2, lerp(.72, .82, u)), 23, roll=lerp(-.09, .07, u))
        return {}
    return anim


def s_over(S, T):
    """Eleven... sixteen... Ziad sits with dangling legs on a flake above the yellow ground and holds up a lantern moon on a rod: it goes over the sky like an hour; round him the land is gold up to the horizon."""
    A.air("plain", 1.2)
    D_ = Y.Tokyo(Y.spot((-.18, .52), 11.), 11.)
    LP = Y.Lamps(D_)
    z = Y.ziad((0, 0, 0), 0)
    CK = Y.Clock((1.25, 1.5, .75), .85, (10, 11, 12, 13, 14, 15, 16))
    MN = K.prim("uv_sphere", "mn", Y.AMB(), None, radius=.17, segments=40, ring_count=24)
    LL = K.light("POINT", (0, 0, 0), 60, (1, .76, .42), .15)
    A.key(1.3, (0, .4, 1.))

    def anim(t, lt, u):
        h = float(np.interp(u, [0, .30, .45, .85, 1], [9.6, 11.1, 11.4, 16., 16.4]))
        D_.set(h, t)
        LP.on(h, t)
        CK.set(max(10, min(16, int(h + 1e-6))))
        a = lerp(-1.15, 1.15, ease(u))
        MN.location = (1.75 * math.sin(a), 1.2, 1.0 + 1.35 * math.cos(a))
        LL.location = MN.location + Vector((0, -.3, 0))
        g = math.sin(lt * 2)
        z.location, z.rotation_euler = (-.10, .55, 0), (0, 0, .1 * math.sin(a))
        zi(T, t, z, (.34 + .10 * math.sin(a), -.24, 1.36 + .10 * math.cos(a), -.9, .3), (-.30, -.26, 1.04 + .03 * g, .2, .2), 1, yaw=.5 * a, pitch=-.15, brows=.7, blink=lt - 1.5)
        cam((lerp(-1.0, .5, ease(u)), lerp(-2.7, -2.3, u), lerp(.85, 1.35, u)), (.18, .6, lerp(1.10, 1.04, u)), 23, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_fired(S, T):
    """He has eaten the whole of Japan! I am fired! Burghi with a cardboard box under his arm: a cactus, a mug, a small framed picture of himself; round him nothing but yellow; he sinks to the axle."""
    A.air("plain", 1.2)
    D_ = Y.Tokyo(Y.spot((.05, .22), 11.), 11.)
    b = Y.burghi()
    BX = K.empty("bx", (0, 0, 0))
    m = mat("y_card", (.42, .27, .12), .9, bump=.3, bscale=30)
    Y.boxes("bx", [(0, 0, -.12, .26, .17, .008), (0, -.17, 0, .26, .006, .13), (0, .17, 0, .26, .006, .13), (-.26, 0, 0, .006, .17, .13), (.26, 0, 0, .006, .17, .13)], m, BX, 0, 1, .003)
    K.prim("cylinder", "bx", Y.RUST(), BX, loc=(-.13, 0, .08), radius=.06, depth=.10, vertices=40)
    K.prim("uv_sphere", "bx", Y.GREEN(), BX, loc=(-.13, 0, .23), scale=(.050, .050, .12), segments=30, ring_count=20)
    K.prim("uv_sphere", "bx", Y.GREEN(), BX, loc=(-.075, 0, .24), scale=(.022, .022, .05), segments=20, ring_count=14)
    V.lathe("bx", [(0, 0), (.05, 0), (.052, .11), (.046, .11), (.044, .01), (0, .01)], A.CREAM(), BX, n=50).location = (.02, .02, .08)
    K.prim("cube", "bx", Y.GOLD(), BX, loc=(.16, 0, .19), rot=(-.15, 0, 0), scale=(.075, .008, .095), size=2, bevel=.006)
    K.prim("cube", "bx", mat("y_bb", (.012, .052, .036), .85), BX, loc=(.16, -.010, .19), rot=(-.15, 0, 0), scale=(.060, .004, .080), size=2)
    K.prim("uv_sphere", "bx", Y.SAFF(), BX, loc=(.16, -.016, .19), scale=(.038, .004, .045), segments=26, ring_count=16)
    A.key(1.45, (0, .3, .9))

    def anim(t, lt, u):
        D_.set(12.9, t)
        s = math.sin(lt * 3)
        q = math.sin(lt * 21) * .012 * (u > .5)
        bu(T, t, lt, b, q, .40, .15 * s, z=.05 - .10 * ease(seg(u, .2, .9)), look=(.3 * s, lerp(-.5, .35, seg(u, .45, .6))), wide=.7, brow=1, tilt=.14 + .04 * s, nod=lerp(.12, -.10, seg(u, .45, .6)), arms=(1.25, 1.25), blink=lt - 1.)
        bpy.context.view_layer.update()
        c = (bpy.data.objects["b_hand.1"].matrix_world.translation + bpy.data.objects["b_hand.-1"].matrix_world.translation) / 2
        BX.location, BX.rotation_euler = c + Vector((0, -.12, .0)), (.04 * s, .05 * s, .15 * s)
        cam((lerp(.9, -.5, ease(u)), lerp(-1.9, -2.6, u), lerp(1.15, 1.75, u)), (0, .4, lerp(.90, .78, u)), 23, roll=lerp(.07, -.06, u))
        return {}
    return anim


def s_secret(S, T):
    """Do not close your eyes now. Here begins the secret. Burghi holds his cap over his face; Ziad lifts it off with two fingers and points down: at their feet the first hole tears open in the yellow, then another."""
    A.air("plain", 1.2)
    D_ = Y.Tokyo(Y.spot((.12, .10), 11.), 11.)
    LP = Y.Lamps(D_)
    b = Y.burghi()
    z = Y.ziad((0, 0, 0), 0)
    HT = bpy.data.objects["phat"]
    h0, r0 = HT.location.copy(), HT.rotation_euler.copy()
    A.key(1.4, (0, .4, .9))

    def anim(t, lt, u):
        h = lerp(13., 17.6, ease(seg(u, .40, 1.)))
        D_.set(h, t)
        LP.on(h, t)
        k = ease(seg(u, .26, .42))
        s = math.sin(lt * 3)
        HT.location = h0 + Vector((0, -.26, -.30)) * (1 - k)
        HT.rotation_euler = (r0.x + 1.25 * (1 - k), r0.y, r0.z)
        bu(T, t, lt, b, -.42, .45, lerp(.25, .1, k), z=.04, look=(.2, lerp(0, -.8, k)), wide=lerp(-.4, 1, k), brow=lerp(.4, 1, k), nod=.12 * k, tilt=.05 * s, arms=(lerp(2.3, 1.2, k), .8), blink=9 if k > .5 else lt)
        z.location, z.rotation_euler = (.42, .62, 0), (0, 0, -.30)
        p = ease(seg(u, .46, .60))
        zi(T, t, z, (.28, -.26, 1.05 + .02 * s, .1, .2), (lerp(lerp(-.26, -.52, ease(seg(u, .05, .22))), -.26, p), lerp(-.36, -.46, p), lerp(lerp(1.05, 1.24, ease(seg(u, .05, .22))) + .18 * k * (1 - p), .84, p), .2, .4), 1, yaw=lerp(-.35, -.1, p), pitch=lerp(.08, .34, p), brows=.7, blink=lt - 2.)
        q = ease(seg(u, .5, 1))
        cam((lerp(-.8, .25, ease(u)), lerp(-1.9, -1.5, q), lerp(1.15, 1.75, q)), (lerp(-.05, .05, u), lerp(.4, -.05, q), lerp(1.0, .28, q)), lerp(24, 23, u), roll=lerp(-.05, .06, u))
        return {}
    return anim
