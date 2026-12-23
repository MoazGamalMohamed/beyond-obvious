"""FILM 17, scene 6: the bat.

Lines: 0 B and how do we photograph the inside of a mountain of ice? | 1 Z like the bat: it cries, then listens to the echo | 2 B I cry well! ice! | (echo; a little snow falls on his head) 3 Z not like that; we send a radar pulse, then we receive it when it returns |
4 B and who walked with this device over the ice? | 5 Z a team of scientists; and the first name on the study was the name of a student! | 6 B a student uncovered a secret a whole century old? | 7 Z yes; her name is Jessica Badgeley |
8 B and I am still looking for my glasses! | 9 Z come and look at the picture; this bright line... | 10 B it is... a vein! the ice has veins!
"""
import math
import random

try:
    import bpy
    import cast as C
    import clinic as M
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
    from mathutils import Matrix, Vector
    from m001_knock import HANG, cam, hands, live
    seg, ease, lerp = K.seg, K.ease, K.lerp
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
SOURCES = [(1, 1, "UAF 2017"), (3, 3, "UAF 2017"), (5, 5, "UAF 2017"), (7, 7, "UAF 2017")]


def shots(T):
    w, e = T.w, T.we
    return [dict(t0=0, f=live(s_night)), dict(t0=w(1) - .3, f=live(s_bat)), dict(t0=w(2) - .3, f=live(s_shout)), dict(t0=w(3) - .3, f=live(s_pulse)), dict(t0=w(4) - .3, f=live(s_prints)), dict(t0=w(5) - .3, f=live(s_team)), dict(t0=w(6) - .3, f=live(s_cake)),
            dict(t0=w(7) - .3, f=live(s_name)), dict(t0=w(8) - .3, f=live(s_lost)), dict(t0=w(9) - .3, f=live(s_screen)), dict(t0=w(10) - .3, f=live(s_vein))]


def ground(seed=1):
    h = lambda x, y: .35 * K.fbm(x * .10, y * .10, seed, 4) + .05 * K.fbm(x * .9, y * .9, seed + 3, 3)
    K.terrain("ice", M.SNOW(), (60, 60), 200, lambda x, y: h(x, y + 20), None).location = (0, 20, 0)
    K.terrain("mt", R.mat("mtn", (.035, .085, .058), .85, bump=.9, bscale=1.6, col2=(.26, .40, .29), cscale=.45), (150, 26), 260,
              lambda x, y: -1.2 + 11 * max(0, 1 - abs(y) / 13) ** 1.1 * (.35 + .9 * K.ridge(x * .07, y * .07, seed, 6)) + .8 * K.fbm(x * .4, y * .4, seed, 5), None).location = (0, 56, 0)
    return h


class Radar:
    """Two long yellow aerials on skis, like two wings, with a box and a lamp between them."""

    def __init__(self, loc=(0, 0, 0), rot=0.):
        E = self.E = K.empty("rd", loc)
        E.rotation_euler.z = rot
        for s in (-1, 1):
            K.tube("rd", [(s * .25, 0, .30), (s * 1.0, .05, .44), (s * 1.7, .10, .30)], .035, M.YEL(), E)
            for x in (.7, 1.2, 1.65):
                K.tube("rd", [(s * x, -.35, .37), (s * x, .45, .37)], .016, M.BRASS(), E)
            K.tube("rd", [(s * .22, -.62, .16), (s * .22, -.50, .05), (s * .22, .55, .04)], .030, M.WOOD(), E)
        K.prim("cube", "rd", M.REDB(), E, loc=(0, .05, .30), scale=(.26, .32, .16), size=2, bevel=.04)
        K.prim("uv_sphere", "rd", M.AMBER(6.), E, loc=(0, -.10, .52), radius=.05, segments=20, ring_count=12)
        K.prim("cylinder", "rd", M.BRASS(), E, loc=(0, -.28, .32), rot=(PI / 2, 0, 0), radius=.09, depth=.02, vertices=40)


def rings(n, col, es=2.):
    m = K.pbr("rg%.2f" % col[0], col, .4, emit=(col[0], col[1] * .62, col[2] * .2) if col[0] > .5 else col, es=es * .55)
    return [K.prim("torus", "rg", m, None, major_radius=1, minor_radius=.012, major_segments=90, minor_segments=8) for _ in range(n)]


def s_night(S, T):
    """And how do we photograph the inside of a mountain of ice? Green light waves over a white plain; Ziad and Burghi, small, drag two yellow wings on skis over the glacier; Burghi's wheel leaves one line."""
    M.air("night", 1.6)
    h = ground()
    au = M.aurora(es=.55)
    rd = Radar()
    b = M.burghi()
    z = M.ziad((0, 0, 0), 0)
    K.light("AREA", (-5, 4, 6), 900, (1, .74, .40), 3, (0, 8, .8)).visible_glossy = False
    K.light("AREA", (6, 4, 6), 700, (.30, 1, .55), 3, (0, 8, .8)).visible_glossy = False
    RP = [K.tube("rp", [(0, 0, 0)] * 3, .012, M.LEATH()) for _ in range(2)]
    T1 = K.mesh("tr", [(0, 0, 0)] * 160, [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(79)], R.mat("trk", (.05, .16, .11), .9), None)

    def anim(t, lt, u):
        au(t)
        y = lerp(10.5, 6.8, u)
        s = math.sin(lt * 7)
        rd.E.location, rd.E.rotation_euler = (.3, y + 1.9, h(.3, y + 1.9) + .02), (0, .03 * s, 0)
        z.location = (.95, y, h(.95, y) + .03 * abs(s))
        zi(T, t, z, (.12, -.25, 1.0, -1.2, .4), (-.10, .28, 1.05, -1.2, .4), 1., lean=.16, blink=lt - 1.3)
        bu(T, t, lt, b, -.35, y - .1, .15, z=h(-.35, y), look=(.7, .2), wide=.4, tilt=.08 * s, arms=(1.2 + .2 * s, .9), blink=lt - 2.0)
        for c, x in zip(RP, (-.35, .95)):
            for q, v in zip(c.data.splines[0].bezier_points, ((x, y + .15, h(x, y) + .75), ((x + .3) / 2, y + .9, h(.3, y) + .42), (.3, y + 1.55, h(.3, y) + .30))):
                q.co = v
        v = []
        for i in range(80):
            yy = y + .1 + 26 * i / 79
            v += [(-.41, yy, h(-.41, yy) + .012), (-.29, yy, h(-.29, yy) + .012)]
        T1.data.vertices.foreach_set("co", np.array(v, np.float32).ravel())
        T1.data.update()
        cam((lerp(-2.4, 1.5, ease(u)), lerp(4.6, 2.4, u), lerp(2.6, .9, ease(u))), (.3, lerp(11.5, 9, u), lerp(1.5, 1.5, u)), 24, roll=lerp(.08, -.05, u))
        return {}
    return anim


def s_bat(S, T):
    """Like the bat: it cries, then it listens to the echo. A furry bat with ears like sails hangs upside down in an amber cave, opens its mouth: gold rings fly to a moth; from the moth small green rings come back into its ears; it grins."""
    K.world((.035, .022, .010), 1)
    H_.gradient((0, 9, -3), (30, 14), [(0, (.10, .035, .008)), (.5, (.34, .16, .03)), (1, (.07, .10, .05))], .9)
    rk = R.mat("cav", (.17, .085, .030), .9, bump=.9, bscale=2.2, col2=(.08, .045, .018), cscale=.8)
    for s in (0, 1):
        for i in range(34):
            q = random.Random(i + 50 * s)
            x, y = q.uniform(-4.5, 4.5), q.uniform(.8, 6)
            if s:
                V.lathe("st", [(0, 3.4), (.45, 3.4), (.22, 2.7), (.05, 1.9 + q.uniform(-.3, .5)), (0, 1.8)], rk, None, n=26).location = (x, y, q.uniform(-.3, .9) - .10 * (abs(x) < 1.4))
            else:
                V.lathe("st", [(.5, -1.5), (.26, -.7), (.05, q.uniform(-.2, .5)), (0, .52)], rk, None, n=26).location = (x, y, -.35)
    B = K.empty("bt", (-.75, 0, 2.25))
    fu = R.mat("btf", (.20, .085, .025), .95, bump=1.2, bscale=36, col2=(.12, .05, .018), cscale=8)
    mb = R.mat("btm", (.36, .12, .035), .5, sss=.2)
    K.prim("uv_sphere", "bt", fu, B, loc=(0, 0, -.62), scale=(.21, .18, .27), segments=50, ring_count=30)
    HD = K.empty("bh", (0, -.05, -.98), B)
    K.prim("uv_sphere", "bt", fu, HD, scale=(.19, .17, .17), segments=50, ring_count=30)
    K.prim("uv_sphere", "bt", mb, HD, loc=(0, -.16, .02), scale=(.075, .05, .05), segments=30, ring_count=18)
    MO = K.prim("uv_sphere", "bt", M.BLACK(), HD, loc=(0, -.165, .085), scale=(.06, .03, .03), segments=30, ring_count=18)
    for s in (-1, 1):
        K.tube("bt", [(s * .06, 0, -.38), (s * .07, 0, -.1), (s * .05, 0, .10)], .018, mb, B)
        K.mesh("ear", [(s * .05, -.04, -.10), (s * .17, -.02, -.02), (s * .30, -.05, -.32), (s * .18, -.08, -.44), (s * .15, .02, -.22)], [(0, 1, 4), (1, 2, 4), (2, 3, 4), (3, 0, 4)], mb, HD).modifiers.new("t", "SOLIDIFY").thickness = .012
        K.prim("uv_sphere", "bt", M.CREAM(), HD, loc=(s * .075, -.145, -.045), scale=(.050, .035, .055), segments=26, ring_count=16)
        K.prim("uv_sphere", "bt", M.BLACK(), HD, loc=(s * .070, -.175, -.040), radius=.022, segments=20, ring_count=12)
        K.mesh("wg", [(s * .17, 0, -.80), (s * .30, -.05, -.35), (s * .62, -.02, -.20), (s * .58, 0, -.72), (s * .42, .02, -1.0), (s * .22, -.04, -.95)], [(0, 1, 2, 3, 4, 5)], mb, B, smooth=False).modifiers.new("t", "SOLIDIFY").thickness = .01
    K.tube("rf", [(-2.5, 0, 2.36), (-.75, 0, 2.34), (1.5, .2, 2.5)], .06, M.WOOD())
    ML = K.empty("ml", (0, 0, 0))
    K.prim("uv_sphere", "ml", R.mat("mol", (.62, .44, .16), .9, bump=.6, bscale=30), ML, scale=(.05, .09, .05), segments=26, ring_count=16)
    MW = []
    for s in (-1, 1):
        e = K.empty("mw", (s * .03, 0, .02), ML)
        K.mesh("mw", [(0, .08, 0), (s * .26, .14, 0), (s * .22, -.10, 0), (0, -.06, 0)], [(0, 1, 2, 3)], R.mat("mow", (.78, .56, .22), .7, sss=.2), e, smooth=False)
        MW.append((e, s))
    G1, G2 = rings(7, (1, .56, .08), 1.8), rings(5, (.12, .85, .26), 1.6)
    M.key(1.1, (-.4, 0, 1.4))

    def anim(t, lt, u):
        s = math.sin(lt * 3)
        B.rotation_euler = (0, .07 * s, .35)
        on = max(0, math.sin(lt * 7))
        cry, hear = seg(u, .12, .2) - seg(u, .52, .6), seg(u, .56, .64)
        MO.scale = (.045 + .02 * cry, .03, .015 + .045 * cry * (.6 + .4 * on))
        mp = Vector((1.15 + .12 * math.sin(lt * 2.3), .1, 1.45 + .12 * math.sin(lt * 3.1)))
        ML.location, ML.rotation_euler = mp, (.4, 0, .8 + .4 * s)
        for e, sd in MW:
            e.rotation_euler.y = -sd * (.4 + .9 * math.sin(lt * 26))
        a = B.matrix_basis @ Vector((0, -.25, -.93))
        d = (mp - a).to_track_quat("Z", "Y").to_euler()
        for i, o in enumerate(G1):
            f = (lt * .9 + i / 7) % 1
            o.location, o.rotation_euler, o.scale = a.lerp(mp, f), d, ((.05 + .28 * f) * (cry > .3) + 1e-4,) * 3
        for i, o in enumerate(G2):
            f = (lt * .9 + i / 5) % 1
            o.location, o.rotation_euler, o.scale = mp.lerp(a + Vector((0, 0, -.1)), f), d, ((.04 + .16 * f) * (u > .42) * (1 - .3 * hear) + 1e-4,) * 3
        cam((lerp(-1.6, .7, ease(u)), lerp(-3.3, -2.8, u), lerp(1.0, 1.7, u)), (.15, .1, 1.45), 26, roll=lerp(-.10, .06, u))
        return {}
    return anim


def s_shout(S, T):
    """I cry well! Ice! Burghi shouts at the wall through a huge horn from a gramophone; the wall answers; a load of snow falls on his cap: only two eyes look out of the heap."""
    M.air("night", 1.8)
    G = M.Glacier(red=False)
    b = M.burghi()
    HN = K.empty("hn", (0, 0, 0))
    V.lathe("hn", [(.03, 0), (.05, .2), (.10, .45), (.24, .66), (.40, .74), (.39, .75), (.22, .68), (.085, .46), (.035, .2)], M.BRASS(), HN, n=70)
    sm = R.mat("snw", (.66, .80, .60), .9, bump=.4, bscale=9, sss=.2)
    SN = [(K.prim("ico_sphere", "sn", sm, None, radius=1, subdivisions=3), random.Random(i)) for i in range(34)]
    SN = [(o, q.uniform(-.30, .30), q.uniform(-.22, .26), q.uniform(.10, .24), q.uniform(0, .12)) for o, q in SN]
    yb = G.wall(0, 1.) - 1.9
    M.key(1.1, (0, yb, 1.2))
    G1 = rings(6, (1, .56, .08), 1.2)
    te = T.we(2)

    def anim(t, lt, u):
        s = math.sin(lt * 22) * (t < te)
        f0 = te + .35
        k = seg(t, f0, f0 + .45)
        bu(T, t, lt, b, 0, yb, lerp(-1.0, -.25, seg(t, te, te + .3)), look=(0, lerp(.2, .9, seg(t, te, te + .3)) * (t < f0 + .2)), wide=.8 + .4 * k, brow=.9 - 1.7 * k, tilt=.03 * s, nod=-.16 * (t < te), arms=(lerp(2.0, .8, k), lerp(2.0, .8, k)), blink=t - f0 - 1.0 if t > f0 else 9)
        bpy.context.view_layer.update()
        H = bpy.data.objects["b_head"].matrix_world
        g = seg(t, te + .1, te + .6)
        HN.location = H @ Vector((0, -.33, -.10)) + Vector((-.3 * g, -.2 * g, -1.0 * g * g))
        HN.rotation_euler = (PI / 2 - .1 + .8 * g, 0, lerp(-1.0, -.5, g))
        hw = H.translation
        for o, x, y, r, d in SN:
            q = seg(t, f0 + d, f0 + d + .32)
            z1 = hw.z + .22 + .30 * (1 - (x / .36) ** 2 - (y / .36) ** 2) - r * .5
            o.location, o.scale = (hw.x + x, hw.y + y + .03, lerp(z1 + 3.2, z1, q * q)), (r * (q > 0) + 1e-4, r * (q > 0) + 1e-4, r * .8 * (q > 0) + 1e-4)
        for i, o in enumerate(G1):
            f = (lt * 1.5 + i / 6) % 1
            a = -1.0 + PI
            o.location = (0 + math.sin(-1.0) * (.9 + 1.4 * f), yb - math.cos(1.0) * (.9 + 1.4 * f), 1.25 + .25 * f)
            o.rotation_euler, o.scale = (PI / 2, 0, -1.0), ((.30 + .45 * f) * (t < te and lt > .5) + 1e-4,) * 3
        cam((lerp(-1.4, .5, ease(u)), yb - lerp(3.2, 2.7, u), lerp(.9, 1.5, u)), (-.08, yb, 1.22), 25, roll=lerp(-.09, .05, u))
        return {}
    return anim


def cutaway():
    """The glacier cut open like a cake: surface at z = 0, the bed of rock at -3.6, in the ice faint layers, deep down a flat pocket of brine. Returns nothing."""
    K.world((.018, .035, .025), 1)
    H_.gradient((0, 16, 0), (60, 26), [(0, (.01, .025, .018)), (.55, (.02, .09, .06)), (.75, (.05, .24, .12)), (1, (.02, .07, .05))], .9)
    q = np.linspace(0, 1, 640)
    v = np.linspace(0, 1, 256)[:, None]
    a = np.zeros((256, 640, 4))
    lay = np.zeros((256, 640))
    for i in range(26):
        z = .08 + .9 * i / 26 + .018 * np.sin(q * 7 + i * .4) + .01 * np.sin(q * 23 + i)
        lay += np.exp(-((v - z) / .0045) ** 2) * (.35 + .65 * ((i * 7) % 5) / 4)
    dp = 1 - v
    a[..., 0], a[..., 1], a[..., 2], a[..., 3] = .015 + .05 * lay + .04 * v, .13 + .24 * v + .16 * lay, .09 + .15 * v + .11 * lay, 1
    m = M.picture("cut", a, .85, False)
    M.sheet("ct", 60, 12, lambda x, y: (-8 + 16 * x, .0, lerp(-3.6 + .25 * math.sin(x * 9) + .12 * math.sin(x * 31), .05 * math.sin(x * 14), y)), m)
    K.terrain("top", M.SNOW(), (16.2, 6), 80, lambda x, y: .05 * math.sin((x + 8) / 16 * 14) + .05 * K.fbm(x, y, 2, 3) * min(1, y + 3), None).location = (0, 3, 0)
    rk = R.mat("bed", (.12, .065, .028), .9, bump=1., bscale=3, col2=(.05, .035, .02), cscale=.8)
    K.mesh("bd", [p for i in range(80) for p in ((-8 + 16 * i / 79, -.02, -3.6 + .25 * math.sin(i / 79 * 9) + .12 * math.sin(i / 79 * 31)), (-8 + 16 * i / 79, -.02, -6))], [(2 * i, 2 * i + 2, 2 * i + 3, 2 * i + 1) for i in range(79)], rk, None)


def s_pulse(S, T):
    """Not like that. We send a radar pulse, then we receive it when it returns. The ice is cut open like a cake; from the yellow wings on top gold half rings run down through the green layers; at a hidden thing they turn green and run back up; a lamp blinks."""
    cutaway()
    rd = Radar((0, .35, .04), PI / 2)
    z = M.ziad((-1.15, .5, .02), .5)
    b = M.burghi()
    m1, m2 = K.pbr("p1", (.6, .16, .005), .4, emit=(1, .30, .008), es=1.), K.pbr("p2", (.20, .55, .05), .4, emit=(.32, 1, .06), es=.8)
    n = 60
    A1 = [K.tube("pu", [(0, 0, 0)] * n, .022, m1) for _ in range(5)]
    A2 = [K.tube("pu", [(0, 0, 0)] * n, .022, m2) for _ in range(5)]
    K.tube("th", [(-.9, -.03, -2.55), (0, -.03, -2.40), (1.1, -.03, -2.6)], .07, K.pbr("brn", (.5, .10, .005), .2, emit=(1, .20, .005), es=.8), None, [.4, 1.4, 1.2, .4])
    lm = K.light("POINT", (0, .1, .8), 1, (1, .6, .2), .1)
    M.key(1.3, (0, .4, 1.0))

    def arc(c, x, z0, r, k, up=False):
        for i, p in enumerate(c.data.splines[0].bezier_points):
            a = lerp(-1.0, 1.0, i / (n - 1))
            p.co = (x + r * math.sin(a), -.06, z0 + (r * math.cos(a) if up else -r * math.cos(a)))
        c.data.bevel_depth = .022 * k

    def anim(t, lt, u):
        for i, c in enumerate(A1):
            f = (lt * .55 + i * .2) % 1
            arc(c, 0, -.05, 2.35 * f + .05, (1 - .5 * f) * (u > .12) * (f < .99) + 1e-3)
        for i, c in enumerate(A2):
            f = (lt * .55 + i * .2) % 1
            arc(c, 0, -2.38, 2.3 * f + .05, (1 - .6 * f) * (u > .42) + 1e-3, True)
        lm.data.energy = 1 + 70 * (u > .55) * max(0, math.sin(lt * 9))
        k = ease(seg(u, .0, .35))
        zi(T, t, z, (.30, -.42, 1.05, -1.6, .3), None, 1., brows=.4, yaw=.1, pitch=.15, blink=lt - 2.4)
        bu(T, t, lt, b, 1.15, .35, .25, look=(-.4, -.7), wide=.7, brow=-.2, nod=.25, arms=(.9, 1.1), blink=lt - 1.6)
        cam((lerp(-1.0, .8, ease(u)), lerp(-4.2, -6.4, k), lerp(1.0, -.2, k)), (0, 0, lerp(.7, -.75, k)), 26, roll=lerp(.05, -.05, u))
        return {}
    return anim


def s_prints(S, T):
    """And who walked with this device over the ice? Burghi, snow still on his cap, on his belly over a foot print with his mirror as a lens; the prints go on in a long row up to the horizon under the green light."""
    M.air("night", 1.8)
    h = ground(4)
    au = M.aurora(es=.5)
    b = M.burghi()
    dk = R.mat("ftp", (.06, .20, .13), .9)
    for i in range(46):
        y = 2.0 + .62 * i
        x = .55 + .17 * (-1) ** i + .9 * math.sin(y * .10)
        e = K.empty("ft", (x, y, h(x, y) + .006))
        e.rotation_euler.z = -.09 * math.cos(y * .1)
        for yy, r, l in ((.09, .070, .115), (-.10, .055, .065)):
            K.prim("uv_sphere", "ft", dk, e, loc=(0, yy, 0), scale=(r, l, .012), segments=26, ring_count=12)
    for s in (-1, 1):
        K.mesh("sk", [p for i in range(100) for p in ((.55 + s * .42 + .9 * math.sin((1.6 + .3 * i) * .10) - .03, 1.6 + .3 * i, h(.55 + s * .42, 1.6 + .3 * i) + .014), (.55 + s * .42 + .9 * math.sin((1.6 + .3 * i) * .10) + .03, 1.6 + .3 * i, h(.55 + s * .42, 1.6 + .3 * i) + .014))], [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(99)], dk, None)
    K.light("AREA", (-3, -1, 4), 420, (1, .74, .40), 2, (.1, 3, .4)).visible_glossy = False
    K.light("AREA", (4, 1, 3), 260, (.30, 1, .55), 2, (.1, 3, .4)).visible_glossy = False
    LN = K.empty("ln", (0, 0, 0))
    K.prim("torus", "ln", M.BRASS(), LN, major_radius=.17, minor_radius=.018, major_segments=70)
    K.prim("cylinder", "ln", K.pbr("lnz", (.85, 1, .78), .02, coat=1., alpha=.15), LN, radius=.165, depth=.012, vertices=70)
    K.tube("ln", [(-.18, 0, 0), (-.44, 0, .04)], .02, M.WOOD(), LN)

    def anim(t, lt, u):
        au(t)
        y = lerp(2.3, 3.0, u)
        s = math.sin(lt * 5)
        bu(T, t, lt, b, -.35, y, .75, z=h(-.35, y), look=(.6, -.8 + .9 * seg(u, .6, .75)), wide=.8, brow=-.3, nod=.45 - .45 * seg(u, .6, .75), tilt=.07 * s, arms=(1.35, 1.0), blink=lt - 1.2)
        LN.location, LN.rotation_euler = (.42 + .10 * s, y - .06, h(.4, y) + .42), (.35, .25, .1 * s)
        cam((lerp(1.6, .2, ease(u)), lerp(-.6, .2, u), lerp(.55, 1.9, u)), (.25, lerp(3.4, 4.6, u), lerp(.65, .75, u)), 24, roll=lerp(.09, -.05, u))
        return {}
    return anim


def s_team(S, T):
    """A team of scientists; and the first name on the study was the name of a student. A row of five parkas with head lamps pulls a sledge through driving snow over a ridge, from left to right; the first of them, in yellow, holds the lamp high and stops."""
    M.air("night", 1.7)
    h = ground(7)
    au = M.aurora(es=.5)
    PK = [M.Parka((0, 0, 0), PI / 2, c, s) for c, s in (((.70, .40, .02), 1.), ((.05, .24, .13), 1.06), ((.45, .06, .012), .98), ((.36, .20, .08), 1.1), ((.05, .30, .28), 1.02))]
    LP = []
    for p in PK:
        o = K.prim("uv_sphere", "lp", M.AMBER(8.), p.H, loc=(0, -.135, .285), radius=.030, segments=20, ring_count=12)
        LP.append(K.light("SPOT", (0, -.18, .285), 120, (1, .76, .40), .03, (0, -4, -.8), p.H, 38, .6))
    SL = K.empty("sl", (0, 0, 0))
    for s in (-1, 1):
        K.tube("sl", [(-.8, s * .25, .24), (-.62, s * .25, .05), (.8, s * .25, .05)], .025, M.WOOD(), SL)
    for i in range(4):
        q = random.Random(i)
        K.prim("cube", "sl", (M.REDB(), M.YEL(), M.CANV(), M.WOOD())[i], SL, loc=(-.45 + .3 * i, 0, .26 + .05 * (i % 2)), rot=(0, 0, q.uniform(-.1, .1)), scale=(.14, .22, .16), size=2, bevel=.03)
    LN = K.empty("ln", (0, 0, 0))
    V.lathe("ln", [(0, 0), (.07, 0), (.08, .02), (.06, .04), (.065, .18), (.02, .23), (0, .24)], M.AMBER(5.), LN, n=30)
    l = K.light("POINT", (0, 0, .12), 60, (1, .62, .24), .08, None, LN)
    K.light("AREA", (-4, 0, 5), 420, (.35, 1, .60), 3, (0, 7, 1)).visible_glossy = False
    K.light("AREA", (5, 3, 4), 420, (1, .70, .34), 2, (0, 7, 1)).visible_glossy = False
    SN = W.Dots(520, (.85, 1, .80), .4, "sn")
    A = np.random.default_rng(3).random((520, 4))

    def anim(t, lt, u):
        au(t)
        k = seg(u, 0, .72)
        x0 = lerp(-.4, 2.0, k)
        ph = lt * 5.5
        for i, p in enumerate(PK):
            x = x0 - 1.15 * i
            y = 7 + .15 * math.sin(i * 2)
            stop = 1 - ease(seg(u, .66, .76))
            p.z0 = h(x, y)
            p.E.location = (x, y, p.z0)
            p.E.rotation_euler.z = lerp(PI / 2, .55, ease(seg(u, .68, .82))) if i == 0 else PI / 2
            p.walk(ph + i * 1.3, .15 + .85 * stop)
            p.H.rotation_euler = (.12 * math.sin(lt * 2 + i), 0, .25 * math.sin(lt * 1.3 + i * 2) * (i > 0))
            a = math.sin(ph + i * 1.3)
            p.arm(-1, (-.30, -.16 + .16 * a, .80))
            if i:
                p.arm(1, (.30, -.16 - .16 * a, .80))
        g = ease(seg(u, .60, .80))
        PK[0].arm(1, (.40, -.24, lerp(1.05, 1.80, g)))
        bpy.context.view_layer.update()
        LN.location = PK[0].E.matrix_world @ Vector((.40, -.25, lerp(.75, 1.50, g)))
        l.data.energy = 60 + 90 * g
        xs = x0 - 6.2
        SL.location, SL.rotation_euler = (xs, 7, h(xs, 7)), (0, .03 * math.sin(lt * 6), PI)
        f = (lt * .8 + A[:, 0]) % 1
        SN.set(np.column_stack([-7 + 14 * f, 1.5 + 9 * A[:, 1], 4.4 * A[:, 2] - .8 * f + .2 * np.sin(lt * 5 + A[:, 3] * 9)]), .008 + .016 * A[:, 3])
        cam((lerp(-2.6, 1.6, ease(u)), lerp(1.2, 3.0, ease(u)), lerp(.8, 1.5, u)), (lerp(-1.8, 1.45, ease(u)), 7, lerp(1.4, 1.35, u)), 24, roll=lerp(-.07, .05, u))
        return {}
    return anim


def s_cake(S, T):
    """A student uncovered a secret a whole century old? A birthday cake of ice for the riddle: three floors, a hundred candles, a red run from the top; Burghi blows at it; one candle after the other goes out with a thread of smoke."""
    M.air("night", 1.4)
    ground(2)
    au = M.aurora(es=.5)
    CK = K.empty("ck", (0, 2.6, .35))
    V.lathe("ck", [(0, 0), (1.15, 0), (1.17, .42), (1.08, .50), (.80, .50), (.80, .90), (.73, .97), (.46, .97), (.46, 1.32), (.40, 1.38), (0, 1.38)], R.mat("ckm", (.36, .66, .46), .35, coat=.6, bump=.35, bscale=5, sss=.3), CK, n=120)
    V.lathe("ck", [(1.6, -.4), (1.45, 0), (0, .001)], M.SNOW(), CK, n=80)
    for i in range(9):
        a = i * .70 - 2.6
        p = [(r * math.cos(a), r * math.sin(a), z) for r, z in ((.25, 1.39), (.45, 1.38), (.485, 1.25), (.50, 1.38 - random.Random(i).uniform(.15, .38)))]
        K.tube("rd", p, .055, M.RED(), CK, [1.2, 1, 1, .8])
    K.prim("cylinder", "rd", M.RED(), CK, loc=(0, 0, 1.385), radius=.40, depth=.03, vertices=70)
    CD = []
    fm = M.AMBER(9.)
    i = 0
    for r, z, n in ((.99, .50, 48), (.62, .97, 32), (.28, 1.40, 20)):
        for j in range(n):
            a = 2 * PI * j / n + .05
            e = K.empty("cd", (r * math.cos(a), r * math.sin(a), z), CK)
            K.prim("cylinder", "cd", (M.YEL(), M.CREAM(), M.REDB())[j % 3], e, loc=(0, 0, .09), radius=.016, depth=.18, vertices=14)
            f = V.lathe("fl", [(0, 0), (.012, .012), (.016, .03), (.006, .062), (0, .075)], fm, e, n=14)
            f.location.z = .19
            CD.append((f, math.cos(a), i))
            i += 1
    lt_ = K.light("POINT", (0, 2.6, 2.6), 160, (1, .62, .22), .7)
    b = M.burghi()
    M.key(1., (-1.2, 2, 1.2))
    SM = W.Dots(160, (.42, .50, .38), .1, "sm")
    A = np.random.default_rng(2).random((160, 4))
    AIR = W.Dots(60, (.80, 1, .78), .3, "ar")

    def anim(t, lt, u):
        au(t)
        g = seg(u, .55, .98)
        s = math.sin(lt * 3)
        bu(T, t, lt, b, -1.75, 2.15, .95, look=(.6, .2), wide=.9 - .6 * (g > 0), brow=-.5 + 1.4 * (g > 0), tilt=.05 * s, nod=.10 * (g > 0), arms=(1.3, 1.1), blink=lt - 1.6)
        for f, c, i in CD:
            on = (c + 1) / 2 > g * 1.05 - .02
            w = 1 + .18 * math.sin(lt * 17 + i * 2.1)
            f.scale = (on + 1e-3, on + 1e-3, w * on + 1e-3)
            f.rotation_euler.y = .10 * math.sin(lt * 9 + i) + .6 * (g > 0)
        lt_.data.energy = 160 * (1 - .75 * g)
        q = (lt * .6 + A[:, 0]) % 1
        x = -1 + 2 * g * A[:, 1]
        yy = (A[:, 2] - .5) * 2 * np.sqrt(np.clip(1 - x * x, 0, 1))
        rr = np.hypot(x, yy)
        SM.set(np.column_stack([x + .4 * q, 2.6 + yy, .35 + np.where(rr > .8, .7, np.where(rr > .46, 1.15, 1.6)) + .8 * q]), .028 * (1 - q) * (g > .05))
        q = (lt * 2.6 + A[:60, 0]) % 1
        AIR.set(np.column_stack([-1.45 + 1.6 * q, 2.2 + .35 * q + .3 * q * (A[:60, 1] - .5), 1.05 + .7 * q * (A[:60, 2] - .3)]), .010 * (g > 0) * (1 - q))
        cam((lerp(1.6, -.5, ease(u)), lerp(-1.6, -1.1, u), lerp(2.9, 1.9, u)), (-.30, 2.6, 1.10), 25, roll=lerp(.08, -.05, u))
        return {}
    return anim


def s_name(S, T):
    """Yes; her name is Jessica Badgeley. The figure in the yellow parka stands on the ridge, back to us, the lamp high; behind her the ice under her tracks begins to glow: a branching gold line runs from her feet through the whole glacier."""
    M.air("night", 1.3)
    h = ground(9)
    au = M.aurora(4, es=.65)
    P = M.Parka((0, 6, 0), PI - .25, (.70, .40, .02))
    P.z0 = h(0, 6)
    P.walk(0, 0)
    LN = K.empty("ln", (0, 0, 0))
    V.lathe("ln", [(0, 0), (.07, 0), (.08, .02), (.06, .04), (.065, .18), (.02, .23), (0, .24)], M.AMBER(6.), LN, n=30)
    l = K.light("POINT", (0, 0, .12), 90, (1, .62, .24), .08, None, LN)
    gm = K.pbr("vg", (.5, .12, .005), .4, emit=(1, .27, .006), es=1.25)
    BR = []

    def grow(p, a, ln, w, t0, d):
        pts = [Vector(p)]
        q = random.Random(int(ln * 991 + d * 7 + a * 100))
        for i in range(12):
            a += q.uniform(-.30, .30)
            n = pts[-1] + Vector((math.sin(a), math.cos(a), 0)) * ln / 12
            n.z = h(n.x, n.y) + .02
            pts.append(n)
            if d < 3 and i in (4, 8):
                grow(n, a + (.75 if i == 4 else -.75), ln * .6, w * .62, t0 + .22 * i / 12, d + 1)
        c = K.tube("vn", pts, w, gm)
        c.data.bevel_factor_mapping_end = "SPLINE"
        BR.append((c, t0))
    grow((0, 6.3, h(0, 6.3)), .1, 24, .05, .12, 0)
    grow((.3, 6.4, h(0, 6.3)), .95, 13, .04, .18, 1)
    grow((-.3, 6.4, h(0, 6.3)), -.95, 13, .04, .18, 1)
    K.light("AREA", (-4, 1, 5), 330, (.35, 1, .60), 2, (0, 6, 1)).visible_glossy = False
    K.light("AREA", (4, 3, 3), 260, (1, .70, .34), 2, (0, 6, 1)).visible_glossy = False
    SN = W.Dots(300, (.85, 1, .80), .4, "sn")
    A = np.random.default_rng(3).random((300, 4))

    def anim(t, lt, u):
        au(t)
        k = ease(seg(u, .0, .2))
        P.arm(1, (.36, -.22, lerp(1.2, 1.85, k)))
        P.arm(-1, (-.30, -.05, .76))
        P.H.rotation_euler = (-.10, 0, .25 * math.sin(lt * .9))
        bpy.context.view_layer.update()
        LN.location = P.E.matrix_world @ Vector((.36, -.23, lerp(.90, 1.55, k)))
        for c, t0 in BR:
            c.data.bevel_factor_end = max(.001, ease(seg(u, t0, t0 + .40)))
        f = (lt * .5 + A[:, 0]) % 1
        SN.set(np.column_stack([-6 + 12 * f, 1 + 9 * A[:, 1], 4.5 * A[:, 2] - .5 * f]), .006 + .012 * A[:, 3])
        cam((lerp(-1.6, .9, ease(u)), lerp(2.3, .4, ease(u)), lerp(1.2, 3.6, ease(u))), (lerp(0, .1, u), lerp(6, 9.5, u), lerp(1.5, 1.7, u)), 25, roll=lerp(-.07, .05, u))
        return {}
    return anim


def s_lost(S, T):
    """And I am still looking for my glasses! Burghi throws everything out of a chest: a sock, a trumpet, a tin, a boot; his own glasses sit on his cap the whole time; Ziad looks at them and says nothing."""
    tk = M.tent()
    b = M.burghi()
    z = M.ziad((.95, .65, 0), -.55)
    CH = K.empty("ch", (-.45, -.10, 0))
    for p, s in (((0, -.30, .24), (.44, .02, .24)), ((0, .30, .24), (.44, .02, .24)), ((-.42, 0, .24), (.02, .30, .24)), ((.42, 0, .24), (.02, .30, .24)), ((0, 0, .02), (.42, .30, .02))):
        K.prim("cube", "ch", M.WOOD(), CH, loc=p, scale=s, size=2, bevel=.01)
    for x in (-.28, .28):
        K.prim("cube", "ch", M.BRASS(), CH, loc=(x, -.325, .24), scale=(.035, .008, .245), size=2, bevel=.004)
    GO = K.empty("go", (0, 0, 0))
    for s in (-1, 1):
        K.prim("torus", "go", M.REDB(), GO, loc=(s * .085, 0, 0), rot=(PI / 2, 0, 0), major_radius=.070, minor_radius=.011, major_segments=50)
        K.prim("cylinder", "go", K.pbr("lnz", (.85, 1, .78), .02, coat=1., alpha=.25), GO, loc=(s * .085, 0, 0), rot=(PI / 2, 0, 0), radius=.066, depth=.006, vertices=50)
    K.tube("go", [(-.02, 0, .01), (0, -.01, .025), (.02, 0, .01)], .010, M.REDB(), GO)
    IT = []
    for i in range(12):
        e = K.empty("it", (0, 0, 0))
        k = i % 4
        if k == 0:
            K.tube("it", [(0, 0, .22), (0, 0, .05), (.03, -.06, -.02), (.05, -.18, -.02)], .05, (M.YEL(), M.REDB(), R.mat("sog", (.03, .24, .10), .9))[i // 4], e)
        elif k == 1:
            V.lathe("it", [(.015, 0), (.02, .28), (.05, .36), (.12, .42), (.115, .42), (.04, .35)], M.BRASS(), e, n=36)
        elif k == 2:
            K.prim("cylinder", "it", M.STEEL(), e, radius=.075, depth=.17, vertices=40, bevel=.008)
            K.prim("cylinder", "it", (M.REDB(), M.YEL(), M.CREAM())[i // 4], e, radius=.077, depth=.11, vertices=40)
        else:
            K.tube("it", [(0, 0, .25), (0, 0, .06), (0, -.05, 0), (0, -.17, 0)], .06, M.LEATH(), e, [1.1, .9, 1, .8])
        q = random.Random(i + 3)
        IT.append((e, i / 12, q.uniform(-1, 1), q.uniform(.4, 1.), q.uniform(-6, 6)))

    def anim(t, lt, u):
        tk(t)
        s = math.sin(lt * 10)
        bu(T, t, lt, b, -.45, .42, 0, look=(.4 * s, -.8), wide=.5, brow=-.6, nod=.30 + .08 * s, tilt=.10 * s, arms=(1.4 + .6 * s, 1.4 - .6 * s), blink=lt - 1.5)
        bpy.context.view_layer.update()
        H = bpy.data.objects["b_head"].matrix_world
        GO.location = H @ Vector((.02, -.245, .34))
        GO.rotation_euler = (.05 + .30, .10, 0)
        for e, p, d, v, r in IT:
            f = (lt * .75 + p) % 1
            e.location = (-.45 + 1.5 * d * f, .15 - .9 * f * v, .35 + 3.4 * v * f * (1.15 - f) - .15 * f)
            e.rotation_euler = (r * f, r * .7 * f, r)
            e.scale = (min(1, f * 8) * (f < .97) + 1e-4,) * 3
        k = ease(seg(u, .55, .75))
        zi(T, t, z, (.22, lerp(-.15, -.22, k), lerp(1.0, 1.32, k), -1.8, .5), (-.20, -.20, 1.05, -1.0, .5), 1., brows=.7, yaw=.25, pitch=.16, tilt=.06, blink=lt - .8)
        cam((lerp(-1.5, .5, ease(u)), lerp(-2.9, -2.4, u), lerp(1.7, 1.3, u)), (.10, .3, 1.08), 27, roll=lerp(-.06, .06, u))
        return {}
    return anim


def radargram(vein=True):
    """The picture of the radar: wavy lines of the ice, the dark bed, and one bright branching line. From the bottom, h x w x 4, green like an old screen."""
    h, w = 360, 640
    x, z = np.meshgrid(np.linspace(0, 1, w), np.linspace(0, 1, h))
    g = np.random.default_rng(5)
    n = g.normal(size=(h, w))
    n = (n + np.roll(n, 1, 1) + np.roll(n, 2, 1) + np.roll(n, 3, 1)) / 4
    surf = .93 + .01 * np.sin(x * 9)
    bed = .20 + .10 * np.sin(x * 4 + 1) + .03 * np.sin(x * 15)
    a = .10 + .10 * n
    for i in range(22):
        c = bed + (surf - bed) * (i + 1) / 23 + .008 * np.sin(x * 14 + i)
        a = a + .28 * np.exp(-((z - c) / .006) ** 2) * (.3 + .7 * ((i * 5) % 7) / 6) * (.6 + .5 * n)
    a = a + 1.1 * np.exp(-((z - bed) / .014) ** 2) * (.8 + .5 * n) + 1.0 * np.exp(-((z - surf) / .008) ** 2)
    a = np.where(z > surf + .01, .03, a)
    v = np.zeros_like(a)
    if vein:
        c = .34 + .10 * np.sin(x * 5 + .4) + .06 * x + .012 * np.sin(x * 40)
        v = np.exp(-((z - c) / .011) ** 2) * (x > .12) * (x < .92)
        for x0, sl in ((.35, .9), (.58, -.7), (.72, .8)):
            c0 = .34 + .10 * math.sin(x0 * 5 + .4) + .06 * x0
            v += .8 * np.exp(-((z - c0 - sl * (x - x0) - .03 * np.sin((x - x0) * 40)) / .007) ** 2) * (x > x0) * (x < x0 + .16)
    a, v = np.clip(a, 0, 1.3), np.clip(v, 0, 1)
    p = np.ones((h, w, 4))
    p[..., 0], p[..., 1], p[..., 2] = .05 * a + 1.6 * v, .55 * a + .75 * v, .22 * a + .05 * v
    return p


def s_screen(S, T):
    """Come and look at the picture: this bright line... The radar box with a round-cornered screen, Ziad's finger follows the shining line through the green waves; Burghi comes nearer and nearer until his nose leaves a mark on the glass."""
    tk = M.tent(.55)
    b = M.burghi()
    z = M.ziad((-1.05, .30, 0), .55)
    BX = K.empty("bx", (.05, 1.05, 1.30))
    K.prim("cube", "bx", M.REDB(), BX, loc=(0, .14, 0), scale=(.92, .16, .58), size=2, bevel=.07)
    M.sheet("sc", 2, 2, lambda x, y: (-.80 + 1.6 * x, -.035, -.45 + .90 * y), M.picture("rdg", radargram(), .9, False), BX)
    for x in (-.86, .86):
        K.prim("cube", "bx", M.BRASS(), BX, loc=(x, -.03, 0), scale=(.05, .03, .53), size=2, bevel=.012)
    for y in (-.49, .49):
        K.prim("cube", "bx", M.BRASS(), BX, loc=(0, -.03, y), scale=(.916, .034, .050), size=2, bevel=.012)
    K.prim("cube", "bx", M.WOOD(), BX, loc=(0, .1, -.95), scale=(.9, .3, .36), size=2, bevel=.02)
    K.light("AREA", (.05, .80, 1.3), 45, (.45, 1, .40), 1., (0, -1, 1.1)).visible_glossy = False
    DT = K.prim("uv_sphere", "dt", M.AMBER(9.), None, radius=.022, segments=20, ring_count=12)

    def anim(t, lt, u):
        tk(t)
        q = lerp(.14, .88, ease(seg(u, .25, .92)))
        c = .34 + .10 * math.sin(q * 5 + .4) + .06 * q
        p = Vector((.05 - .80 + 1.6 * q, 1.0, 1.30 - .45 + .90 * c))
        DT.location = p
        g = z.matrix_world.inverted() @ (p + Vector((-.20 - .35 * q, -.10, -.04)))
        zi(T, t, z, (max(.10, min(.55, g.x)), max(-.72, g.y), g.z, -1.4, .2), None, 1., brows=.5, yaw=.35, blink=lt - 2.4)
        k = ease(seg(u, .1, .8))
        bu(T, t, lt, b, lerp(1.35, .78, k), lerp(.0, .25, k), lerp(-1.9, -2.5, k), look=(-.3, .2), wide=.5 + .6 * k, brow=-.2, nod=-.08, tilt=.05 * math.sin(lt * 3), arms=(1.0, 1.1), blink=lt - 1.4)
        cam((lerp(-.7, .55, ease(u)), lerp(-2.4, -1.7, u), lerp(1.5, 1.65, u)), (.08, .9, 1.30), 26, roll=lerp(-.05, .05, u))
        return {}
    return anim


def s_vein(S, T):
    """It is a vein! The ice has veins! The screen opens into the real thing: the glacier is of glass; inside it a glowing amber tree of vessels branches from the deep pocket up to the mouth; light beats through it; Burghi, tiny on the top, throws up his arms."""
    K.world((.015, .032, .022), 1)
    H_.gradient((0, 20, -4), (70, 34), [(0, (.01, .03, .02)), (.45, (.02, .12, .07)), (.62, (.10, .34, .16)), (1, (.01, .05, .035))], .9)
    au = M.aurora(2, 40, .5, 9)
    gm = K.pbr("gl", (.30, .90, .55), .04, coat=1., alpha=.16, bump=.2, bscale=.8)
    GB = M.chunk(None, 1., 5, gm, 1., 5)
    GB.scale, GB.location = (5.6, 2.2, 2.6), (0, 3.2, .4)
    vm = K.pbr("vn", (.5, .10, .005), .3, emit=(1, .22, .005), es=.9)
    BR = []

    def grow(p, a, ln, w, t0, d):
        q = random.Random(int(ln * 991 + d * 7 + a * 100))
        pts = [Vector(p)]
        for i in range(10):
            a += q.uniform(-.20, .20)
            pts.append(pts[-1] + Vector((math.cos(a), q.uniform(-.45, .45), math.sin(a))) * ln / 10)
            if d < 3 and i in (2, 5, 7):
                grow(pts[-1], a + q.choice((-1, 1)) * q.uniform(.35, .7), ln * .50, w * .55, t0 + .25 * i / 10, d + 1)
        c = K.tube("vn", pts, w, vm, None, [1.2, 1, .8, .5])
        c.data.bevel_factor_mapping_end = "SPLINE"
        BR.append((c, t0))
    K.prim("uv_sphere", "pk", K.pbr("pkt", (.42, .05, .004), .12, coat=1., emit=(1, .12, .003), es=.3), None, loc=(-3.0, 3.2, -.75), scale=(1.4, .8, .32), segments=50, ring_count=26)
    grow((-3.0, 3.2, -.6), .42, 6.4, .10, .08, 0)
    grow((-2.6, 3.0, -.6), .85, 3.2, .07, .16, 1)
    grow((-2.2, 3.3, -.7), .10, 3.6, .07, .14, 1)
    b = M.burghi()
    BL = K.light("POINT", (0, 2.2, .4), 260, (1, .40, .08), .8)
    K.light("AREA", (-4, -3, 6), 700, (.45, 1, .66), 3, (0, 3, .5))
    K.light("AREA", (3, 0, 6), 420, (1, .74, .40), 2, (.6, 2.6, 3.2)).visible_glossy = False
    es = vm.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]
    PT = W.Dots(260, (.75, 1, .62), .5, "pt")
    A = np.random.default_rng(4).random((260, 4))

    def anim(t, lt, u):
        au(t)
        for c, t0 in BR:
            c.data.bevel_factor_end = max(.001, ease(seg(u, t0 * .8, t0 * .8 + .32)))
        p = max(0, math.sin(lt * 5)) ** 4
        es.default_value = .75 + .8 * p
        BL.data.energy = 260 + 320 * p
        s = math.sin(lt * 9)
        bu(T, t, lt, b, .7, 2.4, .2, z=2.72 + .12 * abs(s), look=(0, -.7), wide=1., brow=-.5, nod=.12, tilt=.08 * s, arms=(2.6 + .2 * s, 2.6 - .2 * s), blink=lt - 1.4)
        PT.set(np.column_stack([-7 + 14 * A[:, 0], -2 + 7 * A[:, 1], -2 + 6.5 * ((A[:, 2] + lt * .04) % 1)]), .006 + .012 * A[:, 3])
        k = ease(u)
        cam((lerp(-3.0, 1.4, k), lerp(-2.2, -5.8, k), lerp(.1, 2.6, k)), (lerp(-1.6, .35, k), 3, lerp(.2, 1.55, k)), 24, roll=lerp(-.12, .06, u))
        return {}
    return anim
