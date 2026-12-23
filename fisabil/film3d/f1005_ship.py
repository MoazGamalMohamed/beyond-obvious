"""FILM 10, scene 5: summer 1970. A ship with a tower on its back pushes a pipe into the sea floor; the drill gets stuck; what comes up looks like a pillar. And it is a stone that is born when water dries.

Lines: 0 B and how did they know there was salt here? the water covers everything! | 1 Z the year 1970, a ship that has a tower | 2 B is this a floating hotel? it is my competitor! | 3 Z a drill ship; her pipe reached the floor of the sea | (the drill screams, stops)
4 B what happened? | 5 Z the drill bit got stuck in something hard | 6 B perhaps it was a bed from my hotel | 7 Z and they brought up a pillar of rock, and one of them cried: a pillar from Atlantis! | 8 B a sunken city?! | 9 Z no, something stranger: this rock is born when water dries up | 10 B under the sea... a desert?!
"""
import math
import random

try:
    import bpy
    import cast as C
    import hotel as H_
    import kit as K
    import nerves as W
    import norse as N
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
FULL = ("s_stuck",)
SOURCES = [(1, 1, "Live Science"), (5, 5, "Live Science"), (7, 7, "K. Hsü 1983"), (9, 9, "Hsü, Ryan & Cita 1973")]


def shots(T):
    w = T.w
    return [dict(t0=0, f=live(s_under)), dict(t0=w(1) - .3, f=live(s_ship)), dict(t0=w(2) - .3, f=live(s_rival)), dict(t0=w(3) - .3, f=live(s_pipe)), dict(t0=T.we(3) + .15, f=live(s_scream)), dict(t0=w(4) - .3, f=live(s_what)),
            dict(t0=w(5) - .3, f=live(s_stuck)), dict(t0=w(6) - .3, f=live(s_bed)), dict(t0=w(7) - .3, f=live(s_pillar)), dict(t0=w(8) - .3, f=live(s_city)), dict(t0=w(9) - .3, f=live(s_born)), dict(t0=w(10) - .3, f=live(s_desert))]


ST = lambda: K.pbr("shs", (.62, .60, .52), .45, .5, bump=.2, bscale=20)
ORA = lambda: K.pbr("sho", (.85, .24, .03), .5, coat=.3)


def girder(h=4., w=.62, top=.26, n=9, par=None):
    """The drill tower: four legs and their crossings, lamps all the way up."""
    E = K.empty("gir", (0, 0, 0), par)
    m = ORA()
    p = lambda a, z: (lerp(w, top, z / h) * a[0], lerp(w, top, z / h) * a[1], z)
    CN = ((-1, -1), (1, -1), (1, 1), (-1, 1))
    for a in CN:
        K.tube("gi", [p(a, 0), p(a, h / 2), p(a, h)], .035, m, E)
    for i in range(n):
        z0, z1 = h * i / n, h * (i + 1) / n
        for k in range(4):
            a, b = CN[k], CN[(k + 1) % 4]
            K.tube("gi", [p(a, z0), tuple((Vector(p(a, z0)) + Vector(p(b, z1))) / 2), p(b, z1)], .014, m, E)
            K.tube("gi", [p(a, z1), tuple((Vector(p(a, z1)) + Vector(p(b, z1))) / 2), p(b, z1)], .016, m, E)
    L = K.pbr("gil", (1, .82, .5), .4, emit=(1, .72, .32), es=7.)
    for i in range(n + 1):
        for a in CN[:2]:
            K.prim("uv_sphere", "gi", L, E, loc=p(a, h * i / n), radius=.038, segments=14, ring_count=10)
    K.prim("cube", "gi", ST(), E, loc=(0, 0, h + .10), scale=(top * 1.2, top * 1.2, .10), size=2, bevel=.02)
    K.prim("uv_sphere", "gi", K.pbr("gir", (1, .1, .03), .4, emit=(1, .06, .02), es=8.), E, loc=(0, 0, h + .28), radius=.06, segments=16, ring_count=10)
    return E


def drillship(par=None, s=1.):
    """The ship of 1970: a long hull, a tower in the middle, a white house at the stern. Bow to -x; the water line is z = 0."""
    E = K.empty("dsh", (0, 0, 0), par)
    E.scale = (s,) * 3
    n, m = 40, 10
    v = []
    for i in range(n + 1):
        x = lerp(-4.2, 3.8, i / n)
        w = .80 * min(1, max(.02, 1 - ((-x - 1.9) / 2.3) ** 2 if x < -1.9 else 1)) ** .6 * (1 if x < 3.3 else 1 - .3 * (x - 3.3) / .5)
        up = .85 + .42 * max(0, (-x - 1.9) / 2.3) ** 1.6
        for j in range(m):
            q = j / (m - 1)
            v.append((x - (.35 * q if x < -3 else 0) * seg(-x, 3, 4.2), w * (.62 + .38 * q ** .6), lerp(-.55, up, q)))
    f = [(i * m + j, i * m + j + 1, (i + 1) * m + j + 1, (i + 1) * m + j) for i in range(n) for j in range(m - 1)]
    hm = TB.painted("dsm", .5, .15, 20.)
    for sg in (-1, 1):
        o = K.mesh("ds", [(x, sg * y, z) for x, y, z in v], f if sg < 0 else [q[::-1] for q in f], hm, E)
        TB.paint(o, lambda c, nn: (.50, .06, .02) if c.z < .02 else (.86, .80, .66) if c.z < .09 else (.012, .15, .17))
    dk = [(v[i * m + m - 1][0], v[i * m + m - 1][1], v[i * m + m - 1][2] - .06) for i in range(n + 1)]
    K.mesh("ds", dk + [(x, -y, z) for x, y, z in dk], [(i, i + 1, n + 2 + i, n + 1 + i) for i in range(n)], K.pbr("dsd", (.36, .17, .07), .8, bump=.4, bscale=9), E, smooth=False)
    wh, gl = K.pbr("dsw", (.90, .86, .74), .5, coat=.3), K.pbr("dsg", (1, .8, .5), .3, emit=(1, .66, .28), es=2.4)
    for z, a, b, h in ((1.15, 1.0, .68, .34), (1.75, .82, .58, .26), (2.22, .55, .48, .20)):
        K.prim("cube", "ds", wh, E, loc=(2.55, 0, z), scale=(a, b, h), size=2, bevel=.03)
        for k in range(int(a * 8)):
            K.prim("cube", "ds", gl, E, loc=(2.55 - a + .20 + .25 * k, -b - .003, z + .04), scale=(.065, .008, .07), size=2)
    K.prim("cylinder", "ds", ORA(), E, loc=(3.0, 0, 2.75), radius=.20, depth=.70, vertices=40, bevel=.02)
    K.prim("cylinder", "ds", wh, E, loc=(-3.0, 0, 1.45), radius=.62, depth=.05, vertices=60)
    K.tube("ds", [(-3.0, 0, .9), (-3.0, 0, 1.2), (-3.0, 0, 1.45)], .06, wh, E)
    G = girder(3.6, .56, .24, 8, E)
    G.location = (-.25, 0, .82)
    for x, y, c in ((-1.6, -.35, (.80, .46, .06)), (-1.55, .25, (.02, .28, .27)), (.75, -.40, (.70, .12, .03)), (.95, .30, (.80, .46, .06))):
        K.prim("cube", "ds", K.pbr("dsc%.2f" % c[0], c, .6), E, loc=(x, y, .98), scale=(.24, .17, .15), size=2, bevel=.02)
    for i in range(9):
        K.tube("ds", [(-1.25 + .06 * (i % 3), -.62 + .055 * (i // 3), .88 + .055 * (i // 3)), (.0, -.62 + .055 * (i // 3), .88 + .055 * (i // 3) + .003 * i), (.65, -.62 + .055 * (i // 3), .88 + .055 * (i // 3))], .024, ST(), E)
    return E


def helmet(F, col=(.95, .60, .03)):
    m = K.pbr("hlm%.2f" % col[1], col, .25, coat=.8)
    V.lathe("hm", [(.235, 0), (.225, .012), (.190, .016), (.182, .075), (.13, .150), (.05, .178), (0, .180)], m, F.H, n=50, sy=1.08).location = (0, .0, .235)


def crew(L):
    """Workers of 1970: hard hats, orange vests. L = [(x, y, rot, colour of the shirt)]."""
    out = []
    for i, (x, y, r, c) in enumerate(L):
        F = TB.Farmer((x, y, 0), r, c, 1.35, False)
        helmet(F, ((.95, .60, .03), (.90, .86, .74), (.80, .14, .02))[i % 3])
        V.lathe("vs", [(.178, .16), (.198, .18), (.190, .33), (.135, .48), (.10, .53)], K.pbr("vst", (.95, .36, .02), .7), F.B, n=36, sy=.90)
        for z in (.24, .34):
            K.prim("torus", "vs", K.pbr("vsr", (.95, .92, .70), .3, emit=(1, .95, .6), es=.35), F.B, loc=(0, 0, z), scale=(1, .90, 1), major_radius=.192 - .13 * (z - .24), minor_radius=.010, major_segments=50)
        out.append(F)
    return out


def s_under(S, T):
    """How did they know? The water covers everything! He draws with his feather over his head, and there it is: a sheet of water with fish on it, high above the salt; both look up through it at the Sun."""
    H_.air("day", tgt=(0, 0, 1), sunx=-12, y=60, z=-6, disc=False)
    H_.salt(scale=1.5)
    H_.walls(48, 7, 3, 130)
    n, m = 90, 60
    P = [(lerp(-16, 16, i / n), lerp(-5, 22, j / m)) for j in range(m + 1) for i in range(n + 1)]
    WT = K.mesh("wt", [(x, y, 3) for x, y in P], [(j * (n + 1) + i, j * (n + 1) + i + 1, (j + 1) * (n + 1) + i + 1, (j + 1) * (n + 1) + i) for j in range(m) for i in range(n)], K.pbr("wtr", (.02, .46, .48), .05, coat=1., alpha=.55, emit=(.0, .30, .30), es=.45), None)
    FS = [H_.A.fish(None, c, c2, 1.8, i) for i, (c, c2) in enumerate((((1, .42, .03), (.95, .90, .75)), ((.95, .66, .06), (.02, .24, .24)), ((.85, .12, .02), (1, .80, .5)), ((1, .42, .03), (.95, .90, .75)), ((.95, .66, .06), (.02, .24, .24))))]
    b = H_.burghi()
    z = H_.ziad((-.72, .35, 0), .35)
    P0 = np.array(P)
    d = T.we(0) - T.w(0) + .3

    def anim(t, lt, u):
        k = ease(seg(lt, d * .42, d * .72))
        r = np.hypot(P0[:, 0] - .4, P0[:, 1])
        zz = 3.05 - .5 * k + np.where(r < 34 * k, 0, 40) + .10 * np.sin(P0[:, 0] * 1.6 + t * 2) + .08 * np.sin(P0[:, 1] * 2.1 - t * 1.6) + .22 * np.exp(-((r - 34 * k) / .7) ** 2)
        WT.data.vertices.foreach_set("co", np.stack([P0[:, 0], P0[:, 1], zz], 1).astype(np.float32).ravel())
        WT.data.update()
        for i, (E, mv) in enumerate(FS):
            mv(lt)
            E.location = (((i * 2.3 - 5 - lt * (.5 + .1 * i)) % 9) - 4.5, .8 + .9 * (i % 3), 3.05 + .12 * math.sin(lt * 2 + i) + 20 * (k < .5))
        w = math.sin(lt * 5)
        place(b, .52, .0, 0, -.15)
        C.act(t, T.amp(t, "B"), look=(-.3 * k, .9), wide=.8, brow=-.5, nod=-.22, arms=(1.1, 2.6 + .3 * w), blink=lt - 1.9)
        hands(z, HANG, ((.30, -.30, 1.06, .1, .5), (-.30, -.34, 1.66, .5, .3)), seg(lt, d * .5, d * .7))
        K.face(z, brows=.6 * k, lids=.05, yaw=.2, pitch=-.32 * k, blink=lt - 1.2)
        S3.wear(z)
        cam((lerp(1.5, -.3, ease(u)), lerp(-3.2, -4.3, u), lerp(.8, .55, u)), (lerp(.05, -.05, u), .3, lerp(1.25, 1.75, ease(u))), 23, roll=lerp(.06, -.05, u))
        return {}
    return anim


def s_ship(S, T):
    """1970. A golden evening on the open sea; out of the sun comes a ship with a tower on its back, hung with lamps like a fair."""
    H_.air("dusk", tgt=(0, 0, 2), sunx=6, y=70, z=-3)
    WS = N.Sea((.01, .22, .24), 26, -9, 66, 180, 150, 1.)
    D = drillship(None, 1.)
    K.light("AREA", (-4, -7, 6), 900, (1, .80, .52), 3, (0, 0, 2)).visible_glossy = False
    L = K.light("POINT", (-.2, -1.2, 3.4), 160, (1, .72, .36), .4)
    G = [H_.gull((0, 0, 0), 1.4, 0) for _ in range(3)]
    WG = []
    for E, H, LG in G:
        for q in (-1, 1):
            a = K.empty("wg", (q * .06, .03, .25), E)
            K.mesh("wg", [(0, -.08, 0), (q * .24, -.10, .03), (q * .52, .06, 0), (q * .22, .10, .02), (0, .10, 0)], [(0, 1, 2, 3, 4)], K.pbr("gug", (.32, .36, .36), .7), a, smooth=False).modifiers.new("t", "SOLIDIFY").thickness = .014
            WG.append((a, q))

    def anim(t, lt, u):
        WS.move(t)
        x = lerp(1.6, -.6, u)
        D.location = (x, 6.0, .06 + .06 * math.sin(lt * 1.2))
        D.rotation_euler = (.025 * math.sin(lt * 1.1), .02 * math.sin(lt * .9 + 1), .22)
        L.location.x = x - .2
        for i, (E, H, LG) in enumerate(G):
            a = lt * .9 + i * 2.1
            E.location = (1.7 * math.cos(a) + x, 4.6 + 1.2 * math.sin(a), 4.7 - .5 * i + .2 * math.sin(lt * 2 + i))
            E.rotation_euler = (0, .3, a + PI)
        for i, (a, q) in enumerate(WG):
            a.rotation_euler.y = -q * (.2 + .55 * math.sin(lt * 9 + i // 2))
        k = ease(u)
        cam((lerp(-5.2, -1.2, k), lerp(-3.6, -5.2, k), lerp(.55, 2.0, k)), (lerp(.6, -.3, u), 5.5, lerp(2.4, 2.25, u)), 25, roll=lerp(-.05, .04, u))
        return {}
    return anim


def s_rival(S, T):
    """A floating hotel?! My competitor! He stands in his little boat with two spyglasses, one for each eye; behind him the ship glitters like a palace."""
    H_.air("dusk", tgt=(0, 0, 1.2), sunx=-10, y=70, z=-3)
    WS = N.Sea((.01, .22, .24), 26, -9, 66, 180, 150, .7)
    D = drillship(None, 1.)
    D.location, D.rotation_euler.z = (3.6, 12, 0), -.15
    BT = H_.rowboat((0, 0, 0), (0, 0, 0), 1.25, (.70, .14, .03))
    b = H_.burghi()
    SG = []
    for q in (-1, 1):
        E = K.empty("sg", (0, 0, 0))
        for i, (r, l) in enumerate(((.052, .20), (.066, .19), (.082, .19))):
            K.prim("cylinder", "sg", (H_.GOLD(), K.pbr("sgl", (.30, .10, .03), .4, coat=.6))[i % 2], E, loc=(0, -.10 - .17 * i, 0), rot=(PI / 2, 0, 0), radius=r, depth=l, vertices=40, bevel=.006)
        K.prim("cylinder", "sg", K.pbr("sgg", (.05, .16, .16), .02, coat=1., emit=(1, .7, .3), es=.3), E, loc=(0, -.538, 0), rot=(PI / 2, 0, 0), radius=.070, depth=.01, vertices=40)
        SG.append((E, q))
    HD = bpy.data.objects["b_head"]

    def anim(t, lt, u):
        WS.move(t)
        h = N.swell(0, 0, t) * .7
        BT.location, BT.rotation_euler = (0, 0, h - .12), (.08 * math.sin(lt * 1.9), .07 * math.sin(lt * 1.4), .25)
        s = T.amp(t, "B")
        ya = lerp(-.5, .5, ease(seg(lt, .1, 1.2)))
        dn = ease(seg(lt, T.we(2) - T.w(2) - .35, T.we(2) - T.w(2)))
        place(b, .05, 0, h + .24, .1)
        b.rotation_euler.y = .06 * math.sin(lt * 1.9)
        C.act(t, s, look=(.8 * dn, 0), wide=.9 * dn + .1, brow=lerp(-.2, -1, dn), yaw=ya * .6, nod=-.05, arms=(lerp(2.35, 1.2, dn), lerp(2.35, 1.2, dn)), blink=lt - 2.4)
        bpy.context.view_layer.update()
        for E, q in SG:
            p = HD.matrix_world @ Vector((q * .13, -.30, .26))
            hn = bpy.data.objects["b_hand.%d" % q].matrix_world.translation
            E.location = p.lerp(Vector((hn.x, hn.y - .05, hn.z)), dn)
            E.rotation_euler = (.05 + .5 * dn, 0, ya * .6 + .1 + q * .25 * math.sin(lt * 5) * (1 - dn) * .3)
        cam((lerp(-1.6, .1, ease(u)), lerp(-3.6, -3.2, u), lerp(.9, 1.4, u)), (lerp(.15, .35, u), .2, lerp(1.25, 1.32, u)), 25, roll=lerp(-.07, .06, u))
        return {}
    return anim


def deepsea(col=(.002, .055, .075), k=1.):
    K.world(tuple(c * 1.0 for c in col), 1)


def s_pipe(S, T):
    """A drill ship; her pipe reached the floor of the sea. We follow it: from the blue under the keel down past fish, a jelly lamp, into the black, down to the mud."""
    K.world((.004, .05, .06), 1)
    H = 24.
    n = 60
    g = H_.gradient((0, 9, -H - 2), (30, H + 5), [(0, (.004, .02, .03)), (.35, (.004, .05, .07)), (.75, (.01, .24, .28)), (1, (.10, .60, .60))], 1.)
    D = drillship(None, .62)
    D.location = (.15, 1.0, .0)
    SF = K.mesh("sf", [(-30, -9, 0), (30, -9, 0), (30, 9, 0), (-30, 9, 0)], [(0, 1, 2, 3)], K.pbr("sfm", (.10, .62, .62), .1, coat=1., alpha=.35, emit=(.10, .60, .55), es=.5), None, smooth=False)
    K.tube("pp", [(0, 1.0, 1), (0, 1.0, -H / 2), (0, 1.0, -H)], .045, K.pbr("ppm", (.66, .66, .60), .3, .9), None)
    for i in range(int(H / 1.0)):
        K.prim("cylinder", "pp", ORA(), None, loc=(0, 1., -i * 1.0 - .5), radius=.066, depth=.10, vertices=24)
    FL = K.terrain("fl", K.pbr("mud", (.30, .19, .10), .95, bump=.8, bscale=6, col2=(.20, .12, .06), cscale=1.), (26, 14), 120, lambda x, y: .22 * K.fbm(x * .5, y * .5, 1, 4))
    FL.location = (0, 2, -H)
    q = random.Random(5)
    FS = []
    for i in range(24):
        c = ((1, .42, .03), (.95, .66, .06), (.85, .12, .02))[i % 3]
        E, mv = H_.A.fish(None, c, (.95, .88, .7), q.uniform(.9, 1.9), i)
        FS.append((E, mv, q.uniform(-4, 4), q.uniform(-.6, 3.2), q.uniform(-13, -1.6), q.choice((-1, 1)) * q.uniform(.3, .7)))
    LJ = [C.jelly("jl%d" % i, c, .36, i + 2) for i, c in enumerate(((1, .55, .15), (.2, .9, .7), (1, .72, .3)))]
    LG = K.light("AREA", (-2, -3, 0), 120, (.70, 1, .92), 1.6, (0, 1, -1))
    LG.visible_glossy = False
    PL = K.light("POINT", (.5, .0, -H + 1.2), 90, (1, .80, .5), .2)
    PF = [(K.prim("uv_sphere", "pf", K.pbr("mdp", (.40, .27, .15), 1., alpha=.4), None, segments=18, ring_count=12), i * 2 * PI / 10) for i in range(10)]
    dur = T.we(3) + .15 - T.w(3) + .3

    def anim(t, lt, u):
        k = ease(seg(lt, .1, dur * .92)) ** 1.1
        cz = lerp(.45, -H + 1.0, k)
        for E, mv, x, y, z_, v in FS:
            mv(lt)
            E.location = (x + v * lt * -1, y, z_ + .1 * math.sin(lt * 2 + x))
            E.rotation_euler.z = 0 if v > 0 else PI
        for i, j in enumerate(LJ):
            o = j[0] if isinstance(j, (tuple, list)) else j
            C.pulse(j, lt, i)
            o.location = ((-1.5, 1.6, -1.1)[i], 1.6, (-13.5, -16.5, -19.5)[i] + .15 * lt)
        LG.location.z = cz + .5
        LG.data.energy = lerp(150, 120, k)
        v = max(0, lt - dur * .86)
        for o, a in PF:
            o.location = (.9 * min(1, v * 1.6) * math.cos(a), 1 + .7 * min(1, v * 1.6) * math.sin(a), -H + .12 + .25 * v)
            o.scale = (.22 * min(1, v * 3) + .0005,) * 3
        cam((lerp(-1.6, 1.5, u), lerp(-4.4, -3.3, k), cz), (0, 1.0, cz - lerp(.1, .5, math.sin(PI * k))), 24, roll=lerp(-.06, .06, u))
        return {}
    return anim


def bit(par=None, s=1.):
    """Three toothed cones: the end of the pipe. Points down (-z), the pipe goes up."""
    E = K.empty("bit", (0, 0, 0), par)
    E.scale = (s,) * 3
    st, dk = K.pbr("bts", (.80, .22, .03), .38, .25, coat=.6, bump=.15, bscale=30), K.pbr("btd", (.40, .40, .37), .35, .45, coat=.4)
    V.lathe("bi", [(.15, 3.), (.15, .62), (.25, .52), (.29, .30), (.24, .14), (0, .10)], st, E, n=60)
    for z in (.62, .74, 1.5, 1.62):
        K.prim("torus", "bi", H_.GOLD(), E, loc=(0, 0, z), major_radius=.155, minor_radius=.022, major_segments=60)
    for k in range(14):                                                                    # a painted spiral, so that the turning shows
        K.tube("bi", [(.153 * math.cos(k * .9 + q * .3), .153 * math.sin(k * .9 + q * .3), .80 + .15 * k + .05 * q) for q in range(4)], .020, K.pbr("btw", H_.CREAM, .4, coat=.5), E)
    CN = []
    for i in range(3):
        a = i * 2 * PI / 3
        A = K.empty("ba", (.12 * math.cos(a), .12 * math.sin(a), .08), E)
        A.rotation_euler = (0, 0, a)
        B = K.empty("bb", (0, 0, 0), A)
        B.rotation_euler = (0, .9, 0)
        Q = K.empty("bc", (0, 0, 0), B)
        K.prim("uv_sphere", "bi", dk, Q, scale=(.15, .15, .13), segments=40, ring_count=24)
        for r, z, n in ((.145, -.02, 11), (.115, .075, 8), (.05, .12, 4)):
            for k in range(n):
                c = k * 2 * PI / n
                K.prim("cone", "bi", H_.GOLD(), Q, loc=(r * math.cos(c), r * math.sin(c), z), rot=(0, 1.25 - z * 7, c), radius1=.034, radius2=.012, depth=.085, vertices=10)
        CN.append(Q)
    return E, CN


def cutrock(seed=1, white=-.9):
    """A cut through the sea floor: brown mud on top, a hard white band below z = white, everything in front of us at y = 0."""
    n = 160
    xs = np.linspace(-8, 8, n)
    def band(zt, zb, m):
        K.mesh("cr", [(x, 0, zt(x)) for x in xs] + [(x, 0, zb(x)) for x in xs], [(i, i + 1, n + i + 1, n + i) for i in range(n - 1)], m, None, smooth=False)
    L = [lambda x: 3.6] + [lambda x, k=k: 2.8 - .62 * k + .10 * K.fbm(x * .4, k, seed, 4) for k in range(6)] + [lambda x: white + .10 * K.fbm(x * .5, 9, seed, 4)]
    cs = ((.24, .13, .06), (.36, .20, .09), (.28, .20, .12), (.42, .25, .11), (.30, .16, .07), (.38, .26, .15), (.26, .14, .06))
    for i in range(7):
        band(L[i], L[i + 1], K.pbr("crk%d" % i, cs[i], .95, bump=1., bscale=5., col2=tuple(.72 * c for c in cs[i]), cscale=1.5))
    band(L[7], lambda x: -6, K.pbr("crw", (.96, .90, .76), .35, coat=.4, bump=.6, bscale=4., sss=.2, col2=(.86, .74, .52), cscale=1.2))


def s_scream(S, T):
    """The drill screams: teeth, sparks, mud; the pipe trembles; slower; it stands."""
    K.world((.05, .045, .035), 1)
    cutrock(2, -.55)
    K.mesh("ho", [(-.36, -.004, 4), (.36, -.004, 4), (.36, -.004, -.42), (-.36, -.004, -.42)], [(0, 1, 2, 3)], K.pbr("hol", (.05, .028, .016), .95, bump=.6, bscale=10), None, smooth=False)
    E, CN = bit(None, 1.05)
    SP = W.Dots(150, (1, .60, .14), 9., "sp")
    q = random.Random(3)
    A = [(q.random(), q.uniform(0, 6.28), q.uniform(1.2, 3.6), q.uniform(.4, 2.6)) for _ in range(150)]
    K.light("AREA", (-2.5, -4, 2.6), 170, (1, .80, .55), 1.5, (0, 0, 0)).visible_glossy = False
    K.light("AREA", (3, -3, .5), 80, (.45, .9, .85), 1.5, (0, 0, 0)).visible_glossy = False
    SL = K.light("POINT", (0, -.6, -.4), 0, (1, .52, .16), .1)
    dur = 1.5

    def anim(t, lt, u):
        g = 1 - ease(seg(lt, .75, 1.35))
        a = 26 * lt if lt < .75 else 26 * (.75 + .3 * (1 - (1 - seg(lt, .75, 1.35)) ** 2))
        jit = .018 * g * math.sin(lt * 90)
        E.location = (jit, -.28, -.42 - .05 * seg(lt, 0, .75) + .012 * g * math.sin(lt * 71))
        E.rotation_euler.z = a
        for i, c in enumerate(CN):
            c.rotation_euler.z = -a * 1.8
        P = []
        for r, b_, v, h in A:
            f = (lt * 2.1 + r) % 1
            P.append((v * .55 * f * math.cos(b_), -.35 - .5 * abs(math.sin(b_)) * f, -.45 + h * f * .7 - 1.6 * f * f))
        SP.set(P, [.013 * g * (1 - ((lt * 2.1 + r) % 1)) + .0001 for r, *_ in A])
        SL.data.energy = 60 * g * (.7 + .3 * math.sin(lt * 63))
        cam((lerp(-1.0, .35, u) + jit, lerp(-2.5, -1.9, u), lerp(.55, .10, u)), (jit * 2, 0, lerp(.15, -.15, u)), 25, roll=lerp(-.12, .06, u) + jit * .8)
        return {}
    return anim


def s_what(S, T):
    """What happened? He has climbed on the pipe like a monkey, his ear at the steel, and knocks; the pipe answers: tock."""
    K.world((.02, .10, .11), 1)
    H_.gradient((0, 12, -4), (40, 16), [(0, (.004, .05, .07)), (.5, (.01, .20, .24)), (1, (.06, .50, .50))], .9)
    pm = K.pbr("ppm", (.66, .66, .60), .3, .9)
    K.tube("pp", [(.35, 0, -6), (.35, 0, 0), (.35, 0, 8)], .13, pm, None)
    for i in range(6):
        K.prim("cylinder", "pp", ORA(), None, loc=(.35, 0, -2.2 + 1.5 * i), radius=.18, depth=.24, vertices=40, bevel=.02)
    b = H_.burghi()
    RG = [K.prim("torus", "rg", K.pbr("rng", (1, .74, .30), .6, alpha=.5, emit=(1, .6, .2), es=.5), None, major_radius=1, minor_radius=.04, major_segments=60) for _ in range(3)]
    BB = [(K.prim("uv_sphere", "bb", K.pbr("bbl", (.85, 1, .95), .02, coat=1., alpha=.35), None, segments=16, ring_count=10), random.Random(i).uniform(-2.6, 2.6), random.Random(i + 40).random(), random.Random(i + 80).uniform(.02, .06)) for i in range(34)]
    FS = [H_.A.fish(None, (1, .42, .03), (.95, .88, .7), 1.5, i) for i in range(3)]
    K.light("AREA", (-2.6, -3.6, 2.8), 190, (1, .86, .62), 1.6, (0, 0, .9)).visible_glossy = False
    K.light("AREA", (3, -2.6, 2.2), 90, (.40, .95, .9), 1.6, (0, 0, .9)).visible_glossy = False
    kn = (.35, .55, 1.25)

    def anim(t, lt, u):
        place(b, -.32, -.02, .20 + .03 * math.sin(lt * 3), .35)
        b.rotation_euler.y = .20
        h = sum(math.exp(-14 * (lt - a)) for a in kn if lt > a)
        C.act(t, T.amp(t, "B"), look=(.9, 0), wide=.7, brow=-.7, tilt=.16, yaw=-.15, arms=(.9, 1.45 - .3 * h), blink=lt - .95)
        for a, r in zip(kn, RG):
            f = lt - a
            r.location, r.scale = ((.35, 0, .95 - 2.4 * f), (.16 + .35 * f, .16 + .35 * f, .3)) if 0 < f < .9 else ((0, 0, -30), (1, 1, 1))
        for o, x, a, r in BB:
            f = (lt * .30 + a) % 1
            o.location, o.scale = (x + .06 * math.sin(f * 20 + a * 6), 1.0 + x * .3, -1 + 4.2 * f), (r,) * 3
        for i, (E, mv) in enumerate(FS):
            mv(lt)
            E.location = (2.4 - .6 * lt - i * .8, 1.6 + .4 * i, 1.8 - .45 * i + .06 * math.sin(lt * 3 + i))
        cam((lerp(1.3, -.4, ease(u)), lerp(-3.0, -2.6, u), lerp(.85, 1.2, u)), (lerp(.05, -.02, u), 0, lerp(1.02, 1.05, u)), 25, roll=lerp(.10, -.06, u))
        return {}
    return anim


def s_stuck(S, T):
    """Stuck in something hard. The cut shows it: through soft brown mud like through butter, and then a white band; one bang, two teeth fly, and the bit has a dent."""
    K.world((.06, .055, .04), 1)
    cutrock(4, -.35)
    hm = K.pbr("hol", (.05, .028, .016), .95, bump=.6, bscale=10)
    HO = K.mesh("ho", [(-.40, -.004, 0), (.40, -.004, 0), (.40, -.004, 1), (-.40, -.004, 1)], [(0, 1, 2, 3)], hm, None, smooth=False)
    E, CN = bit(None, 1.0)
    q = random.Random(9)
    CK = []
    for i in range(7):                                                                     # cracks in the white
        a = -PI / 2 + lerp(-1.2, 1.2, i / 6)
        p = [Vector((0, -.012, -.42))]
        for k in range(4):
            p.append(p[-1] + Vector((math.cos(a + q.uniform(-.5, .5)), 0, math.sin(a + q.uniform(-.5, .5)))) * q.uniform(.12, .24))
        CK.append(K.tube("ck", p, .010, K.pbr("ckm", (.36, .22, .10), .9), None, [1.5, 1.2, .9, .6, .2]))
    TH = [K.prim("cone", "th", H_.GOLD(), None, radius1=.045, radius2=.012, depth=.12, vertices=12) for _ in range(3)]
    K.light("AREA", (-2.6, -4, 2.8), 230, (1, .82, .56), 1.6, (0, 0, .2)).visible_glossy = False
    K.light("AREA", (3, -3, .5), 100, (.45, .9, .85), 1.6, (0, 0, .2)).visible_glossy = False
    d = T.we(5) - T.w(5) + .3
    h0 = d * .45

    def anim(t, lt, u):
        f = seg(lt, 0, h0)
        z_ = lerp(2.3, -.30, f ** 1.2)
        v = max(0, lt - h0)
        rb = .16 * math.exp(-7 * v) * abs(math.sin(20 * v)) if v else 0
        E.location, E.rotation_euler.z = (.02 * math.sin(v * 60) * math.exp(-6 * v), -.30, z_ + rb), 20 * min(lt, h0) + .25 * math.sin(v * 30) * math.exp(-4 * v)
        for c in CN:
            c.rotation_euler.z = -34 * min(lt, h0)
        HO.location.z, HO.scale.z = z_ + .05, 6
        for i, o in enumerate(CK):
            o.scale = ((ease(seg(v, .0, .12)) if v else 0) + .0001,) * 3
            o.location = (0, 0, -.42 * (1 - o.scale[0]))
        for i, o in enumerate(TH):
            o.location = ((-1, 1.2, .5)[i] * 1.7 * v, -.5 - .6 * v, -.3 + (2.6, 2.1, 3.2)[i] * v - 4.9 * v * v) if v else (0, 0, -30)
            o.rotation_euler = (v * 14, v * 11 + i, 0)
        sh = .05 * math.exp(-6 * v) * math.sin(70 * v) * (v > 0)
        cam((lerp(-1.5, .5, ease(u)) + sh, lerp(-3.4, -2.6, u), lerp(1.5, .25, ease(u))), (sh, 0, lerp(1.2, .05, ease(seg(lt, 0, h0 * 1.1)))), 25, roll=lerp(-.07, .05, u) + sh)
        return {}
    return anim


def s_bed(S, T):
    """Perhaps it was a bed from my hotel. His idea of it: down in the rock, in a brown cave, a guest sleeps in striped pyjamas (a crab with a nightcap); the drill comes through the ceiling and stops one finger above the blanket."""
    K.world((.05, .035, .02), 1)
    from f1001_gone import bed
    rk = K.pbr("cav", (.42, .22, .09), .95, bump=1., bscale=4., col2=(.28, .13, .05), cscale=1.4)
    N_, M_ = 80, 40
    v = []
    for j in range(M_):
        for i in range(N_):
            a, y = PI * i / (N_ - 1), lerp(-4.5, 2.6, j / (M_ - 1))
            r = (2.6 + .35 * K.fbm(math.cos(a) * 2, y * .7, math.sin(a) * 2, 4)) * (1 if y < 1.6 else max(.02, 1 - ((y - 1.6) / 1.0) ** 2) ** .5)
            v.append((r * 1.15 * math.cos(a), y, r * .98 * math.sin(a) - .02))
    K.mesh("cv", v, [(j * N_ + i, j * N_ + i + 1, (j + 1) * N_ + i + 1, (j + 1) * N_ + i) for j in range(M_ - 1) for i in range(N_ - 1)], rk)
    K.mesh("fl", [(-5, -5, 0), (5, -5, 0), (5, 3, 0), (-5, 3, 0)], [(0, 1, 2, 3)], K.pbr("cvf", (.34, .18, .08), .9, bump=.6, bscale=6), None, smooth=False)
    B, BL = bed((.25, .35, 0), -.35)
    CR, mv = H_.A.crab(None, (.90, .14, .02), 1.6)
    NC = K.empty("nc", (0, 0, .17), CR)
    K.tube("nc", [(0, 0, 0), (.02, 0, .08), (.08, 0, .13), (.15, 0, .08)], .07, K.pbr("ncm", H_.TURQ, .9, bump=.6, bscale=70), NC, [1., .8, .5, .2])
    K.prim("uv_sphere", "nc", K.pbr("rsl", H_.CREAM, .6), NC, loc=(.16, 0, .06), radius=.028, segments=16, ring_count=10)
    E, CN = bit(None, .85)
    LP = K.empty("lp", (-1.25, .9, 0))
    K.prim("cube", "lp", K.pbr("bdw", (.34, .13, .04), .45, coat=.4), LP, loc=(0, 0, .28), scale=(.22, .20, .28), size=2, bevel=.02)
    V.lathe("lp", [(.08, .57), (.02, .60), (.02, .78), (.19, .78), (.11, 1.0), (0, 1.0)], K.pbr("lps", (1, .74, .34), .6, emit=(1, .56, .16), es=1.8), LP, n=40)
    K.light("POINT", (-1.25, .6, 1.1), 60, (1, .66, .30), .2)
    K.light("AREA", (1.5, -4, 2.2), 130, (1, .80, .55), 1.5, (0, .3, .6)).visible_glossy = False
    K.light("AREA", (-2, -3.8, 1.6), 50, (.45, .9, .85), 1.5, (0, .3, .6)).visible_glossy = False
    ZZ = [K.tube("zz", [(-.06, 0, .06), (.06, 0, .06), (-.06, 0, -.06), (.06, 0, -.06)], .014, K.pbr("zzm", (1, .85, .5), .5, emit=(1, .7, .3), es=.8), None) for _ in range(3)]
    PB = [(K.prim("ico_sphere", "pb", rk, None, subdivisions=2, radius=.05), random.Random(i).uniform(-.4, .4), random.Random(i + 9).uniform(-.3, .3), random.Random(i + 19).random()) for i in range(16)]
    d = T.we(6) - T.w(6) + .3
    h0 = d * .50

    def anim(t, lt, u):
        v = max(0, lt - h0)
        z_ = lerp(3.4, .98, ease(seg(lt, h0, h0 + .35)))
        E.location, E.rotation_euler.z = (.22, .05, z_ + .02 * math.sin(v * 40) * math.exp(-5 * v)), 12 * lt * (1 - seg(lt, h0 + .3, h0 + .7)) + 3 * seg(lt, h0 + .3, h0 + .7)
        aw = seg(lt, h0 + .45, h0 + .6)
        CR.location = (.02, 1.02, .82 + .015 * math.sin(lt * 2.4) + .16 * math.sin(PI * seg(lt, h0 + .45, h0 + .75)))
        CR.rotation_euler = (.35 * (1 - aw), 0, -.35)
        mv(lt * .3 + 6 * aw * v, aw)
        BL.scale.z = .09 + .012 * math.sin(lt * 2.4)
        for i, o in enumerate(ZZ):
            f = (lt * .7 + i / 3) % 1
            s = (.7 + .9 * f) * math.sin(PI * f) * (1 - aw) + .0005
            o.location, o.scale = (.30 + .35 * f, .8, 1.25 + .65 * f), (s,) * 3
        for o, x, y, a in PB:
            f = max(0, v - .25 * a)
            o.location = (.22 + x, .05 + y, 2.4 - 4.9 * f * f) if f else (0, 0, -9)
            if o.location.z < .75 and f:
                o.location.z = .75
        cam((lerp(-1.6, .3, ease(u)), lerp(-3.9, -3.2, u), lerp(1.0, 1.5, u)), (lerp(.0, .10, u), .5, lerp(.98, 1.05, u)), 24, roll=lerp(-.08, .05, u))
        return {}
    return anim


def pillar(L=1.7, r=.17):
    """The core: a cylinder of cream stone, banded like a plait, grey seams. Lies along x."""
    E = K.empty("plr", (0, 0, 0))
    n, m = 90, 40
    v = []
    for i in range(n + 1):
        x = lerp(-L / 2, L / 2, i / n)
        for j in range(m):
            a = 2 * PI * j / m
            q = r * (1 + .02 * math.sin(x * 22 + 1.6 * math.sin(a)) + .02 * K.fbm(x * 5, math.cos(a), math.sin(a), 3))
            v.append((x, q * math.cos(a), q * math.sin(a)))
    o = K.mesh("pl", v, [(i * m + j, i * m + (j + 1) % m, (i + 1) * m + (j + 1) % m, (i + 1) * m + j) for i in range(n) for j in range(m)] + [tuple(range(m))[::-1], tuple(range(n * m, n * m + m))], TB.painted("plm", .5, .3, 20.), E)
    TB.paint(o, lambda c, nn: TB.mix((.94, .84, .62), (.40, .34, .25), seg(math.sin(c.x * 30 + 2.2 * math.sin(math.atan2(c.z, c.y)) + 3 * K.fbm(c.x * 3, c.y * 6, c.z * 6, 3)), .45, .95)))
    return E


def s_pillar(S, T):
    """On deck, at night, under the lamps: four men in helmets lift a stone cylinder out of the pipe and hold it up; one of them, arms in the air, cries it out. Burghi carries the front end."""
    H_.air("night", tgt=(0, 0, 1.1), y=60, z=-4, stars=True)
    K.mesh("dk", [(-9, -8, 0), (9, -8, 0), (9, 5, 0), (-9, 5, 0)], [(0, 1, 2, 3)], K.pbr("dkw", (.40, .19, .07), .5, coat=.3, bump=.5, bscale=5, col2=(.26, .11, .04), cscale=2.), None, smooth=False)
    WS = N.Sea((.01, .10, .12), 30, 5, 58, 120, 90, .6)
    WS.o.location.z = -1.2
    G = girder(5.2, 1.0, .4, 8)
    G.location = (.2, 2.7, 0)
    for x in np.linspace(-8, 8, 17):
        K.tube("rl", [(x, 4.6, 0), (x, 4.6, .5), (x, 4.6, 1.0)], .022, ST())
    for z_ in (.5, 1.0):
        K.tube("rl", [(-8.5, 4.6, z_), (0, 4.6, z_), (8.5, 4.6, z_)], .024, ST())
    CW = crew(((-1.05, .35, .15, (.02, .20, .30)), (-.25, .40, 0, (.10, .24, .12)), (.70, .38, -.1, (.44, .20, .06)), (1.75, .10, -.55, (.03, .24, .24))))
    b = H_.burghi()
    P = pillar(2.2, .16)
    K.light("SPOT", (-1.5, -3.5, 5.5), 1500, (1, .84, .55), .2, (0, .2, .9), angle=44, blend=.4)
    K.light("SPOT", (3.5, -2.5, 5.), 600, (1, .72, .36), .2, (1, .2, .9), angle=44, blend=.4)
    d = T.we(7) - T.w(7) + .3

    def anim(t, lt, u):
        WS.move(t)
        k = ease(seg(lt, .4, 1.5))
        z_ = lerp(.30, .74, k)
        P.location, P.rotation_euler = (-.28, -.16, z_ + .02 * math.sin(lt * 5)), (lt * .5, .05 * math.sin(lt * 2), .04)
        for i, F in enumerate(CW[:3]):
            F.pose(t, look=(.2 * math.sin(lt * 2 + i), .5 * k), wide=.6 * k, mouth=.3 + .4 * abs(math.sin(lt * 6 + i)) * k, arms=(lerp(.7, 1.55, k), lerp(.7, 1.55, k)), nod=-.05 * k, hop=.02 * abs(math.sin(lt * 8 + i)), blink=lt - .8 - .4 * i)
        c = seg(lt, d * .55, d * .62)
        CW[3].pose(t, look=(-.4, .5), wide=c, mouth=T.amp(t, "Z") * c, arms=(lerp(.4, 2.9, c) + .15 * math.sin(lt * 17) * c, lerp(.4, 2.9, c) - .15 * math.sin(lt * 17) * c), nod=-.15 * c, hop=.14 * abs(math.sin(lt * 9)) * c, blink=lt - 1.3)
        place(b, -1.80, -.15, 0, .85)
        C.act(t, 0, look=(.6, .2), wide=.8, brow=.6, yaw=.1, nod=-.05, arms=(1.1, 1.1), blink=lt - 1.8)
        cam((lerp(-2.4, .9, ease(u)), lerp(-4.3, -4.8, u), lerp(.75, 1.6, u)), (lerp(-.2, .15, u), .3, lerp(1.0, 1.15, u)), 25, roll=lerp(-.06, .06, u))
        return {}
    return anim


def column(par, x, y, h, r=.22, tilt=0., broken=False):
    E = K.empty("col", (x, y, 0), par)
    E.rotation_euler.y = tilt
    m = K.pbr("clm", (.62, .66, .52), .7, bump=.5, bscale=8, col2=(.36, .48, .38), cscale=1.5)
    n = 40
    pr = [(r * 1.35, 0), (r * 1.35, .10), (r * 1.1, .14), (r, .22), (r * .84, h * .95), (r * .95, h), (r * 1.2, h + .06)]
    V.lathe("cl", pr, m, E, n=n, wave=.0)
    for i in range(12):
        a = i * 2 * PI / 12
        K.tube("cl", [(r * .99 * math.cos(a), r * .99 * math.sin(a), .22), (r * .92 * math.cos(a), r * .92 * math.sin(a), h * .5), (r * .84 * math.cos(a), r * .84 * math.sin(a), h * .95)], .022, m, E)
    if not broken:
        K.prim("cube", "cl", m, E, loc=(0, 0, h + .12), scale=(r * 1.5, r * 1.5, .07), size=2, bevel=.02)
    return E


def s_city(S, T):
    """A sunken city?! His dream: columns in green water, a temple with fish in the windows; and on the throne, in a crown made of forks, the king of Atlantis: himself."""
    K.world((.01, .10, .10), 1)
    H_.gradient((0, 16, -1), (60, 20), [(0, (.02, .34, .32)), (.4, (.01, .20, .22)), (1, (.004, .08, .11))], 1.)
    g = K.terrain("gd", TB.painted("gdc", .95, .5, 5.), (30, 20), 130, lambda x, y: .14 * K.fbm(x * .4, y * .4, 1, 4))
    g.location.y = 4
    TB.paint(g, lambda c, n: TB.mix((.60, .46, .24), (.10, .28, .20), .5 + K.fbm(c.x * .6, c.y * .6, 0, 3)))
    for i, x in enumerate((-2.6, -1.5, 1.5, 2.6)):
        column(None, x, 1.9, 2.5, .22)
    K.prim("cube", "ar", K.pbr("clm", (.62, .66, .52), .7, bump=.5, bscale=8), None, loc=(0, 1.9, 2.78), scale=(3.1, .34, .13), size=2, bevel=.03)
    K.mesh("ar", [(-3.2, 1.62, 2.92), (3.2, 1.62, 2.92), (0, 1.62, 3.95), (-3.2, 2.2, 2.92), (3.2, 2.2, 2.92), (0, 2.2, 3.95)], [(0, 1, 2), (3, 5, 4), (0, 2, 5, 3), (1, 4, 5, 2)], K.pbr("clm", (.62, .66, .52), .7, bump=.5, bscale=8), None, smooth=False)
    for x, y, h, tl in ((-4.6, 4.4, 1.8, .15), (4.4, 3.6, 1.4, -.2), (5.6, 6.0, 2.6, 0), (-6.0, 7.0, 2.9, 0)):
        column(None, x, y, h, .24, tl, True)
    for i, (x, w) in enumerate(((0, 1.5), (0, 1.15), (0, .85))):
        K.prim("cube", "sp", K.pbr("clm", (.62, .66, .52), .7, bump=.5, bscale=8), None, loc=(0, .9 + .12 * i, .08 + .15 * i), scale=(w, .75 - .12 * i, .08), size=2, bevel=.02)
    TH = K.empty("th", (0, 1.15, .46))
    rd = K.pbr("prt", H_.RED, .55)
    for x, y, z_, a, b_, c in ((0, .20, .75, .44, .06, .75), (0, -.1, .16, .42, .34, .16), (-.46, -.08, .42, .05, .30, .06), (.46, -.08, .42, .05, .30, .06)):
        K.prim("cube", "th", H_.GOLD() if a < .1 else rd, TH, loc=(x, y, z_), scale=(a, b_, c), size=2, bevel=.03)
    b = H_.burghi(cap=False)
    HD = bpy.data.objects["b_head"]
    CR = K.empty("cr", (0, 0, .46), HD)
    K.prim("cylinder", "cr", H_.GOLD(), CR, loc=(0, 0, .03), radius=.185, depth=.07, vertices=50)
    for i in range(7):                                                                     # the forks
        a = i * 2 * PI / 7 + .22
        K.tube("cr", [(.18 * math.cos(a), .18 * math.sin(a), .05), (.19 * math.cos(a), .19 * math.sin(a), .13)] + [(.20 * math.cos(a), .20 * math.sin(a), .19)], .010, H_.GOLD(), CR)
        for k in (-1, 0, 1):
            t_ = Vector((-math.sin(a), math.cos(a), 0)) * .026 * k
            K.tube("cr", [(.20 * math.cos(a) + t_.x, .20 * math.sin(a) + t_.y, .18), (.205 * math.cos(a) + t_.x, .205 * math.sin(a) + t_.y, .22), (.21 * math.cos(a) + t_.x, .21 * math.sin(a) + t_.y, .28)], .006, H_.GOLD(), CR)
    TR = K.empty("tr", (0, 0, 0))                                                          # a mop for a trident
    K.tube("tr", [(0, 0, -.9), (0, 0, 0), (0, 0, .7)], .02, H_.GOLD(), TR)
    for k in (-1, 0, 1):
        K.tube("tr", [(0, 0, .55), (k * .13, 0, .66), (k * .13, 0, .92)], .017, H_.GOLD(), TR)
    FS = [H_.A.fish(None, c, (.95, .88, .7), 1.7, i) for i, c in enumerate(((1, .42, .03), (.95, .66, .06), (.85, .12, .02), (1, .42, .03), (.95, .66, .06), (.85, .12, .02)))]
    mv = H_.A.bubbles(60, ((-3.5, 3.5), (-.5, 4), (0, 4)), 3)
    K.light("SPOT", (-1.5, -3.2, 5.5), 1300, (1, .92, .66), .2, (0, .8, 1.2), angle=36, blend=.5)
    K.light("AREA", (3, -3, 2.5), 140, (.40, 1, .85), 1.8, (0, 1, 1.2)).visible_glossy = False

    def anim(t, lt, u):
        try:
            mv(t)
        except TypeError:
            pass
        w = math.sin(lt * 3)
        place(b, 0, .92, .78, .06 * w)
        C.act(t, T.amp(t, "B"), look=(.3 * w, .2), wide=.9, brow=1., yaw=.2 * w, tilt=.05 * w, nod=-.06, arms=(1.35, 2.0 + .3 * w), blink=lt - 1.3)
        bpy.context.view_layer.update()
        h = bpy.data.objects["b_hand.-1"].matrix_world.translation
        TR.location, TR.rotation_euler = (h.x - .02, h.y - .03, h.z), (0, -.08, 0)
        for i, (E, m_) in enumerate(FS):
            m_(lt)
            a = lt * .9 + i * 2 * PI / 3
            E.location = ((-1.55, 1.55)[i % 2] + .75 * math.cos(a), 1.5 + .75 * math.sin(a), 1.75 + .25 * (i // 2) + .15 * math.sin(lt * 2 + i))
            E.rotation_euler.z = a - PI / 2
        cam((lerp(-1.5, .3, ease(u)), lerp(-4.8, -3.7, u), lerp(.7, 1.45, u)), (lerp(-.05, .02, u), 1, lerp(1.65, 1.62, u)), 24, roll=lerp(-.07, .05, u))
        return {}
    return anim


def s_born(S, T):
    """No, something stranger. A shallow bowl of sea water under a hot lamp; the water sinks, a white ring stays on the glass, and then, out of nothing, flowers of stone grow on the bottom."""
    H_.room((.10, .26, .20), low=False, tgt=(0, 0, .9), y=2.4, w=(.05, .05, .04), light=.55)
    K.prim("cube", "tb", K.pbr("tbt", (.30, .11, .035), .4, coat=.5, bump=.4, bscale=6), None, loc=(0, .1, .70), scale=(2.2, .8, .04), size=2, bevel=.02)
    BW = K.empty("bw", (.30, -.08, .74))
    V.lathe("bw", [(0, .015), (.42, .02), (.60, .16), (.64, .30), (.665, .30), (.625, .14), (.43, .0), (0, .0)], K.pbr("gls", (.80, .95, .92), .02, coat=1., alpha=.12), BW, n=90)
    WT = K.prim("cylinder", "wt", K.pbr("wtx", (.02, .44, .44), .05, coat=1., alpha=.55, emit=(.0, .25, .25), es=.3), BW, radius=1., depth=1., vertices=80)
    RN = [K.prim("torus", "rn", K.pbr("smn", (.95, .92, .84), .9, bump=1., bscale=30), BW, loc=(0, 0, z_), major_radius=r, minor_radius=.008, major_segments=90) for z_, r in ((.24, .618), (.19, .600), (.14, .572))]
    gy = H_.gypsum((.98, .74, .34), .12, .82)
    q = random.Random(8)
    CR = []
    for i in range(46):
        a, r = i * 2.4, .40 * math.sqrt((i + .5) / 46)
        h = q.uniform(.12, .30) * (1.2 - r)
        E = H_.crystal((r * math.cos(a), r * math.sin(a), .02), h, h * .13, (q.uniform(-.6, .6), q.uniform(-.6, .6)), a, gy, BW)
        CR.append((E, q.uniform(0, .55)))
    LP = K.empty("lp", (.30, .25, 2.1))
    V.lathe("lp", [(.06, .30), (.10, .28), (.30, .0), (.285, .0), (.09, .25), (0, .26)], K.pbr("lpm", (.85, .24, .03), .35, coat=.6), LP, n=60)
    K.prim("uv_sphere", "lp", K.pbr("lpb", (1, .86, .5), .4, emit=(1, .72, .30), es=9.), LP, loc=(0, 0, .07), radius=.085, segments=30, ring_count=18)
    LP.rotation_euler = (-.25, 0, 0)
    K.light("SPOT", (.30, .15, 2.05), 420, (1, .80, .46), .06, (.30, -.08, .8), angle=62, blend=.5)
    z = H_.ziad((-.85, .55, 0), .65)
    SM = [(K.prim("uv_sphere", "st", K.pbr("stm", (1, .98, .92), 1., alpha=.14), None, segments=18, ring_count=12), i / 12, random.Random(i).uniform(-.35, .35)) for i in range(12)]
    d = T.we(9) - T.w(9) + .3

    def anim(t, lt, u):
        k = ease(seg(lt, .5, d * .72))
        L = lerp(.25, .008, k)
        r = lerp(.60, .44, k)
        WT.scale, WT.location = (r, r, L), (0, 0, .018 + L / 2)
        for i, o in enumerate(RN):
            o.scale = (1, 1, 1) if L < (.24, .19, .14)[i] else (.001,) * 3
        for E, a in CR:
            s = seg(lt, d * (.32 + a), d * (.32 + a) + .5)
            E.scale = (max(.001, 1 - (1 - s) ** 3),) * 3
        hands(z, HANG, ((.42, -.42, 1.12, .1, .2), (-.34, -.24, 1.04, .1, .7)), ease(seg(lt, .1, .6)))
        K.face(z, brows=lerp(.1, .9, seg(lt, d * .5, d * .6)), lids=.2, jaw=T.amp(t, "Z"), yaw=.15, pitch=.18, blink=lt - 2.)
        S3.wear(z)
        for o, a, x in SM:
            f = (lt * .45 + a) % 1
            o.location, o.scale = (.30 + x + .05 * math.sin(f * 9), -.08, .95 + .75 * f), ((.03 + .09 * f) * math.sin(PI * f) * (1 - k * .8) + .0005,) * 3
        cam((lerp(1.3, .2, ease(u)), lerp(-2.9, -1.75, ease(u)), lerp(1.75, 1.45, u)), (lerp(-.05, .20, u), .0, lerp(1.10, .98, u)), 25, roll=lerp(.06, -.05, u))
        return {}
    return anim


def s_desert(S, T):
    """Under the sea... a desert?! One picture in two halves: above, turquoise waves, swimmers, a red ball; the camera sinks through the water, the mud, and comes out over a white desert, where he stands in his swimming ring."""
    K.world((.10, .10, .08), 1)
    H_.gradient((0, 26, 2.2), (90, 18), H_.SKY["day"]["sky"], .95)
    H_.gradient((0, 25.5, -9.6), (90, 11.4), [(0, (1, .72, .34)), (.4, (1, .56, .18)), (1, (.70, .30, .09))], .85)
    WS = N.Sea((.01, .34, .36), 20, -2.0, 25, 150, 100, 1.)
    WS.o.location.z = 3.6
    n = 120
    xs = np.linspace(-22, 22, n)
    f1 = lambda x, z_, s: z_ + .12 * K.fbm(x * .4, z_, s, 4)
    FZ = [(3.5, 2.2, K.pbr("wcu", (.01, .30, .32), .2, coat=.6, emit=(.0, .22, .23), es=.55)), (2.2, 1.55, K.pbr("mu1", (.40, .24, .11), .95, bump=.8, bscale=5)), (1.55, 1.0, K.pbr("mu2", (.28, .15, .07), .95, bump=.8, bscale=5))]
    for a, b_, m in FZ:                                                                    # the cut edge of the water and of the mud, at y = -2
        K.mesh("cu", [(x, -2.0, f1(x, a, 1) if a < 3.5 else 3.62) for x in xs] + [(x, -2.0, f1(x, b_, 1)) for x in xs], [(i, i + 1, n + i + 1, n + i) for i in range(n - 1)], m, None, smooth=False)
    K.mesh("ce", [(-40, -2, 1.0), (40, -2, 1.0), (40, 26, .2), (-40, 26, .2)], [(0, 1, 2, 3)], K.pbr("mu2", (.28, .15, .07), .95, bump=.8, bscale=5), None, smooth=False)
    H_.salt((90, 34), -7., 1.2, y0=-8)
    H_.walls(20, 4.2, 5, 60, z=-7., n=200)
    BL = K.prim("uv_sphere", "ba", K.pbr("bll", (.85, .12, .02), .3, coat=.8), None, radius=.34, segments=40, ring_count=24)
    SW = []
    for i, x in enumerate((-1.7, 1.5)):
        F = TB.Farmer((x, 1.4 + i, 3.1), .2 - .4 * i, ((.95, .56, .05), (.02, .30, .28))[i], 1.5, False)
        K.prim("torus", "rg", K.pbr("rgg%d" % i, ((.90, .30, .03), (.95, .72, .10))[i], .3, coat=.8), F.B, loc=(0, 0, .34), major_radius=.27, minor_radius=.085, major_segments=50)
        SW.append(F)
    b = H_.burghi()
    K.prim("torus", "rg", K.pbr("rgg0", (.90, .30, .03), .3, coat=.8), bpy.data.objects["b_body"], loc=(0, 0, .12), scale=(1, .92, 1), major_radius=.36, minor_radius=.10, major_segments=60)
    K.light("AREA", (-3, -6, 7), 500, (1, .86, .62), 2, (0, 1, 4)).visible_glossy = False
    K.light("SUN", (0, 0, -1.2), 0.0, (1, .8, .5), .1, None)
    K.light("AREA", (0, 6, -.6), 900, (1, .84, .58), 9, (0, 6, -7)).visible_glossy = False
    K.light("AREA", (-3, -5, -3.0), 330, (1, .82, .56), 2, (0, 0, -6)).visible_glossy = False
    K.light("AREA", (3, -4, -4.6), 120, (.45, .9, .85), 2, (0, 0, -6)).visible_glossy = False
    d = T.we(10) - T.w(10) + .3

    def anim(t, lt, u):
        WS.move(t)
        k = ease(seg(lt, .55, d * .85))
        for i, F in enumerate(SW):
            F.E.location.z = 3.12 + N.swell(F.E.location.x, F.E.location.y, t)
            F.pose(t, look=(.3 - .6 * i, .3), mouth=.8, arms=(2.4 + .5 * math.sin(lt * 9 + i), 2.4 - .5 * math.sin(lt * 9 + i)), blink=lt - .6)
        a = (lt * 1.1) % 1
        BL.location = (lerp(-1.5, 1.4, a if int(lt * 1.1) % 2 == 0 else 1 - a), 1.6, 4.7 + 1.0 * math.sin(PI * a))
        place(b, .15, .2, -7., .1 * math.sin(lt * 3))
        s = T.amp(t, "B")
        C.act(t, s, look=(0, .9 * (1 - seg(lt, d * .8, d))), wide=1., brow=-.9, nod=-.18, arms=(1.0 + .5 * s, 1.0 + .5 * s), blink=lt - d * .9)
        cam((lerp(-1.4, .5, u), lerp(-7.2, -4.2, k), lerp(4.5, -5.7, k)), (lerp(-.2, .1, u), .3, lerp(4.2, -6.0, k)), 24, roll=lerp(-.05, .05, u))
        return {}
    return anim
