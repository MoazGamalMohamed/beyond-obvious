"""FILM 16, scene 5: the loudest one.

Lines: 0 B what is this?! the whole radio shook! | 1 Z this is the most famous mystery sound in the sea; it was recorded in 97 | 2 B it must be a monster, a monster as big as a city! | 3 Z many believed that; instruments thousands of kilometres apart heard it | 4 B close the line! I do not want to talk to it! |
5 Z do not be afraid, it has no mouth | 6 B a monster without a mouth?! that is worse! | 7 Z it is ice; a mountain of ice that breaks | 8 B all this terror... from an ice cube?! | 9 Z a cube bigger than our whole neighbourhood! | 10 B and who is left on the line? | 11 Z only one is left; he never closed the line
"""
import math
import random

try:
    import bpy
    import cast as C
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
SOURCES = [(1, 9, "NOAA")]


def shots(T):
    w = T.w
    return [dict(t0=0, f=live(s_quake)), dict(t0=w(0) - .3, f=live(s_under)), dict(t0=w(1) - .3, f=live(s_drum)), dict(t0=w(2) - .3, f=live(s_city)), dict(t0=w(3) - .3, f=live(s_planet)), dict(t0=w(4) - .3, f=live(s_hang)), dict(t0=w(5) - .3, f=live(s_teeth)),
            dict(t0=w(6) - .3, f=live(s_torch)), dict(t0=w(7) - .3, f=live(s_ice)), dict(t0=w(8) - .3, f=live(s_cube)), dict(t0=w(9) - .3, f=live(s_block)), dict(t0=w(10) - .3, f=live(s_board)), dict(t0=w(11) - .3, f=live(s_last))]


class Monster:
    """Burghi's monster: a fat deep-sea body with a town on its back, two eyes like lighthouses, a mouth full of teeth on J (jaw) and TE (teeth, can be taken out). 2 long, nose at -y."""

    def __init__(self, loc=(0, 0, 0), s=1., rot=0., town=True):
        E = self.E = K.empty("mon", loc)
        E.scale, E.rotation_euler = (s,) * 3, (0, 0, rot)
        m = K.pbr("mon", (.045, .11, .055), .6, coat=.5, bump=.6, bscale=9, col2=(.10, .13, .030), cscale=4)
        n, k = 60, 50
        v = []
        for j in range(k):
            q = j / (k - 1)
            r = np.interp(q, (0, .05, .18, .4, .65, .85, 1), (.30, .46, .60, .62, .42, .16, .03))
            for i in range(n):
                a = 2 * PI * i / n
                v.append((r * 1.05 * math.cos(a), -.75 + 2.0 * q, r * .80 * math.sin(a) + .10 * q))
        K.mesh("mo", v, [(j * n + i, (j + 1) * n + i, (j + 1) * n + (i + 1) % n, j * n + (i + 1) % n) for j in range(k - 1) for i in range(n)], m, E)
        K.prim("uv_sphere", "mo", R.mat("momo", (.16, .028, .010), .5, coat=.8), E, loc=(0, -.70, -.02), scale=(.36, .10, .24), segments=40, ring_count=24)
        self.J = K.empty("moj", (0, -.62, -.16), E)
        o = K.prim("uv_sphere", "mo", m, self.J, loc=(0, -.10, -.12), scale=(.44, .26, .14), segments=40, ring_count=24)
        TE = self.TE = K.empty("mot", (0, 0, 0), E)
        iv = R.mat("ivo", (.84, .74, .46), .3, coat=.8)
        for i in range(9):
            a = lerp(-1.15, 1.15, i / 8)
            K.prim("cone", "te", iv, TE, loc=(.36 * math.sin(a), -.52 - .26 * math.cos(a), .13), rot=(PI, 0, 0), radius1=.040, radius2=.002, depth=.17, vertices=16)
            K.prim("cone", "te", iv, TE, loc=(.34 * math.sin(a + .12), -.52 - .27 * math.cos(a), -.17), radius1=.036, radius2=.002, depth=.15, vertices=16)
        self.gm = K.tube("te", [(.36 * math.sin(a), -.52 - .26 * math.cos(a), .20) for a in np.linspace(-1.2, 1.2, 20)], .035, R.mat("gum", (.42, .10, .030), .4, coat=.8), TE)
        self.ey = []
        for sd in (-1, 1):
            e = K.empty("moe", (sd * .30, -.52, .44), E)
            K.prim("uv_sphere", "mo", D.AMBER(1.6), e, radius=.15, segments=36, ring_count=22)
            p = K.prim("uv_sphere", "mo", D.BLACK(), e, loc=(0, -.125, 0), scale=(.045, .040, .10), segments=24, ring_count=16)
            K.prim("torus", "mo", m, e, loc=(0, .02, 0), rot=(PI / 2, 0, 0), major_radius=.15, minor_radius=.035, major_segments=40)
            self.ey.append(p)
            K.mesh("mof", [(sd * .55, -.25, -.1), (sd * 1.05, .0, .05), (sd * 1.10, .30, -.05), (sd * .85, .45, -.15), (sd * .50, .40, -.1)], [(0, 1, 2, 3, 4)], m, E).modifiers.new("t", "SOLIDIFY").thickness = .04
        if town:
            q = random.Random(4)
            wm = R.mat("tow", (.09, .085, .045), .8)
            wl = K.pbr("tol", (1, .6, .2), .4, emit=(1, .50, .09), es=1.7)
            for i in range(46):
                y = q.uniform(-.25, .85)
                r = np.interp((y + .75) / 2, (0, .05, .18, .4, .65, .85, 1), (.30, .46, .60, .62, .42, .16, .03))
                a = q.uniform(.75, PI - .75)
                h = q.uniform(.10, .34) * (1 if i % 7 else 1.6)
                x, z = r * 1.05 * math.cos(a), r * .8 * math.sin(a) + .05 * (y + .75)
                b = q.uniform(.030, .055)
                K.prim("cube", "to", wm, E, loc=(x, y, z + h / 2 - .03), scale=(b, b, h / 2 + .03), size=2)
                for j in range(int(h / .05)):
                    for sx in (-.5, .5):
                        if q.random() < .65:
                            K.prim("cube", "to", wl, E, loc=(x + sx * b, y - b - .002, z + .04 + j * .05), scale=(.009, .003, .012), size=2)

    def look(self, x, z=0.):
        for p in self.ey:
            p.location.x, p.location.z = .05 * x, .05 * z


def s_quake(S, T):
    """The lamps swing. The deepest BLOOP in the world: the whole round studio jumps once; twelve tins hop off the shelf and roll; Burghi slides over the desk from left to right, claws in the wood."""
    tk = D.studio(seed=6)
    b = D.burghi()
    P = D.Phone((.45, -.02, .83), 1., -.3)
    BN = [D.beans((-1.0 + .19 * i, .62, 2.05), 1.15, None, i) for i in range(12)]
    q = np.random.default_rng(3)
    vx, t0 = q.uniform(-.7, .7, 12), .70 + .07 * q.permutation(12)

    def anim(t, lt, u):
        e = lt - .55
        j = (math.exp(-e * 1.7) * math.sin(e * 15)) if e > 0 else 0.
        tk(t, .3, .9)
        P.ring(t, 1.2 if e > 0 else 0)
        P.E.location = (.45 + .5 * j * .4, -.02, .83 + .10 * abs(j))
        for i, o in enumerate(BN):
            f = max(0, lt - t0[i])
            x0, y0, z0 = -1.0 + .19 * i, .62, 2.05
            z = z0 - 4.9 * f * f
            if z < .90:
                f1 = math.sqrt((z0 - .90) / 4.9)
                g = f - f1
                z = .90 + max(0, 1.6 * g - 4.9 * g * g)
                if g > .33:
                    z = .90
            o.location = (x0 + vx[i] * f, y0 - .55 * min(f, .9), z)
            o.rotation_euler = (min(PI / 2, f * 5), 0, f * 6 * vx[i])
        x = .45 * math.sin(max(0, e) * 2.4) * (e > 0)
        bu(T, t, lt, b, -.15 + x, .45, .15 - x, z=.05 + .12 * abs(j), look=(.4 * math.sin(lt * 9), .5), wide=.4 + .9 * (e > 0), brow=.7, tilt=.35 * j, arms=(1.3 + 1.2 * (e > 0), 1.3 + 1.2 * (e > 0)), blink=9)
        cam((lerp(-.5, .5, ease(u)) + .10 * j, lerp(-2.7, -2.3, u), 1.45 + .12 * j), (0, .2, 1.22 - .06 * j), 26, roll=lerp(.03, -.05, u) + .16 * j)
        return {}
    return anim


def s_under(S, T):
    """What is this?! Under the desk: Burghi with a tin of beans as a helmet, both arms round the leg of the desk; dust trickles; one last tin rolls into the picture and falls over."""
    tk = D.studio(seed=6, bench=False)
    b = D.burghi()
    HB = D.beans((0, .0, .46), 2.0, bpy.data.objects["b_head"], 3)
    B2 = D.beans((0, 0, 0), 1.6, None, 1)
    for x in (-1.0, 1.0):
        K.prim("cube", "leg", D.WOOD(), None, loc=(x, .30, .60), scale=(.07, .07, .62), size=2, bevel=.02)
    K.prim("cube", "leg", D.WOOD(), None, loc=(0, .35, 1.36), scale=(1.5, .70, .06), size=2, bevel=.02)
    DU = W.Dots(90, (1, .82, .50), .4, "dus")
    q = np.random.default_rng(3)
    A = q.random((90, 3))

    def anim(t, lt, u):
        tk(t)
        s = .012 * math.sin(lt * 46) * (1 - .6 * u)
        bu(T, t, lt, b, .42 + s, .40, -.10, z=-.32, look=(.9 * math.sin(lt * 3.2), .6), wide=1.2, brow=.9, tilt=.06 * math.sin(lt * 5), arms=(1.6, 1.9), blink=lt - 1.5)
        x = lerp(-1.6, -.45, ease(seg(u, .0, .6)))
        f = seg(u, .62, .70)
        B2.location, B2.rotation_euler = (x, -.25, .09), (PI / 2 * (1 - f), 0, PI / 2 * 0 + x * 9 * (1 - f))
        f = (lt * .35 + A[:, 2]) % 1
        DU.set(np.column_stack([lerp(-1, 1, A[:, 0]), A[:, 1] * .8 - .2, 1.28 - 1.3 * f]), .0035 * (1 - f * .5))
        cam((lerp(-.75, .35, ease(u)), lerp(-2.1, -1.75, u), lerp(.42, .72, u)), (.18, .2, .74), 28, roll=lerp(-.09, .05, u))
        return {}
    return anim


def s_drum(S, T):
    """The most famous mystery sound in the sea, recorded in 97. A drum of paper as tall as Ziad turns under a needle; quiet, quiet, quiet; then the line climbs like a mountain; Ziad follows it with a finger."""
    tk = D.studio(seed=6, sign=False, bench=False)
    DR = K.empty("dru", (.35, .35, 1.25))
    K.prim("cylinder", "dr", R.mat("pap", (.80, .70, .46), .8, bump=.08), DR, rot=(0, PI / 2, 0), radius=.50, depth=1.5, vertices=120, bevel=.004)
    for s in (-1, 1):
        K.prim("cylinder", "dr", D.BRASS(), DR, loc=(s * .78, 0, 0), rot=(0, PI / 2, 0), radius=.54, depth=.05, vertices=100, bevel=.01)
        K.prim("cube", "drs", D.WOOD(), None, loc=(.35 + s * .86, .35, .62), scale=(.05, .12, .66), size=2, bevel=.02)
    ink = K.pbr("ink", (.36, .060, .012), .5)
    N = 900
    LN = K.mesh("inkl", [(0, 0, 0)] * (2 * N), [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(N - 1)], ink, DR)
    A = np.linspace(0, 1, N)
    y = .016 * np.sin(A * 260) + .012 * np.sin(A * 410 + 1) + .55 * np.exp(-((A - .62) / .055) ** 2) * np.sin((A - .62) * 330)
    y += .22 * np.exp(-((A - .62) / .13) ** 2) * np.sin(A * 210)
    ND = K.empty("nee", (0, 0, 0))
    K.tube("ne", [(0, 0, 0), (0, -.10, .10), (0, -.10, .52)], .010, D.BRASS(), ND)
    K.prim("uv_sphere", "ne", ink, ND, radius=.018, segments=16, ring_count=10)
    z = D.ziad((-.82, .02, 0), .55)

    def anim(t, lt, u):
        tk(t, .2, .3)
        g = lerp(.30, .78, u)
        a = (A - g) * 9.0
        on = (A <= g) & (a > -5.2)
        ang = -PI / 2 - .35 + a * 1.
        V_ = np.zeros((2 * N, 3))
        for k, d in enumerate((-.009, .009)):
            V_[k::2] = np.column_stack([y + d, .505 * np.cos(ang), .505 * np.sin(ang)])
        V_[0::2][~on] = V_[1::2][~on] = (0, 0, 0)
        LN.data.vertices.foreach_set("co", V_.astype(np.float32).ravel())
        LN.data.update()
        yy = float(np.interp(g, A, y))
        p = Vector((.35 + yy, .35 + .515 * math.cos(-PI / 2 - .35), 1.25 + .515 * math.sin(-PI / 2 - .35)))
        ND.location = p
        zi(T, t, z, (.34 + .06 * math.sin(lt * 5), -.42, 1.24 + .12 * u, -1.5, .4), None, 1., brows=.4, lean=.06, yaw=-.15, blink=lt - 1.9)
        cam((lerp(.9, -.1, ease(u)), lerp(-2.7, -2.2, u), lerp(1.7, 1.35, u)), (-.02, .2, 1.22), 27, roll=lerp(-.06, .05, u))
        return {}
    return anim


def s_city(S, T):
    """A monster, a monster as big as a city! Out of the night sea it rises, water runs off it, a whole town with lit windows on its back, its eyes two lighthouses; in front of it, tiny, the real lighthouse."""
    D.nightsky()
    SE = D.Sea(.7, x=60, y1=60)
    M = Monster((0, 0, 0), 11., 0)
    LH, beam = D.lighthouse()
    LH.location, LH.scale = (-5.2, 9, .2), (.42,) * 3
    n = 200
    SP = W.Dots(n, (.8, 1, .75), .5, "spl")
    q = np.random.default_rng(1)
    A = q.random((n, 4))
    K.light("AREA", (-10, 4, 16), 5200, (.45, 1, .68), 8, (0, 24, 4)).visible_glossy = False
    K.light("AREA", (12, 2, 9), 3600, (1, .66, .26), 7, (0, 24, 3)).visible_glossy = False

    def anim(t, lt, u):
        SE.tick(t)
        k = ease(seg(u, 0, .75))
        M.E.location = (1.2, 27 - 3 * u, lerp(-9.5, 1.9, k))
        M.E.rotation_euler = (lerp(.35, .02, k), .03 * math.sin(lt * 2), -.10 + .10 * u)
        M.J.rotation_euler.x = .55 * ease(seg(u, .45, .75))
        M.look(-.6, -.8)
        a = 2 * PI * A[:, 0]
        f = (lt * .8 + A[:, 1]) % 1
        SP.set(np.column_stack([1.2 + 7.4 * np.cos(a) * (1 + .15 * f), 24 + 6.5 * np.sin(a) - 1, .1 + (1 + 3.2 * A[:, 2]) * 4 * f * (1 - f)]), (.03 + .09 * A[:, 3]) * (1 - f))
        cam((lerp(-7.5, -5.0, ease(u)), lerp(-3.5, -1.5, u), lerp(1.0, 2.4, u)), (lerp(-1.2, .0, u), 22, lerp(3.0, 4.6, u)), 24, roll=lerp(-.08, .06, u))
        return {}
    return anim


def s_planet(S, T):
    """Instruments thousands of kilometres apart heard it. The whole ocean as one small round planet; far apart sit two buoys with telephones; from the bottom of the ball one ring of light runs over the curve and reaches both: both ring."""
    D.nightsky()
    PL = K.empty("pla", (0, 3.2, 0))
    m = K.pbr("plw", (.012, .13, .095), .10, coat=1., bump=.5, bscale=2.2, col2=(.02, .22, .12), cscale=1.4)
    K.prim("uv_sphere", "pl", m, PL, radius=2.0, segments=120, ring_count=80)
    BU = []
    for i, a in enumerate((-1.02, 1.02)):
        d = Vector((math.sin(a), -.30, math.cos(a))).normalized()
        E, P, lamp = D.buoy()
        E.parent = PL
        E.location, E.scale = d * 1.97, (.50,) * 3
        E.rotation_euler = d.to_track_quat("Z", "Y").to_euler()
        BU.append((E, P, d))
    ax = Vector((.0, -.62, -.42)).normalized()
    RG = [K.prim("torus", "rg", K.pbr("rin%d" % i, (1, .5, .05), .4, emit=(1, .46, .05), es=1.5 - .4 * i), PL, rot=ax.to_track_quat("Z", "Y").to_euler(), major_radius=1, minor_radius=.013, major_segments=140) for i in range(3)]
    LP = K.prim("uv_sphere", "sr", D.AMBER(3.), PL, loc=ax * 2.0, radius=.05, segments=24, ring_count=16)
    D.key(3.2, (0, 3, 0))

    def anim(t, lt, u):
        PL.rotation_euler = (0, .06 * math.sin(lt * .8), lerp(-.16, .16, u))
        w = lerp(0, 2.3, ease(seg(u, .06, .62)))
        for i, r in enumerate(RG):
            a = max(.001, w - .16 * i)
            r.location = ax * 2.015 * math.cos(a)
            s = 2.015 * math.sin(a)
            r.scale = (s, s, 1)
        LP.scale = (1 + .4 * math.sin(lt * 10),) * 3
        for E, P, d in BU:
            hit = math.acos(max(-1, min(1, d.dot(ax))))
            P.ring(t, 1.3 if w > hit else 0)
        cam((lerp(-1.6, 1.4, ease(u)), lerp(-4.9, -4.2, u), lerp(.2, 1.1, u)), (0, 3.2, .25), 30, roll=lerp(.09, -.07, u))
        return {}
    return anim


def s_hang(S, T):
    """Close the line! Burghi sits with his whole weight on the telephone, holds the receiver down with both claws; the telephone hops with him over the desk like a young horse."""
    tk = D.studio(seed=6)
    b = D.burghi()
    P = D.Phone((0, 0, .83), 1.55, 0)
    w = bpy.data.objects.get("b_wheel")

    def anim(t, lt, u):
        tk(t, .3, .7)
        j = abs(math.sin(lt * 8.5))
        s = math.sin(lt * 8.5)
        x = lerp(-.45, .40, u) + .05 * math.sin(lt * 3)
        P.ring(t, 1.6)
        P.E.location, P.E.rotation_euler = (x, -.02, .83 + .13 * j), (.10 * s, .14 * math.sin(lt * 4.25), .25 * math.sin(lt * 2))
        bu(T, t, lt, b, x + .03 * s, .12, .15 * s, z=1.02 + .15 * j, look=(0, -.5), wide=1., brow=-.8, tilt=.16 * s, nod=.10, arms=(1.0 + .9 * j, 1.0 + .9 * (1 - j)), blink=lt - .8)
        cam((lerp(.9, -.5, ease(u)), lerp(-3.1, -2.7, u), lerp(1.35, 1.65, u)), (0, .1, 1.80), 25, roll=lerp(.06, -.06, u) + .02 * s)
        return {}
    return anim


def s_teeth(S, T):
    """Do not be afraid, it has no mouth. On Ziad's hand the monster made of clay, as big as a cat; with two fingers Ziad takes out its teeth like an old man's; the monster looks ashamed."""
    tk = D.studio(seed=6, sign=False)
    z = D.ziad((-.42, .62, 0), .12)
    M = Monster((.24, .02, 1.12), .36, -.35)
    K.prim("cylinder", "sta", D.WOOD(), None, loc=(.24, .08, .88), radius=.20, depth=.10, vertices=50, bevel=.01)

    def anim(t, lt, u):
        tk(t, .2, .2)
        k = ease(seg(u, .28, .55))
        q = Vector((.0, -.50 * k * 1.3, .55 * k))
        M.TE.location = q
        M.TE.rotation_euler = (.5 * k + .10 * math.sin(lt * 14) * k, 0, 0)
        M.J.rotation_euler.x = .35 * (1 - k)
        M.J.scale = (1, 1, 1 - .5 * k)
        M.E.location.z = 1.12 + .01 * math.sin(lt * 4)
        M.look(-.6 + 1.0 * k, -.9 * k)
        bpy.context.view_layer.update()
        p = z.matrix_world.inverted() @ (M.TE.matrix_world @ Vector((-.42, -.60, .10)))
        zi(T, t, z, None, (p.x, p.y, p.z, -1.2, .8), 1., brows=.5, lean=.05, yaw=-.35, pitch=.12, blink=lt - 1.)
        cam((lerp(-.6, .35, ease(u)), lerp(-1.9, -1.55, u), lerp(1.5, 1.38, u)), (.04, .2, 1.34), 29, roll=lerp(.05, -.05, u))
        return {}
    return anim


def s_torch(S, T):
    """A monster without a mouth?! That is worse! Dark; Burghi under a blanket with a torch under his chin; behind him on the wall the shadow of the monster, huge, without a mouth, bends over him."""
    K.world((.006, .016, .012), 1)
    K.prim("cube", "wal", R.mat("wal", (.13, .24, .11), .9, bump=.2, bscale=5), None, loc=(0, 2.4, 2), scale=(6, .05, 3), size=2)
    K.prim("cube", "wal", D.WOOD(), None, loc=(0, 1, -.05), scale=(6, 3, .05), size=2)
    M = Monster((.1, -6, -8), 1., 0, False)
    b = D.burghi()
    n, m = 60, 40
    V_ = []
    for j in range(m):
        q = j / (m - 1)
        for i in range(n):
            a = lerp(-2.35, 2.35, i / (n - 1)) + PI / 2
            r = np.interp(q, (0, .12, .35, .6, 1), (.06, .52, .62, .66, .95)) * (1 + .05 * math.sin(a * 9) * q)
            V_.append((r * math.cos(a), r * .85 * math.sin(a) + .04, np.interp(q, (0, .12, .35, .6, 1), (1.98, 1.86, 1.45, .95, .0))))
    BK = K.mesh("blk", V_, [(j * n + i, j * n + i + 1, (j + 1) * n + i + 1, (j + 1) * n + i) for j in range(m - 1) for i in range(n - 1)], R.mat("qui", (.07, .24, .11), .9, bump=.6, bscale=30, col2=(.55, .30, .04), cscale=3), None)
    BK.modifiers.new("t", "SOLIDIFY").thickness = .03
    TO = K.empty("tor", (0, 0, 0))
    K.prim("cylinder", "to", D.BRASS(), TO, loc=(0, 0, -.12), radius=.035, depth=.24, vertices=30)
    V.lathe("to", [(.035, 0), (.075, .08), (.070, .08), (.03, .0)], D.BRASS(), TO, n=40)
    K.prim("cylinder", "to", D.AMBER(4.), TO, loc=(0, 0, .07), radius=.066, depth=.006, vertices=40)
    K.light("SPOT", (0, -.62, .55), 46, (1, .72, .30), .05, (0, -.15, 1.35)).visible_glossy = False
    SH = K.pbr("shd", (.008, .040, .022), 1.)
    G_ = K.empty("shg", (0, 2.33, 1.8))
    K.prim("uv_sphere", "sh", SH, G_, scale=(1.55, .012, 1.05), segments=70, ring_count=40)
    for s in (-1, 1):
        K.prim("uv_sphere", "sh", SH, G_, loc=(s * .72, 0, .85), scale=(.42, .012, .42), segments=50, ring_count=30)
        K.prim("uv_sphere", "sh", D.AMBER(.8), G_, loc=(s * .72, -.02, .88), scale=(.24, .010, .24), segments=50, ring_count=30)
        K.prim("uv_sphere", "sh", SH, G_, loc=(s * .66, -.035, .84), scale=(.075, .010, .17), segments=40, ring_count=24)
        for i in range(4):
            K.tube("sh", [(s * 1.35, 0, -.25), (s * (1.75 + .08 * i), 0, .15 - .16 * i), (s * (1.95 + .04 * i), 0, -.10 - .24 * i)], .06, SH, G_, [1.4, 1., .2])
    K.light("AREA", (-2.6, -1.6, 2.6), 34, (.40, 1, .66), 1.4, (0, .2, 1.)).visible_glossy = False
    K.light("AREA", (0, 1.2, 4.2), 120, (1, .62, .22), 1.6, (0, 2.4, 2.2)).visible_glossy = False

    def anim(t, lt, u):
        s = .012 * math.sin(lt * 44)
        bu(T, t, lt, b, s, 0, .0, z=.02, look=(.3 * math.sin(lt * 2), .5 * u), wide=1.2, brow=.8, tilt=s, arms=(1.3, 1.5), blink=lt - 1.3)
        BK.location.x = s
        TO.location, TO.rotation_euler = (.04 + s, -.60, .62), (-.55, 0, 0)
        G_.location = (.25 * math.sin(lt * 1.4), 2.33, lerp(1.5, 2.75, ease(u)))
        G_.scale = (lerp(.9, 1.3, u), 1, lerp(.9, 1.3, u))
        cam((lerp(-.8, .5, ease(u)), lerp(-3.2, -2.4, u), lerp(.8, 1.0, u)), (0, .4, lerp(1.45, 1.85, u)), 24, roll=lerp(-.09, .06, u))
        return {}
    return anim


def s_ice(S, T):
    """It is ice; a mountain of ice that breaks. A wall of jade ice as high as towers; a crack runs down it; the front leans out slowly, breaks into blocks as big as houses, falls into the sea and throws up a white mountain of water."""
    K.world((.05, .10, .075), 1)
    H_.gradient((0, 90, -30), (320, 130), [(0, (.02, .07, .055)), (.23, (.12, .20, .11)), (.27, (.85, .62, .24)), (.36, (.55, .56, .28)), (.6, (.12, .34, .24)), (1, (.02, .13, .11))], 1.)
    K.light("SUN", (-12, -9, 9), 5.2, (1, .80, .46), .05, (0, 0, 0))
    K.light("SUN", (14, -3, 5), 1.3, (.40, 1, .72), .2, (0, 0, 0))
    SE = D.Sea(.5, (.012, .11, .085), x=90, y1=90)
    ice = K.pbr("ice", (.62, .86, .66), .35, coat=.6, bump=.8, bscale=.7, col2=(.16, .58, .42), cscale=.22)
    q = np.random.default_rng(4)
    nx, nz = 90, 40
    X = np.linspace(-46, 46, nx)

    def wall(y0, top):
        v = []
        for j in range(nz):
            for x in X:
                z = -2 + (top + 1.8 * K.fbm(x * .15, 3.1, 0, 4) + 2) * j / (nz - 1)
                v.append((x, y0 - 1.6 * K.ridge(x * .16, z * .12, 1.4, 4) + .06 * j, z))
        for j in range(12):
            for x in X:
                v.append((x, y0 + 2.6 + j * 4, top + 1.8 * K.fbm(x * .15, 3.1, 0, 4) + .3 * j + 1.2 * K.fbm(x * .1, j * .4, 5, 4)))
        k = nz + 12
        return K.mesh("wai", v, [(j * nx + i, j * nx + i + 1, (j + 1) * nx + i + 1, (j + 1) * nx + i) for j in range(k - 1) for i in range(nx - 1)], ice, None, smooth=False)
    wall(33, 13)
    BL = []
    for i in range(5):
        for j in range(5):
            o = K.prim("cube", "icb", ice, None, scale=(1.75 * q.uniform(.9, 1.1), 1.5, 1.55), size=2, bevel=.22)
            for v in o.data.vertices:
                v.co += Vector(q.uniform(-.13, .13, 3))
            BL.append((o, -4 + 3.3 * i, 1.2 + 2.9 * j, q.uniform(-.5, .5, 3)))
    n = 1400
    SP = W.Dots(n, (.86, 1, .82), .35, "spl")
    A = q.random((n, 5))
    b = D.lighthouse
    BO = D.Tin((-7.5, 13, 0), 1.5, .3, 1)

    def anim(t, lt, u):
        SE.tick(t)
        float_ = SE.h(-7.5, 13, t)
        BO.E.location.z = float_ + .3 * seg(u, .6, .9) * math.sin(lt * 4)
        BO.E.rotation_euler.x = .5 * seg(u, .6, .9) * math.sin(lt * 3)
        BO.set(t)
        f = max(0, lt - .5)
        for o, x, z, r in BL:
            d = .13 * (4 - (z - 1.2) / 2.9) * .5
            g = max(0, f - d)
            fall = min(z + 3.5, 1.9 * g * g)
            lean = .33 * g * g * (.4 + z * .07)
            o.location = (x + r[0] * g, 30.6 - lean * 1.6, z - fall)
            o.rotation_euler = (min(1.6, .22 * g * g), r[1] * g * .5, r[2] * g * .5)
        h = max(0, lt - 1.55)
        s = (h - A[:, 0] * .8)
        on = s > 0
        s = np.maximum(s, 0)
        a = 2 * PI * A[:, 1]
        r = 1.5 + 4.2 * A[:, 2] * s
        SP.set(np.column_stack([2.6 + (7 * (A[:, 3] - .5) * 2) + r * np.cos(a) * .7, 26.0 - .5 * r * abs(np.sin(a)), np.maximum(-.4, (5 + 8.5 * A[:, 4]) * s - 4.2 * s * s)]), (.05 + .20 * A[:, 2]) * on)
        cam((lerp(-9, -5, ease(u)), lerp(-1, 2, u), lerp(1.4, 3.2, u)), (lerp(-.5, 1.6, u), 28, lerp(6.4, 5.0, u)), 25, roll=lerp(.06, -.06, u) + .010 * math.sin(lt * 40) * seg(u, .4, .5))
        return {}
    return anim


def s_cube(S, T):
    """All this terror... from an ice cube?! A glass of tea on the desk with one cube of ice; Burghi's eye, huge behind a magnifier, comes near; the cube cracks: tick; Burghi jumps back."""
    tk = D.studio(seed=6, sign=False)
    b = D.burghi()
    G_ = K.empty("tea", (-.10, -.18, .82))
    gl = V.lathe("gl", [(.090, 0), (.095, .02), (.080, .14), (.105, .27), (.100, .27), (.075, .14), (.088, .025), (0, .02)], K.pbr("glt", (.85, 1, .9), .02, coat=1., alpha=.16), G_, n=60)
    V.lathe("gl", [(0, .025), (.086, .028), (.074, .14), (.092, .22), (0, .22)], K.pbr("tea", (.55, .16, .018), .05, coat=1., alpha=.80), G_, n=60)
    IC = K.prim("cube", "gl", K.pbr("cub", (.55, .92, .70), .06, coat=1., alpha=.65, sss=.2, emit=(.4, 1, .6), es=.10), G_, loc=(.0, 0, .235), scale=(.050, .050, .050), size=2, bevel=.012)
    MG = K.empty("mag", (0, 0, 0))
    K.prim("torus", "mg", D.BRASS(), MG, rot=(PI / 2, 0, 0), major_radius=.17, minor_radius=.016, major_segments=60)
    K.tube("mg", [(0, 0, -.18), (0, 0, -.42)], .018, D.LEATH(), MG)
    K.prim("uv_sphere", "mg", K.pbr("mgl", (.8, 1, .85), .02, coat=1., alpha=.10), MG, scale=(.165, .02, .165), segments=50, ring_count=20)
    BI = K.empty("bie", (0, .06, 0), MG)
    K.prim("uv_sphere", "mg", R.mat("r_ww", (.86, .80, .62), .15, coat=1.), BI, scale=(.155, .02, .155), segments=40, ring_count=24)
    PU = K.prim("uv_sphere", "mg", D.BLACK(), BI, loc=(0, -.018, 0), scale=(.075, .012, .075), segments=30, ring_count=18)

    def anim(t, lt, u):
        tk(t, .2, .2)
        f = seg(u, .72, .80)
        k = ease(seg(u, 0, .5)) * (1 - f)
        bu(T, t, lt, b, .22 - .14 * k, .50 + .2 * f, .10, z=-.02, look=(-.6, -.6), wide=.7 + .6 * f, brow=.3 + .6 * f, nod=.12 * k, tilt=.12 * k - .2 * f, arms=(1.3, 1.6 + .6 * f), blink=lt - .5)
        bpy.context.view_layer.update()
        h = bpy.data.objects["b_head"].matrix_world @ Vector((-.13, -.52, .22))
        MG.location = h
        PU.location.x = .045 * math.sin(lt * 5)
        PU.location.z = -.05
        IC.rotation_euler = (.2 + .1 * math.sin(lt * 2) + .5 * f, .15, .4 + lt * .3)
        IC.location.z = .235 + .03 * math.sin(f * PI)
        cam((lerp(-.9, .15, ease(u)), lerp(-1.55, -1.35, u), lerp(1.05, 1.22, u)), (.02, .05, 1.13), 29, roll=lerp(.07, -.04, u))
        return {}
    return anim


def s_block(S, T):
    """A cube bigger than our whole neighbourhood! At night a cube of jade ice, square and shining, glides without a sound past a whole town; the streets with their little lit windows reach only to its ankle."""
    import f1604_singer as F4
    D.nightsky()
    SE = D.Sea(.25, x=80, y1=70)
    q = random.Random(9)
    for i in range(30):
        F4.House((-15 + 3.3 * (i % 10) + q.uniform(-.4, .4), 13 + 3.4 * (i // 10), .06), 1.1, q.randrange(5), i, q.uniform(-.12, .12), 14)
    ice = K.pbr("icb", (.34, .78, .54), .16, coat=1., bump=.5, bscale=.35, col2=(.10, .46, .32), cscale=.12, emit=(.10, .8, .45), es=.03)
    C_ = K.prim("cube", "icb", ice, None, scale=(9.5, 9.5, 9.5), size=2, bevel=.22)
    K.light("AREA", (-16, 6, 26), 9000, (.62, 1, .70), 9, (4, 34, 10)).visible_glossy = False
    K.light("AREA", (20, 8, 10), 4600, (1, .66, .26), 8, (4, 32, 8)).visible_glossy = False

    def anim(t, lt, u):
        SE.tick(t)
        C_.location = (lerp(9, 2.5, u), 36, 8.1 + .15 * math.sin(lt * 1.2))
        C_.rotation_euler = (.015 * math.sin(lt), .02 * math.sin(lt * .8), .52 + .05 * u)
        cam((lerp(-7, -3, ease(u)), lerp(.5, 2.5, u), lerp(1.4, 4.6, u)), (lerp(-.5, 2, u), 30, lerp(4.0, 7.6, u)), lerp(25, 23, u), roll=lerp(-.05, .05, u))
        return {}
    return anim


def lamps(E, nx, ny, dx, dz, r=.030):
    """A switchboard: rows of holes with a lamp over each. Returns the lamps' own emission inputs, row by row."""
    out = []
    bl, br = D.BLACK(), D.BRASS()
    for j in range(ny):
        for i in range(nx):
            x, z = (i - (nx - 1) / 2) * dx, (j - (ny - 1) / 2) * dz
            K.prim("torus", "sw", br, E, loc=(x, -.005, z - .055), rot=(PI / 2, 0, 0), major_radius=.026, minor_radius=.007, major_segments=24)
            K.prim("cylinder", "sw", bl, E, loc=(x, -.002, z - .055), rot=(PI / 2, 0, 0), radius=.022, depth=.010, vertices=20)
            m = K.pbr("swl", (.45, .15, .02), .3, emit=(1, .44, .05), es=1.)
            K.prim("uv_sphere", "sw", m, E, loc=(x, -.008, z + .010), scale=(r, r * .7, r), segments=18, ring_count=12)
            out.append((x, z, m.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"]))
    return out


def s_board(S, T):
    """And who is left on the line? The switchboard, as wide as a wall, full of amber lamps; one after the other goes out, row after row; Burghi rolls along it, looks into the holes, a stethoscope of a receiver in his claw."""
    tk = D.studio(seed=6, sign=False, bench=False)
    E = K.empty("swb", (0, .85, 1.38))
    K.prim("cube", "sw", D.WOOD(), E, loc=(0, .06, 0), scale=(1.35, .06, .78), size=2, bevel=.02)
    LM = lamps(E, 11, 6, .22, .23)
    q = random.Random(2)
    keep = 11 * 3 + 7
    of = [q.uniform(.05, .72) for _ in LM]
    b = D.burghi()

    def anim(t, lt, u):
        tk(t)
        for i, (x, z, e) in enumerate(LM):
            e.default_value = 1.9 if i == keep else 1.7 * (1 - seg(u, of[i], of[i] + .03)) + .01
        x = lerp(-.95, .05, ease(u))
        bu(T, t, lt, b, x, .22, lerp(.9, .5, u) + PI * .0, z=.02, look=(.7, .3), wide=.7, brow=.3, tilt=.05 * math.sin(lt * 3), arms=(1.1, 1.9), blink=lt - 1.1)
        cam((lerp(-.2, .9, ease(u)), lerp(-2.5, -2.1, u), lerp(1.2, 1.5, u)), (lerp(-.35, .15, u), .6, 1.32), 27, roll=lerp(.05, -.05, u))
        return {}
    return anim


def s_last(S, T):
    """Only one is left; he never closed the line. The last lamp, as big as a sun, breathes gold; out of the hole under it climbs the thin thread of the voice, turns once round Ziad's raised finger and goes on."""
    tk = D.studio(seed=6, sign=False, bench=False)
    E = K.empty("swb", (0, .85, 1.38))
    K.prim("cube", "sw", D.WOOD(), E, loc=(0, .06, 0), scale=(1.35, .06, .78), size=2, bevel=.02)
    LM = lamps(E, 11, 6, .22, .23)
    lx, lz, le = LM[11 * 3 + 7]
    l = K.light("POINT", (lx, .74, 1.38 + lz), 3, (1, .56, .14), .04)
    l.visible_glossy = False
    z = D.ziad((.98, .52, 0), -.95)
    VO = D.Voice(260)
    a = np.linspace(0, 1, 160)

    def anim(t, lt, u):
        tk(t)
        w = .5 + .5 * math.sin(lt * 2.6)
        for x, z_, e in LM:
            e.default_value = .01
        le.default_value = 1.2 + 1.3 * w
        l.data.energy = 2 + 3.5 * w
        g = Vector((.52, .36, 1.52))
        p = z.matrix_world.inverted() @ (g + Vector((.10, .02, -.10)))
        zi(T, t, z, (p.x, p.y, p.z, -1.3, .5), None, 1., brows=.4, yaw=.05, pitch=.05, blink=lt - 1.3)
        P = np.array([(lx, .83, 1.38 + lz - .055), (lx + .02, .55, 1.40 + lz), (g.x - .09, g.y - .06, g.z - .04), (g.x + .02, g.y - .12, g.z + .02), (g.x + .09, g.y + .02, g.z + .07), (g.x - .03, g.y + .08, g.z + .13), (g.x - .30, g.y - .15, g.z + .26), (-.6, -.1, 1.95), (-1.6, -.6, 2.2)])
        s = np.linspace(0, len(P) - 1, 160)
        path = np.column_stack([np.interp(s, range(len(P)), P[:, c]) for c in range(3)])
        for _ in range(8):
            path[1:-1] = (path[:-2] + 2 * path[1:-1] + path[2:]) / 4
        c = lerp(.0, 1.15, ease(u))
        VO.set(path, t, .020, .011, lambda q: 1 / (1 + math.exp((q - c) / .02)), 30, 9)
        cam((lerp(-.5, .35, ease(u)), lerp(-1.5, -1.0, u), lerp(1.35, 1.52, u)), (lerp(.42, .55, u), .6, 1.48), 30, roll=lerp(-.05, .05, u))
        return {}
    return anim
