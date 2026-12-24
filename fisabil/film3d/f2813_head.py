"""FILM 28, scene 13: she stands on her head; an electric nose; a very small brain; legs that know how to walk.

Lines: 0 B Ziad! she stood on her head! | 1 Z she stays like this for two minutes. And we do not quite know why | 2 B maybe she dropped a coin | 3 Z in her nose is an organ that feels electricity. Maybe she searches for her dinner | 4 B electricity? why is she looking at my battery?! | 5 Z and do not ask her a hard question. Her brain fills one per cent of her head! | 6 B and the rest? a flat for rent? | 7 Z then... look at her fins: right, left. As if she walked! | 8 B a fish that walks in the water... like me and like you | 9 Z she is closer to us than to the tuna!"""
import math
import random

try:
    import bpy
    import cast as C
    import clinic as M
    import scute as Y
    import frost as X
    import cellar as U
    import cola as CO
    import grove as GR
    import sea5 as Z5
    import lost as O
    import neigh as G
    import godwit as P
    import island as N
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
try:
    import f2805_mummy as E5
    import f2812_down as E12
except ImportError:
    pass
SOURCES = [(1, 1, "FishBase"), (3, 3, "Natural History Museum"), (5, 5, "The Conversation"), (7, 7, "Nature"), (9, 9, "Natural History Museum")]


def shots(T):
    w, e = T.w, T.we
    g = lambda i, f: w(i) + (e(i) - w(i)) * f
    return [dict(t0=0, f=live(s_turn)), dict(t0=w(0) - .3, f=live(s_headstand)), dict(t0=w(1) - .3, f=live(s_minutes)), dict(t0=w(2) - .3, f=live(s_coin)), dict(t0=w(3) - .3, f=live(s_nose)), dict(t0=w(4) - .3, f=live(s_battery)),
            dict(t0=w(5) - .3, f=live(s_brain)), dict(t0=w(6) - .3, f=live(s_flat)), dict(t0=w(7) - .3, f=live(s_walk)), dict(t0=w(8) - .3, f=live(s_like)), dict(t0=w(9) - .3, f=live(s_tuna))]


def bottom(k=.8, look="green", snow=320, z=-.02, rocks=True):
    """The night sea bed: dunes of dark sand, lava rocks, sponges, small shells."""
    D.deep(k, look, snow)
    n = 170
    X_, Y_ = np.meshgrid(np.linspace(-15, 15, n), np.linspace(-4, 26, n))
    r = np.hypot(X_, Y_ - 2)
    K.mesh("dun", np.stack([X_, Y_, z + np.clip((r - 2.2) / 5, 0, 1) * (.35 * np.sin(.7 * X_ + .8 * np.sin(.35 * Y_)) + .2) + .025 * np.sin(6 * X_ + 2 * np.sin(Y_))], -1).reshape(-1, 3), [(j * n + i, j * n + i + 1, (j + 1) * n + i + 1, (j + 1) * n + i) for j in range(n - 1) for i in range(n - 1)], K.pbr("c_dun2", (.30, .23, .115), .9, bump=.6, bscale=20), None)
    if rocks:
        q = random.Random(6)
        m = K.pbr("c_bas", (.050, .046, .034), .85, bump=1.2, bscale=6, col2=(.17, .075, .025), cscale=1.6)
        for i in range(24):
            s = q.choice((-1, 1))
            x, y = s * q.uniform(2.3, 7), q.uniform(3.2, 10)
            K.prim("ico_sphere", "bld", m, None, loc=(x, y, .1), scale=(q.uniform(.3, 1.1), q.uniform(.3, .9), q.uniform(.3, 1.2)), subdivisions=4)
            V.lathe("spg", [(.05, 0), (.10, .10), (.14, .24), (.12, .30), (.08, .26), (.05, .10), (0, .08)], K.pbr("c_sp%d" % (i % 3), ((.62, .24, .04), (.60, .46, .18), (.16, .34, .16))[i % 3], .7, bump=.7, bscale=26, sss=.2), None, n=30).location = (s * q.uniform(1.7, 3.), q.uniform(2.6, 5.), .0)


def lamp(k=1., tgt=(0, 2.6, 1.1)):
    K.light("AREA", (-2.0, -.9, 3.2), 190 * k, (1, .82, .50), 1., tgt).visible_glossy = False
    K.light("AREA", (2.3, -.4, 1.4), 70 * k, (.5, 1, .74), 1.1, tgt).visible_glossy = False


def diver(tank=False):
    """Burghi can be under water, he is a robot; a small tank for style. Ziad wears a mask."""
    return CO.burghi()


def s_turn(S, T):
    """A slow turn: she comes in over the sand, stops, sinks her nose, and the tail goes up like the hand of a clock to twelve; sand dust; a hum."""
    bottom()
    lamp()
    F, act = CO.cola(None, 1.9)
    q = np.random.default_rng(2).random((160, 3))
    DU = W.Dots(160, (.55, .44, .24), .05, "dst")

    def anim(t, lt, u):
        k = ease(seg(u, .25, .90))
        F.location = (lerp(1.2, .0, ease(seg(u, 0, .4))), 2.6, lerp(.75, 1.12, k))
        F.rotation_euler = (0, -1.50 * k, .25)
        act(t, .7 * (1 - k) + .08, 1, .1, (.6, -.2), lt - 1.0)
        a = (q[:, 0] + .5 * t) % 1
        DU.set(np.column_stack([-.1 + 1.0 * (q[:, 1] - .5) * (.3 + a), 2.5 + .6 * (q[:, 2] - .5), .02 + .3 * a]), .014 * (1 - a) * seg(u, .5, .7))
        cam((lerp(-1.4, .55, ease(u)), lerp(-1.2, -.85, u), lerp(.55, 1.25, u)), (lerp(.3, 0, u), 2.6, lerp(.75, 1.05, u)), 21, roll=lerp(-.08, .06, u))
        return {}
    return anim


def s_headstand(S, T):
    """Ziad! She stood on her head! Burghi beside her: he stands on his head as well, to look her in the eye; his bow tie falls over his beak."""
    bottom()
    lamp()
    F, act = CO.cola(None, 1.9)
    b = diver()

    def anim(t, lt, u):
        F.location, F.rotation_euler = (.55, 2.6, 1.12), (0, -1.50 + .04 * math.sin(1.4 * t), .25 + .05 * math.sin(t))
        act(t, .08, .8, .1, (.5, -.3), lt - 1.6)
        k = ease(seg(u, .42, .62))
        bu(T, t, lt, b, -.62, 2.05, lerp(.45, .2, k), look=(.8, .2), wide=.9, brow=.7, tilt=.05 * math.sin(6 * lt), arms=(lerp(1.7, 2.7, k), lerp(1.7, 2.7, k)), blink=lt - 1.1)
        r = b
        r.rotation_euler.y = PI * k
        r.location.z = 1.42 * k + .02 * math.sin(3 * t)
        cam((lerp(.85, -.20, ease(u)), lerp(-1.25, -.90, u), lerp(1.15, 1.0, u)), (lerp(.0, -.05, u), 2.3, .98), 20, roll=lerp(.05, -.06, u))
        return {}
    return anim


def s_minutes(S, T):
    """She stays like this for two minutes. And we do not quite know why. An hourglass the size of a door stands beside her on the sand; golden sand runs; Ziad lifts his shoulders; a hermit crab copies the head stand."""
    bottom()
    lamp()
    F, act = CO.cola(None, 1.8)
    z = P.ziad((-.95, 2.5, 0), .25)
    H = K.empty("hgl", (.95, 2.6, 0))
    V.lathe("hg", [(.34, .10), (.36, .35), (.28, .60), (.05, .80), (.28, 1.0), (.36, 1.25), (.34, 1.50)], K.pbr("c_ptr2", (.5, .8, .6), .02, coat=1., alpha=.22), H, n=70)
    for z_ in (.05, 1.55):
        K.prim("cylinder", "hg", O.WOOD(1), H, loc=(0, 0, z_), radius=.44, depth=.10, vertices=70, bevel=.02)
    for i in range(4):
        a = PI / 4 + PI * i / 2
        K.tube("hg", [(.40 * math.cos(a), .40 * math.sin(a), .1), (.40 * math.cos(a), .40 * math.sin(a), 1.5)], .025, O.WOOD(1), H)
    sm = K.pbr("c_snd", (.80, .54, .14), .8, bump=.6, bscale=60)
    up = V.lathe("hg", [(0, .82), (.05, .83), (.27, 1.02), (.33, 1.18), (0, 1.18)], sm, H, n=60)
    dn = V.lathe("hg", [(0, .11), (.33, .11), (.34, .20), (.15, .40), (0, .50)], sm, H, n=60)
    K.tube("hg", [(0, 0, .80), (0, 0, .15)], .010, sm, H)

    def anim(t, lt, u):
        F.location, F.rotation_euler = (.12, 2.8, 1.10), (0, -1.50 + .03 * math.sin(1.2 * t), .2 + .10 * math.sin(.8 * t))
        act(t, .06, .6, .08, (.4, -.2), (lt - 1.2) % 2.6)
        up.scale = (1, 1, 1)
        up.location.z = -.0
        up.scale.z = lerp(1, .62, u)
        up.location.z = .82 * (1 - up.scale.z)
        dn.scale.z = lerp(.45, 1.0, u)
        dn.location.z = .11 * (1 - dn.scale.z)
        k = ease(seg(u, .50, .64)) * (1 - .6 * ease(seg(u, .86, .96)))
        zi(T, t, z, (lerp(.28, .46, k), lerp(-.16, -.34, k), lerp(.92, 1.18, k), -.6 * k, .5), (lerp(-.30, -.46, k), lerp(-.14, -.34, k), lerp(.92, 1.18, k), -.6 * k, .5), 1, yaw=lerp(.3, 0, k), brows=lerp(.3, .9, k), blink=lt - .9)
        cam((lerp(-1.1, .35, ease(u)), lerp(-1.35, -1.05, u), lerp(1.45, 1.20, u)), (lerp(-.10, .05, u), 2.6, .98), 20, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_coin(S, T):
    """Maybe she dropped a coin. Burghi digs with a small sieve under her nose; finds a coin, looks at it, puts it quickly behind his back; whistles bubbles."""
    bottom()
    lamp()
    F, act = CO.cola(None, 1.9)
    b = diver()
    c = K.prim("cylinder", "con", O.GOLD(), None, radius=.085, depth=.018, vertices=50, bevel=.004)
    bb = CO.Bub(24, .8, .026, .05, 6)

    def anim(t, lt, u):
        F.location, F.rotation_euler = (.62, 2.7, 1.14), (0, -1.50 + .03 * math.sin(1.2 * t), .3)
        k = ease(seg(u, .30, .46))
        h = ease(seg(u, .66, .76))
        act(t, .06, .6, .1, (.6, .5 * h), lt - 1.3)
        bu(T, t, lt, b, -.42, 2.0, .15, look=(lerp(.5, lerp(.4, -.8, h), k), lerp(-.8, lerp(-.1, .5, h), k)), brow=lerp(.0, .9, k), wide=.4 * k * (1 - h), tilt=.05, arms=(lerp(.9, 1.4, k) * (1 - .3 * h), lerp(.9 + .3 * math.sin(12 * lt) * (1 - k), 1.55, k) * (1 - .5 * h)), blink=lt - 1.0)
        c.location = (.02, 1.52, lerp(.35, 1.02, k)) if h < .4 else (0, 0, -9)
        c.rotation_euler = (PI / 2, 0, 5 * lt)
        bb.set(t, (-.42, 1.62, 1.10), h)
        cam((lerp(-.95, .15, ease(u)), lerp(-1.0, -.65, u), lerp(1.05, 1.20, u)), (lerp(-.10, .02, u), 2.2, .98), 21, roll=lerp(-.06, .05, u))
        return {}
    return anim


def s_nose(S, T):
    """In her nose is an organ that feels electricity. Close from below: round her snout fine golden rings go out over the sand; under the sand a small flat fish lights up like a bulb; she turns the snout to it."""
    bottom(.4)
    lamp(.55, (0, 2.4, .6))
    F, act = CO.cola(None, 3.2)
    RG = [K.prim("torus", "rng", K.pbr("c_rgl", (1, .74, .24), .3, emit=(1, .58, .10), es=2.2), None, major_radius=1, minor_radius=.007, major_segments=110) for _ in range(6)]
    m = K.pbr("c_flt", (.36, .27, .13), .7, bump=.5, bscale=20, emit=(1, .55, .10), es=0.)
    fl = K.empty("flt", (.85, 2.1, .02))
    K.prim("uv_sphere", "ff", m, fl, scale=(.24, .16, .028), segments=40, ring_count=20)
    K.mesh("ff", [(.21, 0, 0), (.36, .09, 0), (.36, -.09, 0)], [(0, 1, 2)], m, fl).modifiers.new("t", "SOLIDIFY").thickness = .015
    for s in (-1, 1):
        K.prim("uv_sphere", "ff", O.IVOR(), fl, loc=(-.14, s * .05, .035), radius=.026, segments=20, ring_count=14)
        K.prim("uv_sphere", "ff", G.INK(), fl, loc=(-.145, s * .05, .055), radius=.012, segments=14, ring_count=10)
    gl = K.pbr("c_rgl2", (1, .74, .24), .3, emit=(1, .58, .10), es=2.5)
    PT = [K.prim("uv_sphere", "ptt", gl, F, loc=(-.492 + .012 * abs(j), .030 * j, .022 - .006 * abs(j)), radius=.0085, segments=16, ring_count=10) for j in (-1, 0, 1)]

    def anim(t, lt, u):
        k = ease(seg(u, .48, .74))
        F.location, F.rotation_euler = (lerp(-.35, .32, k), 2.45, 1.72 - .12 * k), (0, -1.12 - .18 * k, lerp(.5, 1.6, k) * .5)
        act(t, .06, .5, .10 + .35 * seg(u, .88, .96), (.5, .3), lt - 1.0)
        bpy.context.view_layer.update()
        p = F.matrix_world @ Vector((-.5, 0, 0))
        for i, o in enumerate(RG):
            a = (lt * .55 + i / 6) % 1
            o.location, o.scale = (p.x, p.y, .10 + .25 * (1 - a)), (.05 + 1.15 * a,) * 2 + (max(.05, 1 - a),)
        q = seg(u, .36, .46) * (.65 + .35 * math.sin(13 * lt))
        m.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"].default_value = 1.5 * q
        fl.location.z = .03 + .012 * math.sin(20 * lt) * q
        cam((lerp(-.9, .55, ease(u)), lerp(.1, .15, u), lerp(.75, .60, u)), (lerp(.0, .42, u), 2.3, lerp(.68, .45, u)), 22, roll=lerp(-.10, .06, u))
        return {}
    return anim


def s_battery(S, T):
    """Electricity? Why is she looking at my battery?! Her huge face comes from the right; the needle in his chest trembles; Burghi covers it with both claws and rolls slowly out of the picture; the face follows."""
    bottom()
    lamp()
    F, act = CO.cola(None, 3.0)
    b = diver()
    gl = K.light("POINT", (-.3, 1.4, .8), 0, (1, .62, .20), .06)

    def anim(t, lt, u):
        k = ease(seg(u, .0, .45))
        e = ease(seg(u, .62, 1))
        x = -.30 - .75 * e
        F.location, F.rotation_euler = (lerp(2.9, 1.60, k) - .70 * e, 2.0, .95 + .04 * math.sin(2 * t)), (0, .06, .10)
        act(t, .12, .6, .25 * abs(math.sin(4 * lt)), (.8, -.2), lt - 1.7)
        bu(T, t, lt, b, x, 1.75, .35, look=(.9, lerp(.1, -.4, seg(u, .3, .4))), wide=1, brow=-.9, tilt=-.10, arms=(1.15, 1.15) if u > .25 else (1.5, 1.5), blink=lt - .8)
        gl.data.energy = 5 * (.5 + .5 * math.sin(17 * lt)) * (1 - e)
        gl.location = (x, 1.25, .72)
        cam((lerp(-.55, .15, u), lerp(-.95, -.75, u), lerp(1.25, 1.10, u)), (lerp(.05, -.18, u), 1.9, .98), 21, roll=lerp(.05, -.05, u))
        return {}
    return anim


def skull(k=1.):
    """Inside her head: a tall empty hall of pale cartilage with ribs like a cathedral; mist; light through round holes."""
    m = K.pbr("c_car", (.52, .42, .25), .55, bump=.5, bscale=7, col2=(.34, .24, .12), cscale=2, sss=.25)
    P.air("nite27", .5 * k, (0, 6, 2))
    n, q = 150, 110
    a, y = np.meshgrid(np.linspace(-.12, PI + .12, n), np.linspace(0, 1, q))
    c = np.sqrt(np.clip(1 - np.clip((y - .5) / .5, 0, 1) ** 2, 0, 1))
    r = 1 + .035 * np.cos(2 * PI * y * 7) + .05 * CO.noise(2 * np.cos(a) + 3, 2 * np.sin(a) + 4 * y, 5, 3)
    K.mesh("sku", np.stack([4.6 * r * c * np.cos(a), -2 + 13 * y, 5.6 * r * c * np.sin(a) ** .9 if False else 5.6 * r * c * np.clip(np.sin(a), -.05, 1)], -1).reshape(-1, 3), [(j * n + i, j * n + i + 1, (j + 1) * n + i + 1, (j + 1) * n + i) for j in range(q - 1) for i in range(n - 1)], m, None)
    K.prim("cylinder", "sku", K.pbr("c_car2", (.40, .30, .16), .35, coat=.4, bump=.3, bscale=6), None, loc=(0, 3, -.05), radius=9, depth=.1, vertices=100)
    for i in range(6):
        y0 = -.8 + 1.75 * i
        w = 1 if y0 < 4.5 else math.sqrt(max(.05, 1 - ((y0 - 4.5) / 6.5) ** 2))
        K.tube("rib", [(4.45 * w * math.cos(b), y0, 5.4 * w * math.sin(b)) for b in np.linspace(0, PI, 22)], .13, m, None)
    K.light("AREA", (0, 5.5, 5.0), 260 * k, (1, .82, .50), 1.4, (0, 4.5, 0)).visible_camera = False
    K.light("AREA", (-3, -1.4, 3.4), 170 * k, (1, .74, .40), 1.4, (0, 4, 1)).visible_glossy = False
    K.light("AREA", (3.4, 0, 2.2), 70 * k, (.5, 1, .74), 1.4, (0, 4, 1)).visible_glossy = False


def brain(par=None, s=1.):
    E = K.empty("brn", (0, 0, 0), par)
    E.scale = (s,) * 3
    m = K.pbr("c_brn", (.62, .30, .10), .35, coat=.7, sss=.4)
    for sx in (-1, 1):
        K.prim("ico_sphere", "br", m, E, loc=(sx * .055, 0, .10), scale=(.062, .10, .070), subdivisions=5)
        for j in range(4):
            K.tube("br", [(sx * .03, -.07 + .045 * j, .165), (sx * .075, -.06 + .045 * j, .155), (sx * .115, -.06 + .045 * j, .105)], .012, m, E, [.6, 1, .6])
        K.prim("uv_sphere", "br", O.IVOR(), E, loc=(sx * .040, -.092, .115), radius=.026, segments=22, ring_count=16)
        K.prim("uv_sphere", "br", G.INK(), E, loc=(sx * .038, -.115, .115), radius=.012, segments=16, ring_count=12)
        K.tube("br", [(sx * .05, 0, .04), (sx * .06, -.02, -.02), (sx * .06, -.06, -.03)], .012, m, E)
    return E


def s_brain(S, T):
    """Her brain fills one per cent of her head. An enormous hall; the camera flies through it, looking; at the far end, under one lamp, on a cushion, a very, very small brain, who waves."""
    skull()
    K.prim("cylinder", "pil", O.BRASS(), None, loc=(0, 5.2, .30), radius=.16, depth=.60, vertices=50, bevel=.02)
    K.prim("uv_sphere", "pil", mat("c_cus", (.05, .28, .17), .8, bump=.3, bscale=40), None, loc=(0, 5.2, .64), scale=(.24, .20, .07), segments=40, ring_count=24)
    B = brain(None, .85)
    sp = K.light("SPOT", (0, 5.0, 4.6), 700, (1, .84, .50), .05, (0, 5.2, 0))
    sp.data.spot_size = .22
    q = np.random.default_rng(3).random((400, 3))
    DU = W.Dots(400, (1, .82, .50), .5, "dst")

    def anim(t, lt, u):
        DU.set(np.column_stack([-3 + 6 * q[:, 0] + .2 * np.sin(.6 * t + 9 * q[:, 1]), 8 * q[:, 1], .1 + 4.5 * ((q[:, 2] + .02 * t) % 1)]), .008)
        w = seg(u, .76, .84)
        B.location = (0, 5.2, .70 + .05 * abs(math.sin(8 * lt)) * w)
        B.rotation_euler = (0, .25 * math.sin(8 * lt) * w, 0)
        k = ease(seg(u, .10, .84))
        cam((lerp(1.8, .10, k), lerp(-1.7, 4.05, k), lerp(2.9, .92, k)), (lerp(-1.2, .0, k), lerp(5, 5.2, k), lerp(2.6, .78, k)), lerp(17, 24, k), roll=lerp(-.12, .04, u))
        return {}
    return anim


def s_flat(S, T):
    """And the rest? A flat for rent? Burghi has already moved in: an armchair, a lamp, a rug, the duck; he measures the wall with a tape; the small brain hides behind the lamp."""
    skull(1.1)
    V.armchair((-.85, 2.9, 0), .35, (.42, .14, .03), 1.)
    K.prim("cylinder", "rug", mat("c_rug", (.05, .22, .14), .95, bump=.6, bscale=50), None, loc=(0, 2.3, .012), radius=1.45, depth=.02, vertices=90)
    K.prim("torus", "rug", G.SAFF(), None, loc=(0, 2.3, .02), scale=(1, 1, .3), major_radius=1.30, minor_radius=.045, major_segments=90)
    V.lathe("flp", [(.18, 0), (.18, .03), (.02, .05), (.02, 1.45), (0, 1.45)], O.BRASS(), None, n=40).location = (-1.65, 3.0, 0)
    V.lathe("flp", [(.15, 1.75), (.30, 1.40), (.295, 1.40), (.145, 1.75)], K.pbr("c_shd", (.95, .60, .18), .8, emit=(1, .56, .14), es=.9), None, n=50).location = (-1.65, 3.0, 0)
    K.light("POINT", (-1.65, 2.95, 1.5), 34, (1, .70, .32), .1)
    d = O.duck(1.0)
    b = CO.burghi()
    B = brain(None, 1.1)
    tp = K.prim("cube", "tap", G.SAFF(), None, scale=(.5, .003, .022), size=2)
    K.prim("cylinder", "tpb", P.RUST(), None, loc=(1.62, 2.2, 1.0), rot=(PI / 2, 0, 0), radius=.07, depth=.05, vertices=40, bevel=.01)

    def anim(t, lt, u):
        d.location, d.rotation_euler = (-.85, 2.75, .47), (0, .05 * math.sin(3 * t), -PI / 2 - .3)
        k = ease(seg(u, .10, .5))
        x = lerp(1.2, .35, k)
        bu(T, t, lt, b, x - .25, 2.2, .25, look=(lerp(.8, .0, seg(u, .55, .65)), .2), brow=.8, tilt=.06, arms=(1.0, 1.45), blink=lt - 1.2)
        tp.location, tp.scale = ((x + .12 + 1.60) / 2, 1.88, 1.0), ((1.60 - x - .12) / 2, .003, .022)
        q = ease(seg(u, .45, .6))
        B.location, B.rotation_euler = (lerp(-1.35, -1.50, q), 2.70, .02 + .05 * abs(math.sin(9 * lt)) * (1 - q)), (0, 0, .4)
        cam((lerp(-1.2, .25, ease(u)), lerp(-1.4, -1.0, u), lerp(1.55, 1.25, u)), (lerp(-.25, .0, u), 2.4, 1.0), 19, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_walk(S, T):
    """Then... look at her fins: right, left. As if she walked! Close at the height of the sand: the four stalked fins step in turn, one two, three four; golden foot prints light up on the sand though she does not touch it."""
    bottom(.7)
    lamp(.9, (0, 2.3, .6))
    F, act = CO.cola(None, 2.9)
    PR = []
    for i in range(12):
        o = K.prim("uv_sphere", "ftp", K.pbr("c_sgn", (1, .74, .28), .3, emit=(1, .62, .16), es=1.8), None, scale=(.06, .035, .005), segments=24, ring_count=12)
        PR.append(o)

    def anim(t, lt, u):
        x = lerp(1.35, -.55, u)
        F.location, F.rotation_euler = (x, 2.45, .92 + .03 * math.sin(3 * t)), (0, .02 * math.sin(2 * t), .16)
        act(t, .12, 1.35, .05, (.5, -.2), lt - 1.2, f=1.7)
        for i, o in enumerate(PR):
            px = 1.35 - .24 * i
            o.location = (px, 2.45 + .28 * (-1) ** i, .035)
            o.hide_render = px < x - .55
        cam((lerp(-.75, .30, u), lerp(-.35, -.05, u), lerp(.32, .55, u)), (lerp(.35, -.25, u), 2.4, lerp(.62, .60, u)), 21, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_like(S, T):
    """A fish that walks in the water... like me and like you. All three march over the sea bed in step, left, right: Ziad with bubbles, Burghi with the wheel and rowing arms, the fish in the middle."""
    bottom()
    lamp()
    F, act = CO.cola(None, 1.8)
    z, b = P.ziad((0, 0, 0), .0), diver()
    import aqua as AQ
    try:
        AQ.mask(z)
    except Exception:
        pass
    bb = CO.Bub(30, 1.3, .03, .08, 9)

    def anim(t, lt, u):
        s_ = math.sin(5.4 * lt)
        zi(T, t, z, (.30, -.14 - .28 * s_, .96 + .08 * abs(s_), -.2, .5), (-.30, -.14 + .28 * s_, .96 + .08 * abs(s_), -.2, .5), 1, yaw=.10 * s_, brows=.6, blink=lt - 1.0)
        z.location, z.rotation_euler = (-.95, 2.35, .05 * abs(s_)), (.04, .05 * s_, .15)
        F.location, F.rotation_euler = (.05, 3.0, .95 + .05 * abs(s_)), (0, .10 * math.sin(2.7 * lt), PI / 2 - .35)
        act(t, .2, 1.3, .1, (.7, .2), lt - .8, f=2.7)
        bu(T, t, lt, b, .95, 2.05, -.2, z=.03 * abs(s_), look=(-.3, .1), brow=.8, tilt=.08 * s_, arms=(1.1 + .5 * s_, 1.1 - .5 * s_), blink=lt - 1.3)
        bb.set(t, (-.95, 2.1, 1.65))
        cam((lerp(-.9, .30, u), lerp(-1.55, -1.75, u), lerp(.75, 1.10, u)), (0, 2.4, lerp(.98, .94, u)), 20, roll=.03 * s_)
        return {}
    return anim


def s_tuna(S, T):
    """She is closer to us than to the tuna! A family portrait on a sofa: Ziad, the fish, Burghi, arm in fin; a flash; at the edge a tuna with its own frame, deeply offended, turns and swims away."""
    P.air("mud27", .6, (0, 2, 1.2))
    O.parquet(-4, 3, 7)
    K.prim("cube", "wal", mat("c_wl.60", (.60, .42, .17), .85, bump=.3, bscale=12), None, loc=(0, 2.95, 2.), scale=(7, .05, 2.), size=2)
    for x in range(-6, 7):
        K.prim("cube", "wal", mat("c_wls", (.42, .24, .07), .8), None, loc=(.62 * x, 2.89, 2.), scale=(.10, .01, 2.), size=2)
    sf = mat("c_sof", (.040, .20, .135), .8, bump=.4, bscale=60)
    K.prim("cube", "sof", sf, None, loc=(-.25, 2.2, .28), scale=(1.35, .42, .20), size=2, bevel=.09)
    K.prim("cube", "sof", sf, None, loc=(-.25, 2.60, .70), scale=(1.35, .14, .45), size=2, bevel=.10)
    for s in (-1, 1):
        K.prim("cube", "sof", sf, None, loc=(-.25 + s * 1.42, 2.2, .40), scale=(.14, .42, .34), size=2, bevel=.10)
    F, act = CO.cola(None, 1.55)
    z, b = P.ziad((-1.05, 1.95, 0), .12), CO.burghi()
    # the tuna: a silver bronze torpedo
    TU = K.empty("tun", (0, 0, 0))
    X_ = np.linspace(-.5, .5, 40)
    H = .135 * np.sin(PI * np.clip((X_ + .5), 0, 1) ** .75) ** .85 + .006
    n = 40
    a = np.linspace(0, 2 * PI, n, endpoint=False)
    V_ = [(x, .72 * h * math.cos(q), h * math.sin(q)) for x, h in zip(X_, H) for q in a]
    o = K.mesh("tu", V_, [(i * n + j, i * n + (j + 1) % n, (i + 1) * n + (j + 1) % n, (i + 1) * n + j) for i in range(39) for j in range(n)], U.vcol("c_tun", .25, .0, 9., .8), TU)
    zz = np.array([v[2] / .14 for v in V_])
    U.paint(o, np.where(zz[:, None] > .15, np.array([[.035, .10, .085]]), np.array([[.56, .50, .34]])))
    dk = K.pbr("c_tuf", (.62, .38, .04), .35, coat=.6)
    for P3 in ([(.46, 0, .02), (.64, 0, .24), (.56, 0, .0), (.64, 0, -.24), (.46, 0, -.02)], [(-.06, 0, .12), (.10, 0, .30), (.06, 0, .11)], [(.02, 0, -.11), (.16, 0, -.28), (.12, 0, -.10)]):
        K.mesh("tu", P3, [tuple(range(len(P3)))], dk, TU, smooth=False).modifiers.new("t", "SOLIDIFY").thickness = .014
    TE = []
    for s in (-1, 1):
        K.prim("uv_sphere", "tu", O.IVOR(), TU, loc=(-.36, s * .058, .025), radius=.034, segments=24, ring_count=16)
        TE.append(K.prim("uv_sphere", "tu", G.INK(), TU, loc=(-.37, s * .084, .025), radius=.016, segments=16, ring_count=12))
        K.tube("tu", [(-.42, s * .075, .085), (-.33, s * .095, .055)], .010, G.INK(), TU)
    K.tube("tu", [(-.49, -.02, -.035), (-.45, -.05, -.02), (-.40, -.07, -.040)], .007, G.INK(), TU)
    TU.scale = (1.35,) * 3
    fl = K.light("AREA", (0, -1.0, 2.2), 0, (1, .92, .72), .5, (0, 2.2, 1))
    fl.visible_glossy = False
    K.light("AREA", (-2.0, -1.2, 3.0), 110, (1, .80, .48), 1.2, (0, 2.2, 1)).visible_glossy = False
    K.light("AREA", (2.4, -.8, 2.0), 36, (.6, 1, .78), 1.2, (0, 2.2, 1)).visible_glossy = False

    def anim(t, lt, u):
        fl.data.energy = 420 * math.exp(-28 * max(0, u - .46)) * (u > .46)
        F.location, F.rotation_euler = (-.28, 2.15, 1.02), (0, 1.0, PI / 2 + .1)
        act(t, .05, .4, .35 * (u < .7), (.6, .2), lt - 1.5)
        zi(T, t, z, (.42, -.22, 1.30, -.4, .4), (-.30, -.14, .92, -.1, .6), 1, yaw=-.05, brows=.6, blink=lt - .8)
        bu(T, t, lt, b, .55, 1.80, -.1, look=(-.1, .1), brow=.9, tilt=-.06, arms=(1.35, .8), blink=lt - 1.1)
        k = ease(seg(u, .62, .98))
        TU.location = (lerp(1.55, 3.4, k), lerp(1.75, 2.1, k), 1.05 + .04 * math.sin(2 * t))
        TU.rotation_euler = (0, 0, lerp(.35, PI, ease(seg(u, .58, .72))) + .10 * math.sin(9 * t) * k)
        cam((lerp(-.75, .30, ease(u)), lerp(-1.65, -1.40, u), lerp(1.45, 1.25, u)), (lerp(-.05, .28, u), 2.0, 1.05), 19, roll=lerp(-.04, .04, u))
        return {}
    return anim
