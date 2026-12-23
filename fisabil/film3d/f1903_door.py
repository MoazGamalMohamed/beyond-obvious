"""FILM 19, scene 3: the red door.

Lines: 0 B how does water burn? I want an official explanation! | 1 Z come, let us go down; a hundred and thirty metres under water | 2 B there is a red door, open, on the floor of the sea! | 3 Z it is a long crack, and molten rock comes out of it | 4 B fire in water? It will go out at once! |
5 Z no: when the water touches it, it becomes steam in a moment... and explodes! | (the bell shoots up like a cork) 6 B my cap has flown away! | 7 Z and the smoke reached nine kilometres into the sky! | 8 B and the ash falls, heap upon heap! | 9 Z until her head came out; and the next day there was an island! | 10 B congratulations! It is a girl!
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
SOURCES = [(1, 1, "Wikipedia"), (3, 3, "Environment Agency of Iceland"), (7, 7, "Environment Agency of Iceland"), (9, 9, "Environment Agency of Iceland")]


def shots(T):
    w, e = T.w, T.we
    return [dict(t0=0, f=live(s_formal)), dict(t0=w(1) - .3, f=live(s_dive)), dict(t0=w(2) - .3, f=live(s_door)), dict(t0=w(3) - .3, f=live(s_crack)), dict(t0=w(4) - .3, f=live(s_glass)), dict(t0=w(5) - .3, f=live(s_drop)), dict(t0=e(5) + .3, f=live(s_cork)),
            dict(t0=w(6) - .3, f=live(s_cap)), dict(t0=w(7) - .3, f=live(s_nine)), dict(t0=w(8) - .3, f=live(s_heap)), dict(t0=w(9) - .3, f=live(s_head)), dict(t0=w(10) - .3, f=live(s_girl))]


def s_formal(S, T):
    """How does water burn? I want an official explanation! Burghi in a washing tub on the swell, a long form over the rim into the water, a pen as long as himself; behind him the black column."""
    tick, h = I.sea(.24, look="lemon", k=1.0, w=16)
    VO = I.Volcano((3.5, 22, -.4), 1.7, 14400, 4800, 500, cone=False, lit=900)
    b = I.burghi()
    BT = K.empty("bt", (0, 0, 0))
    V.lathe("bt", [(.0, .02), (.48, .02), (.62, .46), (.66, .47), (.65, .50), (.58, .48), (.46, .06), (0, .06)], A.WOOD(), BT, n=80)
    for z_, r in ((.14, .525), (.36, .600)):
        K.prim("torus", "bt", A.BRASS(), BT, loc=(0, 0, z_), major_radius=r, minor_radius=.014, major_segments=70)
    F = A.Form(.36, 60, 12)
    PN = K.empty("pn", (0, 0, 0))
    K.tube("pn", [(0, 0, -.22), (0, 0, .5)], .020, I.VERM(), PN)
    K.prim("cone", "pn", A.BRASS(), PN, loc=(0, 0, -.27), rot=(PI, 0, 0), radius1=.022, radius2=.002, depth=.10, vertices=20)
    I.key(1.35, (0, 1.6, 1.1))

    def anim(t, lt, u):
        tick(t)
        VO.act(lt + 3, 1, 1., .8)
        hh = float(h(0, 1.8, t))
        s = math.sin(lt * 4.4)
        BT.location, BT.rotation_euler = (0, 1.8, hh - .10), (.05 * math.sin(lt * 2), .07 * math.sin(lt * 1.6), 0)
        bu(T, t, lt, b, 0, 1.84, .05 + .07 * s, z=hh + .02, look=(.4 * s, -.2 + .5 * (u > .5)), wide=.6, brow=-1., nod=.06 * s, tilt=.07 * math.sin(lt * 1.6), arms=(1.5, 1.9 + .5 * s), blink=lt - 1.8)
        F.set(lambda q: ((-.34 + .03 * math.sin(q * 5 + lt), 1.8 - lerp(.30, .82, min(1, q * 1.7)), hh + lerp(1.0, .40, min(1, q * 1.7)) - 1.1 * max(0, q - .6) + .01 * math.sin(q * 14 - lt * 3)), (1, 0, 0)), Vector((0, -.006, .004)))
        bpy.context.view_layer.update()
        PN.location, PN.rotation_euler = bpy.data.objects["b_hand.1"].matrix_world.translation + Vector((0, -.04, .06)), (.5, .5 + .2 * s, 0)
        cam((lerp(1.25, -.85, ease(u)), lerp(-1.05, -.75, u), lerp(1.15, 1.45, u)), (.18, 1.9, lerp(1.0, 1.08, u)), 23, roll=lerp(-.07, .07, u))
        return {}
    return anim


def bellshow(B, b, z, p, t, T, lt, look=(0, 0), **k):
    """Both in the bell: Burghi left, Ziad right behind the window."""
    B.location = p
    bu(T, t, lt, b, p[0] - .30, p[1] - .22, .10, z=p[2] + .07, look=look, arms=(.9, .9), blink=lt - 1.2, **k)
    b.scale = (.80,) * 3
    z.scale = (.74,) * 3
    z.location = (p[0] + .30, p[1] + .05, p[2] + .08)


def s_dive(S, T):
    """Come, let us go down. A brass bell on a chain sinks through green water; a measuring rope with knots slides up past it: twenty, forty... to a hundred and thirty; faces behind the window; the light fades."""
    L.under((.012, .070, .045), 1.25, 40)
    B, b, z = I.bell(None, (0, 0, 0), 1.), I.burghi(), I.ziad((0, 0, 0), .1)
    CH = [K.prim("torus", "chn", A.STEEL(), B, loc=(0, 0, 2.16 + .15 * i), rot=(PI / 2 * (i % 2), 0, 0 if i % 2 else PI / 2), major_radius=.075, minor_radius=.020, major_segments=20) for i in range(40)]
    RP = K.empty("rp", (1.55, 2.3, 0))
    K.tube("rp", [(0, 0, -16), (0, 0, 14)], .022, A.PAPER(), RP)
    for i in range(24):
        K.prim("uv_sphere", "rp", (I.VERM, I.YEL)[i % 2](), RP, loc=(0, 0, -14 + 1.2 * i), radius=.085, segments=24, ring_count=14)
    bb = Q.bubbles(110, ((-3, 3), (1.0, 5), (-1, 5)), 3, .8)
    lp = K.light("POINT", (0, 2.2, 2.4), 60, (1, .74, .38), .1)
    ky = K.light("AREA", (-2.4, -1.4, 3.6), 240, (.62, 1, .72), 1.6, (0, 3, 1.4))
    ky.visible_glossy = False

    def anim(t, lt, u):
        s = math.sin(lt * 1.6)
        bb(lt)
        RP.location.z = 8.5 * u
        p = (.06 * s, 3.0, .75 + .05 * math.sin(lt * 2.3))
        bellshow(B, b, z, p, t, T, lt, (.2 * s, -.7), wide=1., brow=.9)
        B.rotation_euler = (0, .03 * s, .05 * s)
        zi(T, t, z, (.26, -.44, 1.42, -1.7, .3), None, seg(u, .1, .3), yaw=-.15 + .3 * seg(u, .4, .6), pitch=.12, blink=lt - 1.)
        lp.location = (0, 2.45, p[2] + 1.35)
        ky.data.energy = lerp(300, 110, u)
        cam((lerp(-1.6, 1.0, ease(u)), lerp(-1.5, -.6, u), lerp(2.9, 1.2, ease(u))), (.10, 3, lerp(1.75, 1.60, u)), 24, roll=lerp(-.08, .06, u))
        return {}
    return anim


def crack(k=1., seed=3, look=True, x1=26):
    """The floor of the sea with a glowing crack that runs from the camera into the depth. Returns (ground h, glow lights)."""
    if look:
        L.under((.008, .040, .028), .8, 60, ((0, (.12, .018, .002)), (.4, (.012, .035, .025)), (1, (.006, .05, .038))))
    mid = lambda y: .9 * math.sin(y * .33) + .35 * math.sin(y * .9 + 1)
    def h(x, y):
        d = abs(x - mid(y))
        return .55 * math.exp(-((d - .75) / .55) ** 2) - 1.0 * math.exp(-(d / .30) ** 2) + .20 * K.fbm(x * .8, y * .8, seed, 5) + .03 * d * d * .2
    K.terrain("cf", I.LAVA(), (34, 34), 300, lambda a, b: h(a, b + 13), None).location = (0, 13, 0)
    n = 120
    V_ = [(mid(y) + sd * .42, y, -.36 + .05 * math.sin(y * 3)) for y in np.linspace(-3, 30, n) for sd in (-1, 1)]
    K.mesh("mg", V_, [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(n - 1)], K.pbr("mgm", (1, .16, .01), .5, emit=(1, .080, .001), es=1.35 * k), None)
    l = [K.light("POINT", (mid(y), y, .30), e * k, (1, .20, .03), .25) for y, e in ((1, 26), (3.5, 60), (7, 120), (12, 220), (19, 300))]
    return h, mid, l


def s_door(S, T):
    """There is a red door, open, on the floor of the sea! From inside the bell: his black outline with the cap against the round window, and out there in the green dark a red glowing slit that opens and closes like an eye."""
    h, mid, l = crack(1.2)
    B = I.bell(None, (0, 0, 0), 1.)
    b = I.burghi()
    bb = Q.bubbles(90, ((-3, 3), (3, 9), (-1, 4)), 5, .9)
    K.light("POINT", (-.1, -.3, 4.2), 16, (1, .70, .36), .1)

    def anim(t, lt, u):
        bb(lt)
        s = math.sin(lt * 5)
        z0 = lerp(3.0, 2.0, ease(u))
        B.location, B.rotation_euler = (0, 0, z0), (0, .02 * s, PI)
        bu(T, t, lt, b, lerp(-.62, -.40, ease(u)), .22, PI - .45, z=z0 + .03, look=(.4, -.2), wide=1.2, brow=.9, nod=.04 * s, tilt=.05 * s, arms=(2.3, 1.1 + .2 * s), blink=lt - 1.2)
        for i, o in enumerate(l):
            o.data.energy = (26, 60, 120, 220, 300)[i] * 3.0 * (1 + .25 * math.sin(lt * 6 + i))
        cam((lerp(.50, .22, u), lerp(-.74, -.62, u), z0 + lerp(1.25, 1.12, u)), (lerp(-.02, .08, u), 3, z0 + lerp(.40, .10, u)), 16, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_crack(S, T):
    """It is a long crack, and molten rock comes out of it. A flight low over the fiery ribbon; to both sides pillows of lava swell up, glow, get a black skin and crack open again."""
    h, mid, l = crack(1.1)
    PL = []
    q = random.Random(5)
    hs = K.pbr("plh", (.9, .10, .01), .6, emit=(1, .055, .0005), es=.72)
    for i in range(26):
        y = 1.6 + .62 * i
        sd = 1 if i % 2 else -1
        x = mid(y) + sd * q.uniform(.62, 1.25)
        e = K.empty("pl", (x, y, h(x, y) - .06))
        r = q.uniform(.22, .46)
        K.prim("ico_sphere", "pl", hs, e, scale=(r * .97, r * 1.25, r * .77), subdivisions=4)
        o = K.prim("ico_sphere", "pl", I.LAVA(), e, scale=(r, r * 1.29, r * .80), subdivisions=5)
        me = o.data
        kill = [f.index for f in me.polygons if K.fbm(f.center.x * 2.1 + i, f.center.y * 2.1, f.center.z * 2.1, 3) > .19]
        import bmesh
        bm = bmesh.new()
        bm.from_mesh(me)
        bm.faces.ensure_lookup_table()
        bmesh.ops.delete(bm, geom=[bm.faces[k] for k in kill], context="FACES")
        bm.to_mesh(me)
        bm.free()
        PL.append((e, y, q.uniform(0, 6)))
    bb = W.Dots(900, (.40, .62, .42), .22, "bb")
    d = np.random.default_rng(3).random((900, 4))

    def anim(t, lt, u):
        for i, o in enumerate(l):
            o.data.energy = (26, 60, 120, 220, 300)[i] * 1.3 * (1 + .25 * math.sin(lt * 6 + i))
        y0 = lerp(-1.6, 5.2, u)
        for e, y, p in PL:
            k = ease(min(1, max(0, (y0 + 8.5 - y) / 3.0)))
            e.scale = (max(.02, k) * (1 + .04 * math.sin(lt * 3 + p)),) * 3
        g = (d[:, 0] + lt * .35) % 1
        yy = -1 + 20 * d[:, 1]
        bb.set(np.column_stack([.9 * np.sin(yy * .33) + .35 * np.sin(yy * .9 + 1) + .5 * (d[:, 2] - .5) * (1 + 2 * g), yy, -.2 + 3.4 * g]), (.006 + .022 * d[:, 3]) * np.sin(PI * g) + 1e-5)
        cam((mid(y0) + lerp(.55, -.45, ease(u)), y0, lerp(1.25, .85, u)), (mid(y0 + 4), y0 + 4, lerp(.10, .25, u)), 21, roll=lerp(-.14, .12, u))
        return {}
    return anim


def s_glass(S, T):
    """Fire in water? It will go out at once! In the bell Burghi drops a glowing coal from tongs into a glass of water, sure of himself; it hisses, dances, the glass begins to jump."""
    K.world((.030, .045, .032), 1)
    pl = R.mat("gl_p", (.05, .15, .085), .55, bump=.3, bscale=9, col2=(.03, .10, .055), cscale=2)
    for i in range(18):
        a = PI * (i + .5) / 18
        K.prim("cube", "gw", pl, None, loc=(-3.0 * math.cos(a), .6 + 2.6 * math.sin(a), 1.4), rot=(0, 0, PI / 2 - a), scale=(.25, .03, 1.6), size=2, bevel=.012)
    K.prim("cylinder", "gf", A.WOOD(), None, loc=(0, .6, -.03), radius=3.2, depth=.05, vertices=70)
    for z_ in (.35, 2.3):
        K.prim("torus", "gb", I.GOLD(), None, loc=(0, .6, z_), scale=(1, .87, 1), major_radius=2.95, minor_radius=.035, major_segments=90)
    for x in (-1.5, 1.5):
        K.prim("torus", "gb", I.GOLD(), None, loc=(x, 2.80, 1.5), rot=(PI / 2, 0, -.5 * x / 1.5), major_radius=.36, minor_radius=.05, major_segments=60)
        K.prim("cylinder", "gb", K.pbr("sea_h", (.01, .10, .07), .2, emit=(.01, .12, .075), es=1.), None, loc=(x, 2.82, 1.5), rot=(PI / 2, 0, -.5 * x / 1.5), radius=.35, depth=.01, vertices=50)
    I.post((0, .85, 0), lamp=True)
    b = I.burghi()
    GL = K.empty("gl", (.10, .62, .742))
    gm = K.pbr("glss", (.75, .90, .70), .04, alpha=.22, coat=1.)
    V.lathe("gl", [(.13, 0), (.14, .34), (.145, .345), (.135, .34), (.125, .01), (0, .01)], gm, GL, n=60)
    V.lathe("wt", [(0, .012), (.122, .012), (.130, .26), (0, .262)], K.pbr("wtr", (.10, .42, .26), .02, alpha=.35), GL, n=60)
    CO = K.prim("ico_sphere", "co", K.pbr("coal", (1, .20, .02), .7, emit=(1, .09, .002), es=1.6), GL, radius=.055, subdivisions=3)
    CL = K.light("POINT", (0, 0, 0), 3, (1, .28, .05), .05, parent=CO)
    TG = [K.tube("tg", [(0, 0, 0), (.02, 0, .16), (.10, 0, .34)], .008, A.STEEL(), None) for _ in range(2)]
    BB = W.Dots(420, (.80, .86, .60), .25, "bb", GL)
    ST = W.Dots(700, (.62, .60, .42), .12, "st", GL)
    q = np.random.default_rng(3).random((700, 4))
    I.key(1.25, (0, .8, 1.1))

    def anim(t, lt, u):
        k = seg(u, .30, .42)
        hot = seg(u, .42, .60)
        j = hot * .018 * math.sin(lt * 41)
        GL.location = (.10 + j, .62, .742 + abs(j))
        CO.location = (0, 0, lerp(.62, .07 + .012 * math.sin(lt * 20) * hot, k * k))
        CL.data.energy = 5 * (1 + .3 * math.sin(lt * 17))
        s = math.sin(lt * 3)
        bu(T, t, lt, b, -.12, 1.42, .05, z=.10, look=(.35, -.7), wide=.2 + 1.1 * hot, brow=-.5 + 1.4 * hot, nod=.10, tilt=.05 * s, arms=(1.45 + .35 * (1 - k), .7 + 1.4 * hot), blink=lt - 1.3)
        bpy.context.view_layer.update()
        p = CO.matrix_world.translation if k <= 0 else Vector((.10, .62, 1.38))
        for sd, o in zip((-1, 1), TG):
            o.location, o.rotation_euler = p + Vector((sd * (.052 + .05 * (k > 0)), 0, 0)), (-.5, sd * -.02, 0)
        f = q[:420, 0]
        g = (f + lt * 1.6) % 1
        BB.set(np.column_stack([.10 * (q[:420, 1] - .5) * 2, .10 * (q[:420, 2] - .5) * 2, .05 + .21 * g]), (.003 + .010 * q[:420, 3]) * (hot > 0) * hot + 1e-5)
        g = (q[:, 0] + lt * .7) % 1
        ST.set(np.column_stack([.12 * (q[:, 1] - .5) * (1 + 2 * g), .12 * (q[:, 2] - .5) * (1 + 2 * g), .27 + .75 * g]), hot * (.004 + .012 * g) * (1 - g) + 1e-5)
        cam((lerp(-.9, .55, ease(u)), lerp(-1.45, -1.05, u), lerp(1.35, 1.20, u)), (.0, .9, lerp(1.10, 1.06, u)), 26, roll=lerp(-.05, .06, u))
        return {}
    return anim


def s_drop(S, T):
    """When water touches it, it becomes steam in a moment, and explodes! A small round drop of water with eyes walks up to the glowing rock, touches it with one finger... and swells to a white giant ball that fills the picture."""
    h, mid, l = crack(1.0, 7)
    RK = K.empty("hr", (.62, 2.6, .55))
    o = K.prim("ico_sphere", "hr", K.pbr("hrh", (.9, .10, .01), .6, emit=(1, .055, .0005), es=.72), RK, radius=.62, subdivisions=5)
    o2 = K.prim("ico_sphere", "hr", I.LAVA(), RK, radius=.635, subdivisions=6)
    import bmesh
    for ob in (o, o2):
        for v in ob.data.vertices:
            c = v.co.normalized()
            v.co *= 1 + .22 * K.fbm(c.x * 1.6, c.y * 1.6, c.z * 1.6, 4)
    bm = bmesh.new()
    bm.from_mesh(o2.data)
    bmesh.ops.delete(bm, geom=[f for f in bm.faces if K.fbm(f.calc_center_median().x * 3, f.calc_center_median().y * 3, f.calc_center_median().z * 3, 3) > .10], context="FACES")
    bm.to_mesh(o2.data)
    bm.free()
    D_ = K.empty("wd", (-.9, 2.2, .75))
    wm = K.pbr("wdm", (.10, .46, .30), .05, coat=1., alpha=.72, sss=.1, emit=(.05, .20, .12), es=.4)
    bd = K.prim("ico_sphere", "wd", wm, D_, radius=.24, subdivisions=5)
    for v in bd.data.vertices:
        z_ = v.co.z / .24
        if z_ > .2:
            f = (z_ - .2) / .8
            v.co = Vector((v.co.x * (1 - .55 * f), v.co.y * (1 - .55 * f), v.co.z + .13 * f * f))
    EY = []
    for q in (-1, 1):
        e = K.empty("we", (q * .085, -.205, .06), D_)
        K.prim("uv_sphere", "wd", A.CREAM(), e, scale=(.066, .040, .074), segments=30, ring_count=18)
        EY.append(K.prim("uv_sphere", "wd", A.BLACK(), e, loc=(0, -.032, 0), scale=(.028, .013, .034), segments=22, ring_count=14))
    MO = K.prim("uv_sphere", "wd", A.BLACK(), D_, loc=(0, -.232, -.06), scale=(.026, .010, .010), segments=20, ring_count=12)
    AR = K.tube("wa", [(0, 0, 0), (.12, 0, .02), (.24, 0, 0)], .022, wm, D_, [1, .9, .8])
    ST = W.Dots(7000, (.78, .72, .52), .35, "st")
    d = np.random.default_rng(3).random((7000, 5))
    th, cz = 6.283 * d[:, 0], 2 * d[:, 1] - 1
    dr = np.column_stack([np.sqrt(1 - cz ** 2) * np.cos(th), np.sqrt(1 - cz ** 2) * np.sin(th), cz])
    K.light("AREA", (-2.2, -.8, 3.0), 110, (.70, 1, .74), 1.0, (-.5, 2.3, .8)).visible_glossy = False

    def anim(t, lt, u):
        for i, o in enumerate(l):
            o.data.energy = (26, 60, 120, 220, 300)[i] * (1 + .25 * math.sin(lt * 6 + i))
        k = ease(seg(u, .05, .42))
        x = lerp(-1.25, -.42, k)
        hop = abs(math.sin(lt * 7)) * .07 * (k < 1)
        sw = seg(u, .56, .74)
        sz = 1 + 1.0 * sw + .06 * math.sin(lt * 50) * (0 < sw < 1)
        D_.location = (x, 2.2, .72 + hop)
        D_.scale = (sz * (1 + .3 * hop), sz * (1 + .3 * hop), sz * (1 - .8 * hop) if u < .78 else 1e-3) if u < .78 else (1e-3,) * 3
        for p in EY:
            p.location.x = .022 * (1 if u < .5 else math.sin(lt * 30) * .4)
            p.scale = (.028 * (1 - .4 * sw), .013, .034 * (1 - .4 * sw))
        MO.scale = (.026, .010, .010 + .05 * sw)
        rch = ease(seg(u, .40, .50))
        A.pts(AR, [(.20, -.06, -.02), (.24 + .10 * rch, -.08, .0), (.28 + .26 * rch, -.06, .04 * rch)])
        g = seg(u, .77, 1)
        r = 3.6 * (1 - (1 - g) ** 2.2)
        ST.set(np.array([x + .15, 2.15, .85]) + dr * (r * (.35 + .65 * d[:, 2:3] ** .5)), (.02 + .13 * d[:, 3] * (.2 + g)) * (g > 0) + 1e-5)
        cam((lerp(-.75, -.10, ease(u)), lerp(.15, -.15, u), lerp(1.05, 1.0, u)), (lerp(-.55, .0, ease(u)), 2.3, lerp(.82, .86, u)), 27, roll=lerp(-.06, .05, u))
        return {}
    return anim


def s_cork(S, T):
    """The bell shoots out of the sea like a cork, on a black jet, turns over in the air; drops as large as heads."""
    tick, h = I.sea(.45, look="lemon", k=1.1, w=20)
    B = I.bell(None, (0, 0, 0), 1.)
    JT = W.Dots(15000, (.045, .036, .026), .0, "jt")
    SP = W.Dots(9000, (.70, .74, .50), .25, "sp")
    d = np.random.default_rng(3).random((15000, 5))
    K.light("AREA", (-4, -1, 6), 700, (1, .82, .50), 2, (0, 7, 3)).visible_glossy = False

    def anim(t, lt, u):
        tick(t)
        v = max(0, lt - .18)
        z = -2.6 + 9.4 * v - 3.0 * v * v if lt > .18 else -2.6
        B.location, B.rotation_euler = (.25 * v, 7, max(-2.6, z)), (1.5 * v, .9 * v, .5 * v)
        a = 6.283 * d[:, 1]
        f = d[:, 0]
        top = max(0, z + .2) * 1.04
        zz = top * f ** .7
        r = (.35 + .9 * (1 - f) * min(1, v) + .25 * v) * np.sqrt(d[:, 2])
        JT.set(np.column_stack([.25 * v * f + r * np.cos(a), 7 + r * np.sin(a), zz]), (.035 + .085 * d[:, 3]) * (v > .22) + 1e-5)
        q = d[:9000]
        g = np.clip(v * 1.0 - .25 * q[:, 0], 0, 3)
        a = 6.283 * q[:, 1]
        vr = 1.0 + 2.8 * q[:, 2]
        SP.set(np.column_stack([vr * g * np.cos(a), 7 + vr * g * np.sin(a), (4.5 + 4.0 * q[:, 4]) * g - 4.4 * g * g]), (.010 + .040 * q[:, 3] ** 3) * (g > 0) + 1e-5)
        cam((lerp(-1.8, -.6, u), lerp(-.4, -.9, u), lerp(1.0, 1.4, u)), (.1, 7, 1.0 + .62 * max(0, min(z, 6))), 21, roll=lerp(.08, -.10, u))
        return {}
    return anim


def s_cap(S, T):
    """My cap has flown away! The bell floats upside down like a bowl, Burghi stands in it, bare headed, both hands on the screw on his head, looks up; the cap whirls away into the sky, smaller and smaller."""
    tick, h = I.sea(.28, look="lemon", k=1.1, w=16)
    B = I.bell(None, (0, 0, 0), .78)
    b = I.burghi(False)
    CP = I.officer(None, 1.)
    VO = I.Volcano((-6, 26, -.4), 1.7, 12600, 4000, 400, cone=False, lit=900)
    I.key(1.4, (0, 2.2, 1.3))

    def anim(t, lt, u):
        tick(t)
        VO.act(lt + 5, 1, 1, .8)
        hh = float(h(0, 2.4, t))
        s = math.sin(lt * 2.2)
        B.location, B.rotation_euler = (0, 2.4, hh + 1.05), (PI + .10 * s, .08 * math.sin(lt * 1.7), PI)
        k = seg(u, .02, .9)
        bu(T, t, lt, b, 0, 2.35, .08 * s, z=hh + .10, look=(lerp(0, .6, k), 1.), wide=1.2, brow=1., nod=-.30, tilt=.08 * s, arms=(2.95, 2.95), blink=lt - 1.9)
        CP.location = (.10 + 2.4 * k ** 1.4, 2.4 + 3.6 * k, hh + 1.75 + 2.4 * k ** .8)
        CP.rotation_euler = (.6 * math.sin(lt * 5), .6 * math.cos(lt * 5), lt * 7)
        cam((lerp(-1.2, -.35, ease(u)), lerp(-1.0, -1.4, u), lerp(.95, .80, u)), (lerp(.05, .45, u), 2.5, lerp(1.35, 1.90, u)), 23, roll=lerp(-.08, .08, u))
        return {}
    return anim


def s_nine(S, T):
    """And the smoke reached nine kilometres into the sky! Up along the column, through one floor of cloud, a second, past a small propeller plane, up to where the sky turns dark; and there the cap is still flying."""
    A.air("sea", 1.1)
    n = 12000
    AS = W.Dots(n, (.085, .068, .050), .0, "ash")
    d = np.random.default_rng(3).random((n, 6))
    CL = W.Dots(5200, (.78, .76, .58), .22, "cl")
    c = np.random.default_rng(5).random((5200, 5))
    P = np.column_stack([-26 + 52 * c[:, 0], 14 + 34 * c[:, 1], np.where(c[:, 2] < .5, 9.5, 21) + 1.1 * (c[:, 3] - .5) + .8 * np.sin(c[:, 0] * 40) * np.sin(c[:, 1] * 22)])
    P = P[(np.hypot(P[:, 0], P[:, 1] - 30) > 5.0)]
    CL2 = W.Dots(len(P), (.78, .76, .58), .22, "cl2")
    CL2.set(P, .35 + .75 * c[:len(P), 4])
    CL.set(np.zeros((5200, 3)) - 99, 1e-5)
    PL = K.empty("pl", (0, 0, 0))
    K.prim("uv_sphere", "pl", A.CREAM(), PL, scale=(1.5, .24, .26), segments=40, ring_count=20)
    K.prim("cube", "pl", I.VERM(), PL, loc=(.25, 0, .10), scale=(.30, 1.9, .03), size=2, bevel=.02)
    K.prim("cube", "pl", I.VERM(), PL, loc=(-1.3, 0, .28), scale=(.18, .04, .30), size=2, bevel=.02)
    K.prim("cube", "pl", I.VERM(), PL, loc=(-1.3, 0, .10), scale=(.16, .60, .02), size=2, bevel=.01)
    PR = [K.prim("cube", "pl", A.BRASS(), PL, loc=(.62, y, .08), scale=(.012, .33, .03), size=2) for y in (-.8, .8)]
    CP = I.officer(None, 1.5)
    ky = K.light("AREA", (-8, 4, 20), 5200, (1, .86, .60), 8, (0, 30, 16))
    ky.visible_glossy = False

    def anim(t, lt, u):
        g = (d[:, 0] + lt * .10) % 1
        a = 6.283 * d[:, 1] + 1.5 * g
        cap = np.clip((g - .80) / .20, 0, 1)
        r = (1.1 + 1.9 * g + 5.5 * cap ** .7) * np.sqrt(d[:, 2]) * (1 + .22 * np.sin(g * 34 + 3 * a))
        AS.set(np.column_stack([r * np.cos(a), 30 + r * np.sin(a), -1 + 33 * g ** .92 - 1.0 * cap ** 2 * d[:, 4]]), (.30 + .55 * d[:, 3]) * (1 + .5 * g))
        k = ease(u)
        z0 = lerp(3.0, 27.5, k)
        ky.location.z = z0 + 8
        PL.location, PL.rotation_euler = (lerp(-9, 8, seg(u, .25, .95)), 19, 16.5), (.12, 0, .05)
        for p in PR:
            p.rotation_euler.x = lt * 40
        CP.location, CP.rotation_euler = (lerp(3.6, 1.6, u), lerp(8, 6.4, u) + 1, 27.6 + .3 * math.sin(lt * 2)), (.5 * math.sin(lt * 3), .5, lt * 5)
        cam((lerp(-5, 2.6, u), lerp(1, -1, u), z0), (0, 30, z0 + lerp(6.0, .5, k)), lerp(22, 25, u), roll=lerp(-.08, .06, u))
        return {}
    return anim


def s_heap(S, T):
    """And the ash falls, heap upon heap! The sea cut open like an aquarium: under the green surface the black heap grows layer by layer from the bottom; ash sinks like snow; Burghi above in his tub shovels some off his head."""
    A.air("lemon", 1.0)
    n = 90
    WA = K.pbr("aqw", (.020, .22, .13), .06, alpha=.30, coat=1.)
    K.prim("cube", "aq", WA, None, loc=(0, 8, 1.15), scale=(6.6, 3.0, 2.65), size=2, bevel=.05)
    TP = M.sheet("tp", 70, 30, lambda a, b: (0, 0, 0), K.pbr("aqt", (.04, .30, .19), .08, coat=1.), None)
    X, Y = np.meshgrid(np.linspace(-6.6, 6.6, 70), np.linspace(5, 11, 30))
    K.prim("cube", "aq", I.TUFF(), None, loc=(0, 8, -1.75), scale=(6.7, 3.05, .30), size=2, bevel=.05)
    HP = M.sheet("hp", 110, 60, lambda a, b: (0, 0, 0), I.LAVA(), None)
    U_, W_ = np.meshgrid(np.linspace(-6.3, 6.3, 110), np.linspace(5.15, 10.8, 60))
    rr = np.hypot(U_ / 1.25, W_ - 8)
    ns = np.array([[K.fbm(x * .9, y * .9, 4, 4) for x in np.linspace(-6.3, 6.3, 110)] for y in np.linspace(5.15, 10.8, 60)])
    AS = W.Dots(5200, (.040, .034, .027), .0, "as")
    d = np.random.default_rng(3).random((5200, 5))
    b = I.burghi(False)
    BT = K.empty("bt", (0, 0, 0))
    V.lathe("bt", [(.0, .02), (.48, .02), (.62, .46), (.66, .47), (.65, .50), (.58, .48), (.46, .06), (0, .06)], A.WOOD(), BT, n=80)
    SH = K.empty("sh", (0, 0, 0))
    K.tube("sh", [(0, 0, -.35), (0, 0, .45)], .018, A.WOOD(), SH)
    K.prim("cube", "sh", A.STEEL(), SH, loc=(0, 0, -.45), scale=(.10, .014, .13), size=2, bevel=.012)
    HD = K.prim("ico_sphere", "hd", I.LAVA(), bpy.data.objects["b_head"], loc=(0, .02, .50), scale=(.24, .22, .16), subdivisions=4)
    K.light("AREA", (-3, -2, 6), 700, (1, .84, .54), 2.4, (0, 7, 2.5)).visible_glossy = False
    K.light("AREA", (3, 0, 1), 260, (.55, 1, .70), 2, (0, 8, .5)).visible_glossy = False

    def anim(t, lt, u):
        g = (d[:, 0] + lt * .16) % 1
        hgt = lerp(.7, 4.9, u)
        Z = -1.5 + hgt * np.exp(-(rr / (1.6 + .9 * u)) ** 2) * (1 + .10 * np.sin(rr * 5 - 1)) + .22 * ns * (.4 + u) + .2
        A.put(HP, np.column_stack([U_.ravel(), W_.ravel(), Z.ravel()]))
        wv = .06 * np.sin(X * 2.2 + t * 2) + .05 * np.sin(Y * 3 - t * 2.4 + X)
        A.put(TP, np.column_stack([X.ravel(), Y.ravel(), (3.80 + wv).ravel()]))
        z_ = 9 - 11 * g
        a = 6.283 * d[:, 1]
        r = (1.0 + 2.6 * np.clip((3.8 - z_) / 5, 0, 1)) * np.sqrt(d[:, 2])
        x = r * np.cos(a) * 1.2
        y = 8 + np.clip(r * np.sin(a), -2.8, 2.8)
        fl = -1.3 + hgt * np.exp(-(np.hypot(x / 1.25, y - 8) / (1.6 + .9 * u)) ** 2)
        AS.set(np.column_stack([x, y, np.maximum(z_, fl)]), (.018 + .05 * d[:, 3]) * (z_ > fl - .2) + 1e-5)
        s = math.sin(lt * 4.5)
        q = 3.80 + .07 * math.sin(t * 2)
        BT.location, BT.rotation_euler = (3.6, 5.8, q - .12), (0, .06 * s, 0)
        bu(T, t, lt, b, 3.6, 5.82, -.45, z=q, look=(-.5, .5), wide=.6, brow=-.6, tilt=.08 * s, arms=(1.2 + .5 * s, 1.9), blink=lt - .9)
        bpy.context.view_layer.update()
        SH.location, SH.rotation_euler = bpy.data.objects["b_hand.1"].matrix_world.translation, (.3, .8 + .5 * s, 0)
        cam((lerp(2.6, -1.0, ease(u)), lerp(-3.8, -4.4, u), lerp(4.1, 2.9, u)), (lerp(1.2, .3, u), 8, lerp(2.7, 2.2, u)), 25, roll=lerp(.05, -.04, u))
        return {}
    return anim


def s_head(S, T):
    """Until her head came out. The sea boils white in one place; a black tip lifts out, water runs off it; two eyes, still shut; they open, surprised by the light; the first breath: a puff."""
    tick, h = I.sea(.16, look="lemon", k=1.15, w=14)
    BY = I.Baby((0, 5, -2), 1.9)
    FO = W.Dots(9000, (.78, .80, .58), .25, "fo")
    SM = W.Dots(1800, (.13, .105, .075), .0, "sm")
    d = np.random.default_rng(3).random((9000, 5))
    G = I.Gulls(5, I.circle(5, (0, 7, 4.2), (2, 5), .5, .5), .8)
    K.light("AREA", (-2.6, .5, 4.2), 420, (1, .84, .52), 1.6, (0, 5, 1)).visible_glossy = False

    def anim(t, lt, u):
        tick(t)
        G.act(t)
        k = ease(seg(u, .06, .50))
        BY.E.location.z = lerp(-2.4, -.28, k) + .04 * math.sin(lt * 9) * (k < 1)
        pf = seg(u, .68, .92)
        BY.act(lt, (.5 * math.sin(lt * 2.6) * (u > .62), .5), ease(seg(u, .54, .64)), .9 * math.sin(PI * pf), .8 * math.sin(PI * seg(u, .60, .76)))
        a = 6.283 * d[:, 1]
        rr = 1.9 * lerp(.35, .92, k)
        g = (d[:, 0] + lt * .9) % 1
        r = rr * (1 + .45 * d[:, 2]) + .3 * g
        FO.set(np.column_stack([r * np.cos(a), 5 + r * np.sin(a) * .9, .02 + .55 * (1 - .6 * k) * np.sin(PI * g) * d[:, 3]]), (.006 + .016 * d[:, 4]) * (1 - .4 * k) + 1e-5)
        q = d[:1800]
        g = np.clip(pf * 1.9 - .8 * q[:, 0], 0, 1)
        r = (.10 + .75 * g) * np.sqrt(q[:, 2])
        a = 6.283 * q[:, 1]
        z0 = BY.E.location.z + 1.40
        SM.set(np.column_stack([r * np.cos(a) + .5 * g, 5 + r * np.sin(a), z0 + 2.0 * g ** .7 + .3 * r * np.sin(a * 2)]), (.02 + .07 * q[:, 3]) * (g > 0) * (1 - g ** 3) + 1e-5)
        cam((lerp(-1.6, .5, ease(u)), lerp(.10, .5, u), lerp(.75, 1.15, u)), (0, 5, lerp(.55, 1.05, u)), 25, roll=lerp(-.07, .05, u))
        return {}
    return anim


def s_girl(S, T):
    """Congratulations! It is a girl! Burghi in a rowing boat with a huge bunch of yellow flowers, throws the island a yellow bow; it lands on her crater; she smiles; confetti of small paper cuttings."""
    tick, h = I.sea(.16, look="lemon", k=1.15, w=14)
    BY = I.Baby((1.05, 4.4, -.22), 1.5)
    BT = L.rowboat((0, 0, 0), 0, 1., (.05, .24, .13))
    b = I.burghi()
    BW = K.empty("bw", (0, 0, 0))
    for q in (-1, 1):
        K.prim("uv_sphere", "bw", I.YEL(), BW, loc=(q * .20, 0, .04), rot=(0, q * -.35, 0), scale=(.20, .07, .13), segments=36, ring_count=20)
        K.prim("cone", "bw", I.YEL(), BW, loc=(q * .13, 0, -.13), rot=(0, q * .5, 0), scale=(1, .35, 1), radius1=.09, radius2=.03, depth=.26, vertices=30)
    K.prim("uv_sphere", "bw", mat_or(), BW, loc=(0, -.02, .03), scale=(.075, .075, .085), segments=26, ring_count=16)
    FL = K.empty("flw", (0, 0, 0))
    r_ = random.Random(3)
    for i in range(15):
        a, k = i * 2.4, .035 + .013 * i
        x, y = k * math.cos(a), k * math.sin(a) * .8
        K.tube("fl", [(x * .2, y * .2, -.22), (x, y, .05 + .05 * (i % 3))], .006, I.GREEN(), FL)
        K.prim("uv_sphere", "fl", (I.YEL, A.CREAM, I.VERM)[i % 3](), FL, loc=(x, y, .08 + .05 * (i % 3)), scale=(.050, .050, .038), segments=20, ring_count=12)
        K.prim("uv_sphere", "fl", A.LEATH(), FL, loc=(x, y - .02, .11 + .05 * (i % 3)), radius=.018, segments=14, ring_count=10)
    CF = [W.Dots(130, c, .2, "cf%d" % i) for i, c in enumerate(((.95, .55, .03), (.75, .75, .50), (.10, .42, .10)))]
    d = np.random.default_rng(3).random((390, 5))
    I.key(1.5, (0, 3, 1.2))

    def anim(t, lt, u):
        tick(t)
        hh = float(h(-1.1, 3.0, t))
        s = math.sin(lt * 4)
        BT.location, BT.rotation_euler = (-1.1, 3.0, hh - .06), (.05 * s, .04 * math.sin(lt * 2), .10)
        k = seg(u, .34, .58)
        bu(T, t, lt, b, -.95, 3.0, .55, z=hh + .06, look=(.7, .1), wide=.7, brow=.8, tilt=.06 * s, nod=-.05, arms=(2.0 + .8 * math.sin(PI * seg(u, .28, .44)), 1.5 + .2 * s), blink=lt - 1.5)
        bpy.context.view_layer.update()
        p0, p1 = bpy.data.objects["b_hand.1"].matrix_world.translation + Vector((0, -.05, .12)), Vector((1.05, 4.25, -.22 + 1.5 * .84))
        BW.location = p0.lerp(p1, k) + Vector((0, 0, 1.7 * k * (1 - k) * 1.6))
        BW.rotation_euler = (0, 2 * PI * k + .10 * (1 if k >= 1 else 0), 0)
        FL.location, FL.rotation_euler = bpy.data.objects["b_hand.-1"].matrix_world.translation + Vector((0, -.06, .06)), (.35, -.2, 0)
        FL.scale = (1.5,) * 3
        BY.act(lt, (-.7, .5 * (1 - k)), 1., .8 * seg(u, .58, .66), .9 * math.exp(-((u - .60) / .04) ** 2))
        g = np.clip(lt * .55 - .25 * d[:, 0] - .15, 0, 9)
        X = np.column_stack([-2.4 + 5.4 * d[:, 1] + .25 * np.sin(g * 5 + 9 * d[:, 2]), 2.2 + 2.6 * d[:, 2], 3.7 - 1.25 * g + .10 * np.sin(g * 9)])
        for i, o in enumerate(CF):
            o.set(X[i * 130:(i + 1) * 130], (.012 + .014 * d[i * 130:(i + 1) * 130, 3]) * (X[i * 130:(i + 1) * 130, 2] > .1) + 1e-5)
        cam((lerp(-1.7, .55, ease(u)), lerp(-.75, -.45, u), lerp(1.05, 1.45, u)), (.08, 3.6, lerp(1.0, 1.10, u)), 24, roll=lerp(-.06, .06, u))
        return {}
    return anim


def mat_or():
    return R.mat("i_or", (.90, .24, .01), .5, coat=.3)
