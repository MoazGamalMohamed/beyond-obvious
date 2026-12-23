"""FILM 19, scene 2: the sea is burning.

Lines: 0 Z the dawn of a cold day in 1963; a fishing boat near Iceland | 1 B and who is this man who is cooking? | 2 Z the ship's cook; he was the first to see something black over the water | 3 B smoke! The eggs are burnt! | 4 Z they thought a ship was on fire and hurried to it |
5 B these are heroes! And what did they find? | 6 Z a bad smell, and their boat was shaking for no reason | 7 B perhaps it was a ship full of eggs! | 8 Z then they looked through the glasses and saw no ship... | (black fingers shoot out of the sea) 9 B Ziad! The sea itself is exploding!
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
SOURCES = [(0, 0, "Wikipedia"), (2, 2, "Wikipedia"), (4, 4, "University of Waterloo"), (6, 6, "University of Waterloo")]


def shots(T):
    w, e = T.w, T.we
    return [dict(t0=0, f=live(s_dawn)), dict(t0=w(1) - .3, f=live(s_galley)), dict(t0=w(2) - .3, f=live(s_window)), dict(t0=w(3) - .3, f=live(s_eggs)), dict(t0=w(4) - .3, f=live(s_hurry)), dict(t0=w(5) - .3, f=live(s_bow)), dict(t0=w(6) - .3, f=live(s_smell)),
            dict(t0=w(7) - .3, f=live(s_eggship)), dict(t0=w(8) - .3, f=live(s_glasses)), dict(t0=e(8) + .35, f=live(s_fingers)), dict(t0=w(9) - .3, f=live(s_boom))]


def ride(E, x, y, h, t, z=0., yaw=0., k=1.):
    """A boat on the waves."""
    a, b = float(h(x + 1.2, y, t)), float(h(x - 1.2, y, t))
    c, d = float(h(x, y + .8, t)), float(h(x, y - .8, t))
    E.location = (x, y, (a + b) / 2 + z)
    E.rotation_euler = (k * math.atan2(c - d, 1.6) + .03 * math.sin(t * 1.3), -k * math.atan2(a - b, 2.4), yaw)


def s_dawn(S, T):
    """The dawn of a cold day in 1963. A little fishing boat with yellow windows on a dark sea, one strip of orange at the horizon, gulls behind it; the camera swings from its wake to its bow."""
    tick, h = I.sea(.32, look="pre", k=1.6, w=16)
    E = I.trawler()
    G = I.Gulls(12, I.circle(12, (-3.6, 8, 3.2), (1.0, 3.4), .8, .5), .75)
    K.light("AREA", (4, 1, 4), 420, (1, .72, .40), 2, (0, 8, 1)).visible_glossy = False
    SM = W.Dots(700, (.20, .18, .13), .03, "sm")
    q = np.random.default_rng(3).random((700, 4))

    def anim(t, lt, u):
        tick(t)
        x = lerp(-1.6, 1.4, u)
        ride(E, x, 8, h, t, -.05)
        G.act(t)
        g = (q[:, 0] + lt * .25) % 1
        SM.set(np.column_stack([x - 1.75 - 4.2 * g + .3 * (q[:, 1] - .5), 8 + .5 * (q[:, 2] - .5) * (1 + 2 * g), 2.5 + 1.2 * g ** .6]), (.06 + .10 * g) * (1 - g) * (.4 + q[:, 3]) + 1e-5)
        cam((lerp(-5.2, 3.6, ease(u)), lerp(1.2, .8, u), lerp(2.4, 1.15, u)), (lerp(-.9, 1.0, u), 8, lerp(1.0, 1.35, u)), 27, roll=lerp(-.06, .05, u))
        return {}
    return anim


def galley(k=1.):
    """The galley: planks, a brass stove, hanging pans that swing, a round window at (.75, 2.36, 1.55). Returns (pans, cook, fire)."""
    K.world((.030, .034, .024), 1)
    pl = R.mat("gl_p", (.22, .13, .055), .75, bump=.5, bscale=9, col2=(.13, .075, .03), cscale=2)
    for i in range(16):
        K.prim("cube", "gw", pl, None, loc=(-3.0 + .40 * i, 2.45, 1.2), scale=(.192, .03, 1.3), size=2, bevel=.012)
    K.prim("cube", "gf", pl, None, loc=(0, .5, -.05), scale=(4, 3, .05), size=2)
    K.prim("cube", "gc", R.mat("gl_g", (.030, .13, .075), .6), None, loc=(0, .8, 2.52), scale=(4, 2, .05), size=2)
    K.prim("cube", "gs", A.BLACK(), None, loc=(-.55, 1.95, .42), scale=(.62, .36, .42), size=2, bevel=.03)
    for x in (-.85, -.3):
        K.prim("cylinder", "gs", I.HOT(), None, loc=(x, 1.9, .85), radius=.15, depth=.012, vertices=40)
        K.prim("cylinder", "gs", A.BRASS(), None, loc=(x + .02, 1.575, .62), rot=(PI / 2, 0, 0), radius=.045, depth=.03, vertices=30)
    K.tube("gs", [(-1.17, 1.60, .84), (0.07, 1.60, .84)], .016, A.BRASS(), None)
    PN = []
    for i in range(6):
        e = K.empty("hp", (-1.5 + .28 * i, 2.2, 2.2))
        r = .085 + .02 * (i % 3)
        K.tube("hp", [(0, 0, 0), (0, 0, -.26)], .010, A.STEEL(), e)
        V.lathe("hp", [(0, -.012), (r, -.008), (r + .012, .05), (r, .05), (r - .01, .004), (0, .0)], (A.BRASS, A.STEEL)[i % 2](), e, n=40).rotation_euler.x = PI / 2
        e.children[-1].location = (0, -.02, -.26 - r)
        PN.append(e)
    K.prim("torus", "gr", A.BRASS(), None, loc=(.78, 2.40, 1.55), rot=(PI / 2, 0, 0), major_radius=.34, minor_radius=.05, major_segments=60)
    for i in range(8):
        a = i * PI / 4
        K.prim("uv_sphere", "gr", A.BRASS(), None, loc=(.78 + .34 * math.cos(a), 2.35, 1.55 + .34 * math.sin(a)), radius=.018, segments=14, ring_count=10)
    K.light("POINT", (-.1, .9, 2.3), 105 * k, (1, .66, .30), .12)
    K.light("AREA", (1.4, -2.2, 2.0), 46 * k, (.60, 1, .74), 1.3, (0, 1.5, 1.1)).visible_glossy = False
    CK = A.Man((-.40, 1.28, 0), PI - 1.05, (.62, .52, .32), hat=None, beard=(.34, .13, .03), s=1.06)
    V.lathe("ch", [(.160, .20), (.172, .22), (.172, .30), (.23, .36), (.24, .42), (.17, .47), (0, .48)], A.CREAM(), CK.H, n=60, wave=.05, k=9)
    return PN, CK


def pan(par=None, eggs=True, burnt=False):
    E = K.empty("pan", (0, 0, 0), par)
    V.lathe("pn", [(0, 0), (.16, .0), (.195, .045), (.205, .045), (.17, -.014), (0, -.016)], A.BLACK(), E, n=60)
    K.tube("pn", [(.18, 0, .03), (.34, 0, .06), (.50, 0, .065)], .017, A.LEATH(), E)
    if eggs:
        for x, y in ((-.06, .035), (.062, -.03)):
            w = K.prim("ico_sphere", "eg", R.mat("egw%d" % burnt, (.86, .80, .62) if not burnt else (.050, .032, .018), .4 if not burnt else .95, bump=.0 if not burnt else 1., bscale=30), E, loc=(x, y, .012), scale=(.082, .072, .012), subdivisions=4)
            for v in w.data.vertices:
                v.co *= 1 + .18 * math.sin(math.atan2(v.co.y, v.co.x) * 3 + x * 30)
            K.prim("uv_sphere", "eg", R.mat("egy%d" % burnt, (.95, .42, .02) if not burnt else (.12, .05, .014), .25), E, loc=(x, y, .024), scale=(.031, .031, .020), segments=26, ring_count=16)
    return E


def s_galley(S, T):
    """And who is this man who is cooking? A warm galley, pans swing in time; the cook throws two eggs in the air; Burghi's head comes up through the hatch in the floor right beside him, cap first."""
    PN, CK = galley()
    P = pan()
    b = I.burghi()
    K.prim("cube", "ht", A.WOOD(), None, loc=(.72, 1.30, .02), scale=(.42, .40, .03), size=2, bevel=.02)

    def anim(t, lt, u):
        s = math.sin(lt * 1.9)
        for i, e in enumerate(PN):
            e.rotation_euler.y = .22 * math.sin(lt * 1.9 - .2 * i)
        k = seg(u, .28, .62)
        P.location = (-.62, 1.86 - .10 * math.sin(PI * k), .90 + .08 * math.sin(PI * min(1, k * 2)))
        P.rotation_euler = (0, .25 * math.sin(2 * PI * k), -.9)
        for c in P.children:
            if c.name.startswith("eg"):
                c.location.z = (.012 if c.scale[2] < .013 else .024) + 1.05 * 4 * k * (1 - k) * .62
        CK.arm(1, (.12, -.52, 1.0))
        CK.arm(-1, (-.28, -.42, 1.02 + .05 * s))
        CK.H.rotation_euler = (-.35 * math.sin(PI * k), 0, .5 * (u > .72))
        CK.look(.5 * (u > .72), .9 * math.sin(PI * k), 1)
        CK.E.rotation_euler.y = .04 * s
        up = ease(seg(u, .06, .24))
        bu(T, t, lt, b, .72, 1.30, -.35, z=lerp(-1.75, -.52, up), look=(-.75, .4), wide=.7, brow=.5, tilt=.08 * s, arms=(.4, .4), blink=lt - 1.4)
        cam((lerp(1.25, .10, ease(u)), lerp(-1.25, -.75, u), lerp(1.45, 1.30, u)), (.05, 1.5, lerp(1.10, 1.15, u)), 23, roll=.06 * s)
        return {}
    return anim


def s_window(S, T):
    """The cook, the first who saw something black over the water. Over his shoulder: the brass round window; outside dawn, waves... and a thin black column on the horizon, which grows; he lets the spoon sink."""
    A.air("pre", 1.5)
    PN, CK = galley(.8)
    for o in list(bpy.data.objects):
        if o.name.startswith("gw") and .2 < o.location.x < 1.3:
            o.hide_render = True
    pl = bpy.data.materials["gl_p"]
    n = 48
    V_ = [(.78 + .345 * math.cos(2 * PI * i / n), 2.45, 1.55 + .345 * math.sin(2 * PI * i / n)) for i in range(n)]
    O_ = [(.78 + max(-.62, min(.62, 3 * math.cos(2 * PI * i / n))), 2.45, 1.55 + max(-1.9, min(1.0, 3 * math.sin(2 * PI * i / n)))) for i in range(n)]
    K.mesh("gw2", V_ + O_, [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)], pl, None, smooth=False).modifiers.new("t", "SOLIDIFY").thickness = .05
    SE = M.sheet("se", 60, 50, lambda a, b: (-30 + 60 * a, 4 + 90 * b ** 2, .55 + .06 * math.sin(a * 90) * math.sin(b * 40)), K.pbr("sea_w", (.012, .070, .055), .12, coat=1., bump=.6, bscale=3), None)
    AS = W.Dots(2600, (.030, .024, .018), .0, "ash")
    q = np.random.default_rng(3).random((2600, 5))
    SP = K.empty("sp", (0, 0, 0))
    K.tube("sp", [(0, 0, 0), (0, 0, .34)], .012, A.WOOD(), SP)
    K.prim("uv_sphere", "sp", A.WOOD(), SP, loc=(0, 0, -.03), scale=(.045, .02, .06), segments=24, ring_count=14)

    def anim(t, lt, u):
        s = math.sin(lt * 1.9)
        for i, e in enumerate(PN):
            e.rotation_euler.y = .16 * math.sin(lt * 1.9 - .2 * i)
        SE.location.z = .06 * s
        CK.E.location, CK.E.rotation_euler = (-.20, 1.45, 0), (0, .03 * s, PI - .75)
        k = ease(seg(u, .30, .55))
        CK.arm(1, (.30, -.40, lerp(1.30, .92, k)))
        CK.arm(-1, (-.26, -.20, .86))
        CK.H.rotation_euler = (lerp(.2, -.05, seg(u, .1, .25)), 0, lerp(.7, -.10, ease(seg(u, .08, .25))))
        CK.look(.1, .1, 1.25, .7 * k)
        bpy.context.view_layer.update()
        SP.location = CK.AR[1][1].matrix_world.translation
        SP.rotation_euler = (.3, lerp(.3, 1.6, k), 0)
        g = (q[:, 0] + lt * .16) % 1
        a = 6.283 * q[:, 1]
        gr = lerp(.35, 1, u)
        r = (.6 + 3.2 * g) * np.sqrt(q[:, 2])
        AS.set(np.column_stack([10.5 + r * np.cos(a) + 5 * g * g, 60 + r * np.sin(a), .5 + 12.5 * gr * g ** .8]), (.25 + .75 * g * q[:, 3]) * np.minimum(1, (1 - g) * 5))
        cam((lerp(-.35, .62, ease(u)), lerp(-.35, .72, ease(u)), lerp(1.45, 1.60, u)), (lerp(.42, .74, u), 2.4, lerp(1.40, 1.55, u)), lerp(24, 30, u), roll=.05 * s)
        return {}
    return anim


def s_eggs(S, T):
    """Smoke! The eggs are burnt! Burghi has snatched the pan: two black eggs, a grey plume; he fans with the officer's cap and coughs."""
    PN, CK = galley(1.1)
    b = I.burghi()
    P = pan(None, True, True)
    SM = W.Dots(2600, (.24, .20, .14), .05, "sm")
    q = np.random.default_rng(3).random((2600, 5))
    CP = bpy.data.objects["ocap"]
    CP.parent = None
    I.key(.8, (0, .6, 1.1))

    def anim(t, lt, u):
        s = math.sin(lt * 9)
        for i, e in enumerate(PN):
            e.rotation_euler.y = .16 * math.sin(lt * 1.9 - .2 * i)
        CK.arm(1, (.34, -.20, 1.40))
        CK.arm(-1, (-.34, -.20, 1.40))
        CK.E.location, CK.E.rotation_euler.z = (-.85, 1.55, 0), .35
        CK.look(.5, -.1, 1.2, .6 * abs(math.sin(lt * 7)))
        bu(T, t, lt, b, .10, .62, -.10, z=.03, look=(.6, -.5), wide=1.2, brow=.8, nod=.10 + .05 * s * (u > .5), tilt=-.06, arms=(1.75 + .30 * s, 1.35), blink=lt - 1.0)
        bpy.context.view_layer.update()
        hl, hr = (bpy.data.objects["b_hand.%d" % i].matrix_world.translation for i in (1, -1))
        P.location, P.rotation_euler = hl + Vector((.10, -.16, .02)), (.22, 0, -2.6)
        CP.location, CP.rotation_euler = hr + Vector((-.05, -.05, .08)), (.8 + .5 * s, -.7, .3)
        g = (q[:, 0] + lt * .40) % 1
        p = P.location
        SM.set(np.column_stack([p.x + (.10 + .34 * g) * (q[:, 1] - .5) * 2 + .10 * np.sin(g * 6 + lt * 2) + .06 * s * g, p.y + (.08 + .3 * g) * (q[:, 2] - .5) * 2, p.z + .04 + 1.25 * g]), (.004 + .015 * g) * (1 - g) * (.4 + q[:, 3]) + 1e-5)
        cam((lerp(.85, -.35, ease(u)), lerp(-1.45, -1.20, u), lerp(1.55, 1.25, u)), (.12, .7, lerp(1.02, 1.08, u)), 26, roll=lerp(.08, -.06, u))
        return {}
    return anim


def s_hurry(S, T):
    """They thought a ship was on fire and hurried to it. From the water: the bow comes straight over us, spray to both sides, all lamps on; far behind the camera turns and shows where it goes: to the black column."""
    tick, h = I.sea(.42, look="pre", k=1.7, w=16)
    E = I.trawler()
    SY = W.Dots(1500, (.66, .66, .44), .25, "spr")
    q = np.random.default_rng(3).random((1500, 5))
    VO = I.Volcano((15, 44, 0), 2.2, 10800, 0, 0, cone=False, lit=600)
    K.light("AREA", (6, 1, 4), 520, (1, .72, .40), 2, (0, 8, 1)).visible_glossy = False

    def anim(t, lt, u):
        tick(t)
        VO.act(lt + 5, 1, .85, 0)
        x, y = lerp(-6.2, .4, u), lerp(6.0, 10.5, u)
        yaw = .60
        ride(E, x, y, h, t, .02, yaw, 1.3)
        E.rotation_euler.y -= .10 + .06 * math.sin(lt * 2.6)
        g = (q[:, 0] + lt * 1.1) % 1
        sd = np.sign(q[:, 1] - .5)
        fx = 3.1 - 3.0 * g + .3 * q[:, 4]
        fy = sd * (.25 + 1.6 * g * (.4 + q[:, 2]))
        c, s = math.cos(yaw), math.sin(yaw)
        SY.set(np.column_stack([x + c * fx - s * fy, y + s * fx + c * fy, .15 + 3.4 * g * q[:, 2] - 3.2 * g * g + .3]), (.012 + .035 * q[:, 3]) * (1 - g) + 1e-5)
        cam((lerp(-.3, -3.4, ease(u)), lerp(.6, 2.2, u), lerp(.95, 2.4, u)), (lerp(-4.2, 4.2, ease(u)), lerp(7, 18, u), lerp(1.2, 2.4, u)), lerp(24, 22, u), roll=lerp(.10, -.06, u))
        return {}
    return anim


def s_bow(S, T):
    """These are heroes! And what did they find? Burghi as a figure head on the very tip of the bow, chest out, one hand on the cap, the whistle flying; a wave wets him completely."""
    tick, h = I.sea(.40, look="pre", k=1.9, w=16)
    E = I.trawler()
    b = I.burghi()
    SY = W.Dots(900, (.66, .66, .44), .25, "spr")
    q = np.random.default_rng(3).random((900, 5))
    l = K.light("AREA", (3.5, -1.5, 3.2), 260, (1, .78, .44), 1.4, (.6, 4, 2.2))
    l.visible_glossy = False

    def anim(t, lt, u):
        tick(t)
        ride(E, -2.6, 4.6, h, t, .05, -.35, 1.2)
        bpy.context.view_layer.update()
        p = E.matrix_world @ Vector((3.05, 0, 1.12))
        s = math.sin(lt * 3)
        sp = math.exp(-((u - .62) / .07) ** 2)
        bu(T, t, lt, b, p.x, p.y, .62, z=p.z, look=(.2 * s, .2), wide=.4 + .8 * sp, brow=-.7 + 1.4 * sp, nod=-.12 + .2 * sp, tilt=.06 * s, arms=(2.7, .8 + .2 * s), blink=lt - 1.3)
        g = seg(u, .54, .92)
        a = 6.283 * q[:, 1]
        r = 1.1 * g * (.3 + q[:, 2])
        SY.set(np.column_stack([p.x + .2 + r * np.cos(a), p.y - .2 + r * np.sin(a) * .6, p.z - .3 + (2.6 + 1.4 * q[:, 4]) * g - 3.6 * g * g]), (.010 + .026 * q[:, 3]) * (0 < g < 1) + 1e-5)
        cam((lerp(1.9, .5, ease(u)), lerp(.7, 1.05, u), lerp(1.3, 1.9, u)), (p.x * .7 + .10, p.y, p.z * .6 + lerp(1.35, 1.40, u)), 25, roll=lerp(-.10, .08, u) + .03 * s)
        return {}
    return anim


def s_smell(S, T):
    """A bad smell, and their boat shook for no reason. Ziad on deck with a clothes peg on his nose holds on to the mast with both hands; barrels roll left, roll right; green bubbles rise round the boat."""
    tick, h = I.sea(.20, look="pre", k=1.9, w=16)
    E = I.trawler((0, 0, 0), 1.25)
    z = I.ziad((0, 0, 0), 0)
    z.parent = None
    PG = K.empty("pg", (0, 0, 0))
    for q in (-1, 1):
        K.prim("cube", "pg", A.WOOD(), PG, loc=(q * .013, 0, 0), rot=(0, 0, q * .10), scale=(.008, .040, .011), size=2, bevel=.003)
    K.prim("torus", "pg", A.STEEL(), PG, loc=(0, 0, 0), rot=(0, PI / 2, 0), major_radius=.014, minor_radius=.004, major_segments=20)
    BR = [K.prim("cylinder", "br", A.WOOD(), None, rot=(PI / 2, 0, 0), radius=.17, depth=.40, vertices=30, bevel=.03) for _ in range(3)]
    BB = W.Dots(500, (.42, .62, .16), .25, "bb")
    q_ = np.random.default_rng(3).random((500, 4))
    l = K.light("AREA", (2.4, -2.2, 4.2), 300, (1, .78, .44), 1.4, (0, 2.5, 2))
    l.visible_glossy = False

    def anim(t, lt, u):
        tick(t)
        sh = .035 * math.sin(lt * 23) + .02 * math.sin(lt * 37)
        a = .20 * math.sin(lt * 2.1)
        E.location, E.rotation_euler = (-1.0 + sh * .5, 3.2, .0), (a * .5, 0, 0)
        x, y, zf = .62, 2.75, .86
        z.location, z.rotation_euler = (x + sh, y, zf + (y - 3.2) * math.sin(a * .5)), (0, 0, .15)
        bpy.context.view_layer.update()
        mz = z.matrix_basis.inverted() @ Vector((.27, 2.95, zf + 1.35))
        zi(T, t, z, (mz.x + .02, mz.y - .05, 1.42, -1.2, 1.1), (mz.x - .04, mz.y - .06, 1.18, -1.2, 1.1), 1., yaw=.45 - .5 * seg(u, .3, .5), pitch=.03, brows=.9, lids=.15, blink=lt - .9, wob=.5)
        bpy.context.view_layer.update()
        hm = z.matrix_world @ z.pose.bones["FK-Head"].matrix
        PG.matrix_world = hm @ Matrix.Translation((0, 0, 0))
        PG.location = z.matrix_world @ Vector((0, 0, 0)) + Vector((0, 0, 0))
        nose = nosepos(z)
        PG.location, PG.rotation_euler = nose, (0, .2, .1)
        for i, o in enumerate(BR):
            px = -.4 + .9 * i * .5 + 0
            yy = 2.55 + .18 * i + .55 * math.sin(lt * 2.1 - .5)
            o.location, o.rotation_euler = (-.55 - .42 * i, yy, .98), (0, PI / 2, 0)
            o.rotation_euler = (yy / .17, PI / 2, 0)
        g = (q_[:, 0] + lt * .5) % 1
        BB.set(np.column_stack([-3.5 + 7.5 * q_[:, 1], .9 + .9 * q_[:, 2], -.1 + .75 * g]), (.02 + .05 * q_[:, 3]) * np.sin(PI * g) + 1e-5)
        cam((lerp(-.7, .85, ease(u)), lerp(.05, .85, u), lerp(2.15, 2.35, u)), (.42, 2.9, lerp(2.08, 2.22, u)), 24, roll=.10 * math.sin(lt * 2.1) + sh)
        return {}
    return anim


def nosepos(z):
    """World point of the tip of Ziad's nose."""
    m = z.matrix_world @ z.pose.bones["FK-Head"].matrix
    r = z.pose.bones["FK-Head"].bone.matrix_local
    return m @ (r.inverted() @ Vector((0, -.142, 1.600)))


def s_eggship(S, T):
    """Perhaps it was a ship full of eggs! What he imagines: a round tub of a ship, piled high with giant eggs, fried ones for sails, green steam, and on top Burghi himself as captain."""
    tick, h = I.sea(.26, look="glow", k=1.4, w=16)
    E = K.empty("es", (0, 0, 0))
    V.lathe("es", [(0, -.4), (.7, -.35), (1.25, .10), (1.42, .72), (1.36, .74), (1.15, .2), (0, .1)], A.WOOD(), E, n=80, sx=1.35)
    for z_, r in ((.30, 1.32), (.66, 1.43)):
        K.prim("torus", "es", A.BRASS(), E, loc=(0, 0, z_), scale=(1.35, 1, 1), major_radius=r, minor_radius=.03, major_segments=70)
    q = random.Random(4)
    eg = R.mat("gegg", (.80, .62, .36), .45, bump=.1, bscale=30, sss=.1)
    for i in range(34):
        a, k = q.uniform(0, 6.28), i / 33
        r = 1.05 * (1 - k) ** .7
        K.prim("uv_sphere", "ge", eg, E, loc=(1.35 * r * math.cos(a), r * math.sin(a), .72 + .95 * k), rot=(q.uniform(-1, 1), q.uniform(-1, 1), 0), scale=(.24, .24, .32), segments=40, ring_count=26)
    K.tube("es", [(0, .2, .5), (0, .2, 3.6)], .05, A.WOOD(), E)
    for x, z_, s_ in ((.55, 2.9, .75), (-.55, 2.55, .62)):
        w = K.prim("ico_sphere", "sl", R.mat("egw0", (.86, .80, .62), .4), E, loc=(x, .16, z_), rot=(PI / 2, 0, 0), scale=(s_, s_, .05), subdivisions=5)
        for v in w.data.vertices:
            v.co *= 1 + .12 * math.sin(math.atan2(v.co.y, v.co.x) * 5 + x)
        K.prim("uv_sphere", "sl", R.mat("egy0", (.95, .42, .02), .25), E, loc=(x, .11, z_), scale=(.26 * s_ / .7, .12, .26 * s_ / .7), segments=40, ring_count=26)
    b = I.burghi()
    SM = W.Dots(1500, (.34, .46, .14), .10, "sm")
    q_ = np.random.default_rng(3).random((1500, 5))
    l = K.light("AREA", (3.5, -1.0, 4), 480, (1, .80, .46), 2, (0, 6, 1.8))
    l.visible_glossy = False

    def anim(t, lt, u):
        tick(t)
        s = math.sin(lt * 2.4)
        x = lerp(-.8, .6, u)
        ride(E, x, 6, h, t, .1)
        E.rotation_euler.y += .07 * s
        bpy.context.view_layer.update()
        p = E.matrix_world @ Vector((-.15, -.55, 1.72))
        bu(T, t, lt, b, p.x, p.y, .1 * s, z=p.z - .05, look=(.2, .1), wide=.4, brow=.4, tilt=.07 * s, arms=(2.5 + .2 * s, .9), blink=lt - 1.2)
        g = (q_[:, 0] + lt * .22) % 1
        SM.set(np.column_stack([x + 3.0 * (q_[:, 1] - .5) + 1.4 * g, 6 + 1.6 * (q_[:, 2] - .5), 1.2 + 3.2 * g + .15 * np.sin(g * 9 + 9 * q_[:, 1])]), (.012 + .035 * g) * (1 - g) * (.4 + q_[:, 3]) + 1e-5)
        cam((lerp(2.6, -1.2, ease(u)), lerp(-.6, -.1, u), lerp(1.3, 2.3, u)), (lerp(-.3, .2, u), 6, lerp(1.85, 2.0, u)), 24, roll=lerp(-.07, .07, u))
        return {}
    return anim


def glasses(par=None):
    """Brass binoculars, eye pieces at +y, lenses at -y; the lenses are "gls" with their own material."""
    E = K.empty("bin", (0, 0, 0), par)
    for q in (-1, 1):
        V.lathe("bi", [(.030, .10), (.036, .09), (.036, .02), (.060, -.04), (.066, -.15), (.058, -.155), (.054, -.10), (0, -.098)], A.LEATH(), E, n=40).rotation_euler.x = -PI / 2
        E.children[-1].location.x = q * .072
        for y, r in ((.152, .066), (.03, .042), (-.092, .034)):
            K.prim("torus", "bi", A.BRASS(), E, loc=(q * .072, -y, 0), rot=(PI / 2, 0, 0), major_radius=r, minor_radius=.006, major_segments=40)
    K.prim("cylinder", "bi", A.BRASS(), E, loc=(0, -.02, 0), rot=(PI / 2, 0, 0), radius=.018, depth=.12, vertices=24)
    return E


def s_glasses(S, T):
    """Then they looked through the glasses, and saw no ship... Ziad at the rail lifts brass binoculars; we come so close that both lenses fill the picture, and in them black fingers grow."""
    tick, h = I.sea(.26, look="pre", k=1.8, w=16)
    z = I.ziad((0, 1.5, .0), 0.)
    B = glasses()
    RL = [K.tube("rl", [(-2.5, 1.02, z_), (2.5, 1.02, z_)], r, m_, None) for z_, r, m_ in ((1.0, .035, A.WOOD()), (.6, .014, A.BRASS()))]
    m = K.pbr("lens19", (.30, .12, .03), .05, emit=(.50, .22, .05), es=.7)
    LN = []
    for q in (-1, 1):
        LN.append(K.prim("cylinder", "ln", m, B, loc=(q * .072, -.135, 0), rot=(PI / 2, 0, 0), radius=.057, depth=.004, vertices=40))
    FG = []
    for q in (-1, 1):
        for i in range(5):
            FG.append((K.prim("cone", "fg", A.BLACK(), B, loc=(q * .072 + .017 * (i - 2), -.1385, -.03), radius1=.008, radius2=.001, depth=.06, vertices=8), i, q))
        K.mesh("sw", [(q * .072 + .056 * math.cos(PI + PI * j / 20), -.1382, .056 * math.sin(PI + PI * j / 20) * .62 - .020 * 1) for j in range(21)], [tuple(range(21))], R.mat("lsea", (.012, .06, .045), .2), B, smooth=False)
    I.key(1.5, (0, 1.5, 1.6))

    def anim(t, lt, u):
        tick(t)
        k = ease(seg(u, .06, .24))
        c = Vector((0, 1.20, lerp(1.28, 1.625, k)))
        g = [z.matrix_basis.inverted() @ (c + Vector((q * .115, .02, -.045))) for q in (1, -1)]
        zi(T, t, z, (g[0].x, g[0].y, g[0].z, -1.5, .9), (g[1].x, g[1].y, g[1].z, -1.5, .9), 1., pitch=.02, brows=.5, blink=lt - .6)
        B.location, B.rotation_euler = c + Vector((0, 0, .005 * math.sin(lt * 5))), (lerp(.4, .0, k), 0, .02 * math.sin(lt * 1.3))
        for o, i, q in FG:
            f = seg(u, .42 + .06 * ((i * 2) % 5), .74 + .06 * ((i * 2) % 5))
            o.scale = (1, .3, max(1e-3, (.5 + .28 * ((i * 3) % 4)) * f))
            o.location.z = -.020 + .03 * o.scale[2]
        cam((lerp(.75, .0, ease(u)), lerp(-.55, .66, ease(u)), lerp(1.45, 1.635, u)), (0, 1.3, lerp(1.45, 1.628, u)), lerp(25, 30, u), roll=lerp(.06, -.03, u))
        return {}
    return anim


def s_fingers(S, T):
    """Through the glasses: the two round pictures; one after the other black fingers of ash with white tips shoot out of the grey sea and fall over."""
    tick, h = I.sea(.35, look="lemon", k=.85, w=26)
    VO = I.Volcano((0, 26, -.6), 1.7, 16200, 6400, 0, cone=False, lit=900)
    q = np.random.default_rng(8).random((5200, 5))
    JT = W.Dots(5200, (.040, .032, .024), .0, "jet")
    n = 64
    P, F = [], []
    for sx in (-1, 1):
        for i in range(n):
            a = 2 * PI * i / n
            P.append((sx * .30 + .43 * math.cos(a), 1, .43 * math.sin(a)))
    # the black mask with two round holes that overlap: outline of the union, outer frame
    U = [(.30 + .43 * math.cos(a), .43 * math.sin(a)) for a in np.linspace(-PI + .80, PI - .80, 60)] + [(-.30 + .43 * math.cos(a), .43 * math.sin(a)) for a in np.linspace(.80, 2 * PI - .80, 60)]
    O_ = [(3 * x / max(1e-3, math.hypot(x, z)), 3 * z / max(1e-3, math.hypot(x, z))) for x, z in U]
    k = len(U)
    MK = K.mesh("msk", [(x * .5, 0, z * .5) for x, z in U] + [(x, 0, z) for x, z in O_], [(i, (i + 1) % k, k + (i + 1) % k, k + i) for i in range(k)], K.pbr("mskm", (.001, .001, .001), 1.), None, smooth=False)

    def anim(t, lt, u):
        tick(t)
        VO.act(lt + 2, 1, .55, 0)
        j = np.floor(q[:, 1] * 7)
        t0 = .12 * ((j * 3) % 7)
        f = np.clip(lt * .75 - t0 - .10 * q[:, 0], 0, 2.2)
        an = -.45 + .150 * j
        v = 6.2 + 1.8 * ((j * 5) % 3)
        L_ = f - .55 * q[:, 0] * np.minimum(1, f)
        L_ = np.maximum(0, L_)
        x = np.sin(an) * v * L_ + .30 * (q[:, 2] - .5) * (1 + 2.5 * L_)
        z_ = np.cos(an) * v * L_ * 1.35 - 4.2 * L_ ** 2
        JT.set(np.column_stack([-1.0 + .35 * j + x, 24 + .8 * (q[:, 3] - .5) * (1 + 2 * L_), np.maximum(-1, z_)]), (.05 + .20 * q[:, 4] * (.4 + L_)) * (f > 0) + 1e-5)
        c = Vector((.10 * math.sin(lt * 1.1), 6, 2.5 + .08 * math.sin(lt * 1.7)))
        cam(tuple(c), (lerp(-.5, .4, u), 26, lerp(3.6, 4.6, u)), lerp(38, 42, u), roll=.03 * math.sin(lt * 1.4))
        cm = bpy.context.scene.camera
        bpy.context.view_layer.update()
        MK.matrix_world = cm.matrix_world @ Matrix.Translation((0, 0, -1.0)) @ Matrix.Rotation(-PI / 2, 4, "X") @ Matrix.Scale(36 / cm.data.lens * 1.02, 4)
        return {}
    return anim


def s_boom(S, T):
    """Ziad! The sea itself is exploding! Burghi holds the frying pan before him as a shield; behind him the whole horizon goes up in black and steam; stones plop into the water; a fried egg on his cap."""
    tick, h = I.sea(.45, look="pre", k=1.9, w=16)
    VO = I.Volcano((1.5, 17, -.4), 1.7, 18000, 6000, 900, cone=False, lit=2600)
    b = I.burghi()
    P = pan(None, False)
    RL = K.empty("rl", (0, 1.0, 0))
    K.tube("rl", [(-3, 0, 1.0), (3, 0, 1.0)], .04, A.WOOD(), RL)
    for x in (-1.6, -.55, .55, 1.6):
        K.tube("rl", [(x, 0, .1), (x, 0, 1.0)], .022, A.BRASS(), RL)
    dk = K.prim("cube", "dk", A.WOOD(), None, loc=(0, .1, .0), scale=(4, 1.0, .05), size=2)
    C0 = bpy.data.objects["ocap"]
    w = K.prim("ico_sphere", "eg", R.mat("egw0", (.86, .80, .62), .4), C0, loc=(.05, -.02, .222), scale=(.13, .12, .014), subdivisions=4)
    K.prim("uv_sphere", "eg", R.mat("egy0", (.95, .42, .02), .25), C0, loc=(.05, -.02, .240), scale=(.05, .05, .032), segments=26, ring_count=16)
    I.key(1.5, (0, .4, 1.1))

    def anim(t, lt, u):
        tick(t)
        VO.act(lt + 4, 1, 1.15, 1)
        s = math.sin(lt * 4)
        sh = .02 * math.sin(lt * 29)
        bu(T, t, lt, b, .10 + sh, .42, .12 * s - .10, z=.06, look=(.5 * s, .3), wide=1.3, brow=1., nod=-.06, tilt=.07 * s, arms=(2.3 + .25 * s, 1.55), blink=lt - 1.7)
        bpy.context.view_layer.update()
        p = bpy.data.objects["b_hand.-1"].matrix_world.translation
        P.location, P.rotation_euler = p + Vector((-.02, -.10, .22)), (PI / 2 - .2, PI / 2, 0)
        cam((lerp(-1.0, .85, ease(u)), lerp(-2.0, -1.7, u), lerp(.95, 1.25, u)), (.25, .9, lerp(1.45, 1.55, u)), 22, roll=lerp(-.09, .08, u) + sh)
        return {}
    return anim
