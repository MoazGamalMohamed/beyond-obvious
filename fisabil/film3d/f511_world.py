"""FILM 5, scene 11: round the world in two weeks.

Lines: 0 Z the monster went round the Earth in only two weeks | 1 B without a passport | 2 Z it passed over the borders, and nobody saw it | 3 Z and after months it covered the whole world | 4 B like the umbrella, and nobody ordered it |
5 Z so snow fell in China in summer | 6 B and in London | 7 Z snow fell in August | 8 B and in Ireland | 9 Z rain for eight weeks, without a stop | 10 B I want an umbrella, and an umbrella over the umbrella
"""
import math
import random

try:
    import bpy
    import cast as C
    import court as Q
    import kit as K
    import sea5 as Z5
    import tambora as TB
    import villa as V
    from f402_crowd import place
    from f408_play import earth
    from f409_hit import vapour
    from f415_snow import flakes, snowcap, snowfall
    from f507_cannons import Soldier, ground
    from f508_tenth import stars
    from f510_monster import Gas, ghost
    from mathutils import Vector
    from m001_knock import HANG, UP, cam, hands, live
    seg, ease, lerp = K.seg, K.ease, K.lerp
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
FULL = ("s_round", "s_ireland")
SOURCES = [(0, 0, "Scientific American"), (3, 3, "Scientific American"), (5, 5, "AAAS"), (7, 7, "AAAS"), (9, 9, "Smithsonian")]


def shots(T):
    w = T.w
    return [dict(t0=0, f=live(s_round)), dict(t0=w(1) - .3, f=live(s_desk)), dict(t0=w(2) - .3, f=live(s_border)), dict(t0=w(3) - .3, f=live(s_veil)), dict(t0=w(4) - .3, f=live(s_umbrella)),
            dict(t0=w(5) - .3, f=live(s_china)), dict(t0=w(6) - .3, f=live(s_spy)), dict(t0=w(7) - .3, f=live(s_london)), dict(t0=w(8) - .3, f=live(s_sheep)), dict(t0=w(9) - .3, f=live(s_ireland)), dict(t0=w(10) - .3, f=live(s_tower))]


def space(n=90):
    K.world((.003, .005, .018), 1)
    stars(n, 44, 9, (34, 24), .035)
    for o in bpy.data.objects:
        if o.name.startswith("st"):
            o.location.z -= 12
    K.light("AREA", (-6, -5, 5), 900, (1, .88, .70), 2, (0, 0, 0))
    K.light("AREA", (5, 3, 2), 420, (.3, .5, 1), 2, (0, 0, 0))


def s_round(S, T):
    """Once round the equator with a bicycle bell. Behind it, a long pale scarf."""
    space()
    G = earth(1.55)
    M = Gas((0, 0, 0), .42, (.60, .88, 1), 1.2)
    n, w = 150, 8
    TR = K.mesh("tr", [(0, 0, 0)] * ((n + 1) * (w + 1)), [(i * (w + 1) + j, (i + 1) * (w + 1) + j, (i + 1) * (w + 1) + j + 1, i * (w + 1) + j + 1) for i in range(n) for j in range(w)], K.pbr("trm2", (.85, .92, 1), .8, alpha=.55, emit=(.8, .9, 1), es=.35, bump=.3, bscale=4))
    TR.visible_shadow = False

    def anim(t, lt, u):
        a = -PI / 2 - .9 + 2 * PI * 1.12 * ease(u)                 # where the monster is
        G.rotation_euler = (.25, 0, .35 * lt)
        R = 2.0
        L = 2 * PI * 1.12 * ease(u)
        for i in range(n + 1):
            q = i / n
            b = a - min(L, 2 * PI * .98) * q
            z0 = .22 * math.sin(3 * b + 1) * .5
            hw = .06 + .30 * ease(min(1, q * 1.6))
            for j in range(w + 1):
                s = lerp(-1, 1, j / w)
                r = R - .10 + .04 * math.sin(8 * b + 3 * s + 3 * lt)
                TR.data.vertices[i * (w + 1) + j].co = (r * math.cos(b), r * math.sin(b), z0 + s * hw)
        TR.data.update()
        M.E.location = (R * math.cos(a), R * math.sin(a), .22 * math.sin(3 * a + 1) * .5 - .45)
        M.E.rotation_euler = (0, .35, a + PI)                    # flies forward
        M.pose(t, look=(.3, 0), wide=.2, smile=1.3, brow=.4, arms=(1.2 + .3 * math.sin(lt * 9), 1.2 - .3 * math.sin(lt * 9)), blink=lt - .9)
        cam((lerp(-1.4, 1.0, ease(u)), lerp(-5.6, -6.2, u), lerp(.6, 1.9, u)), (0, 0, .05), 29, roll=lerp(-.12, .10, u))
        return {}
    return anim


def s_desk(S, T):
    """Passport control. The photo in the passport is empty."""
    K.world((.05, .07, .09), 1)
    Q.dusk(top=(.10, .16, .22), mid=(.22, .34, .40), low=(.62, .56, .46), sun=None, k=.8)
    ground(41, sand=True)
    wd = K.pbr("bxw", (.50, .26, .10), .65, bump=.5, bscale=7)
    BX = K.empty("bx", (.95, .35, 0))
    K.prim("cube", "b0", K.pbr("bxr", (.55, .03, .03), .6, coat=.3), BX, loc=(0, 0, .50), scale=(.62, .40, .52), bevel=.02, size=2)
    K.prim("cube", "b1", wd, BX, loc=(0, -.06, 1.04), scale=(.72, .52, .035), bevel=.012, size=2)
    for x in (-.58, .58):
        K.prim("cube", "b2", wd, BX, loc=(x, .30, 1.6), scale=(.04, .04, .60), size=2)
    K.prim("cube", "b3", K.pbr("bxr", (.55, .03, .03), .6, coat=.3), BX, loc=(0, .10, 2.26), scale=(.80, .55, .09), bevel=.03, size=2)
    b = V.burghi(False)
    CP = K.empty("cp")
    bl = K.pbr("cpb", (.02, .06, .22), .6, sss=.1)
    V.lathe("c0", [(.24, 0), (.245, .06), (.30, .13), (.27, .19), (0, .20)], bl, CP, n=60)
    K.prim("cylinder", "c1", K.pbr("sbk", (.018, .018, .025), .6, bump=.4, bscale=60), CP, loc=(0, -.14, .01), scale=(1, .8, 1), radius=.20, depth=.015, vertices=50)
    K.prim("uv_sphere", "c2", K.pbr("gol", (1, .66, .22), .22, 1.), CP, loc=(0, -.275, .11), scale=(.045, .015, .045))
    G = Gas((-.85, .20, .05), .95)
    PS = K.empty("ps")
    K.prim("cube", "p0", K.pbr("bkc", (.40, .03, .03), .6, coat=.2), PS, scale=(.23, .010, .16), bevel=.006, size=2)
    K.prim("cube", "p1", K.pbr("dpp", (.93, .87, .72), .85, sss=.2, bump=.15, bscale=30), PS, loc=(0, -.012, 0), scale=(.215, .006, .148), size=2)
    dk = K.pbr("5k", (.01, .01, .02), .04, coat=1.)
    K.prim("cube", "p2", K.pbr("skp", (.45, .75, .95), .8), PS, loc=(-.105, -.020, .02), scale=(.075, .003, .095), size=2)              # the photo: sky
    for i in range(5):
        K.prim("cube", "p3", dk, PS, loc=(.10, -.020, .10 - .045 * i), scale=(.085 - .02 * (i % 2), .002, .006), size=2)
    ST = K.empty("st")
    K.prim("cylinder", "s0", wd, ST, loc=(0, 0, .13), radius=.035, depth=.16, vertices=24, bevel=.012)
    K.prim("cube", "s1", dk, ST, loc=(0, 0, .03), scale=(.075, .055, .025), bevel=.006, size=2)
    for i, (x, y, r_) in enumerate(((-2.4, 2.6, .3), (-1.7, 3.6, -.2), (2.8, 2.8, .2))):
        TB.palm((x, y, 0), 1.6, seed=i + 41)
    K.light("AREA", (-3, -4, 4), 330, (1, .86, .68), 1.4, (0, 0, 1.1))
    K.light("AREA", (3, 4, 4), 330, (.6, .75, 1), 2, (0, 0, 1.1))

    def anim(t, lt, u):
        s = math.sin(lt * 3)
        G.pose(t, look=(.7, -.1), brow=.9, smile=.6, arms=(.3, 1.35), yaw=.35, roll=.05 * s, blink=lt - 1.2)
        place(b, .95, .62, .22, -.35)
        C.act(t, T.amp(t, "B"), look=(-.6, -.1), wide=.3, brow=-.5, tilt=-.08, arms=(1.5, 1.3), blink=lt - .7)
        CP.location, CP.rotation_euler = (.95, .60, 1.83), (.05, -.06, -.35)
        PS.location, PS.rotation_euler = (.0 + .02 * s, -.42, 1.32), (.10, .08 * s, .12)
        q = abs(math.sin(lt * 5.5))
        ST.location = (1.05, -.05, 1.075 + .14 * q)
        cam((lerp(1.4, -.4, ease(u)), lerp(-3.3, -3.8, u), lerp(1.7, 1.45, u)), (.05, 0, 1.28), 28, roll=lerp(.09, -.05, u))
        return {}
    return anim


def s_border(S, T):
    """Two guards watch the road very carefully. It steps over the gate on tiptoe."""
    Q.dusk(top=(.03, .12, .30), mid=(.30, .40, .52), low=(1., .70, .44), sun=None, k=.9)
    ground(42)
    wd, wh, rd = K.pbr("bxw", (.50, .26, .10), .65, bump=.5, bscale=7), K.pbr("swh", (.92, .90, .84), .7), K.pbr("gtr", (.85, .04, .03), .5, coat=.3)
    for x in (-1.25, 1.25):
        K.prim("cube", "g0", wh, None, loc=(x, .5, .55), scale=(.10, .10, .55), bevel=.02, size=2)
    for i in range(12):
        K.prim("cylinder", "g1", rd if i % 2 else wh, None, loc=(-1.15 + .21 * i, .5, .86), rot=(0, PI / 2, 0), radius=.052, depth=.21, vertices=30)
    for i in range(16):                                       # a wall of small stones that goes to the end of the world
        for q in (-1, 1):
            K.prim("ico_sphere", "g2", K.pbr("hst", (.46, .42, .38), .8, bump=.5, bscale=9, col2=(.32, .28, .26), cscale=2), None, loc=(q * (1.7 + .42 * i), .55 + .05 * (i % 3), .20), scale=(.27, .22, .24 + .03 * (i % 2)), subdivisions=3)
    A, D = Soldier((-1.55, -.35, 0), .15, 1.25), Soldier((1.55, -.35, 0), -.15, 1.25)
    D.B.children[0].data.materials[0] = K.pbr("dbl", (.02, .10, .40), .8, bump=.3, bscale=60)
    G = Gas((0, 1.2, 0), 1.15)
    rdg = K.terrain("rd", K.pbr("rdm", (.42, .27, .14), .95, bump=.6, bscale=10, col2=(.30, .19, .10), cscale=2), (1.7, 16), 60, lambda x, y: .045 + .02 * K.fbm(x * 2, y, 1, 3))
    TB.day(k=.95, tgt=(0, 0, 1))

    def anim(t, lt, u):
        s = math.sin(lt * 5)
        for f, q in ((A, 1), (D, -1)):
            f.pose(t, look=(q * .55 * math.sin(lt * 1.7), -.1), wide=.1, arms=(.2, .9), yaw=.35 * math.sin(lt * 1.7) * q, blink=(lt + .4 * q) % 2.3)
            f.gun.location, f.gun.rotation_euler = (.18, -.20, .42), (.05, 0, 0)
        k = ease(u)
        G.E.location = (.10 * s, lerp(2.4, -.9, k), .75 + .30 * math.sin(PI * min(1, k * 1.1)) + .06 * abs(s))
        G.pose(t, look=(.6 * math.sin(lt * 2.6), -.5), wide=.5, brow=.6, smile=.9, arms=(1.6 + .1 * s, 1.6 - .1 * s), roll=.08 * s, blink=lt - 1.1)
        cam((lerp(-1.6, .5, ease(u)), lerp(-5.2, -6.0, u), lerp(.7, 1.5, u)), (0, 0, lerp(1.25, 1.55, u)), 28, roll=lerp(-.08, .05, u))
        return {}
    return anim


def s_veil(S, T):
    """The scarf becomes a sheet, the sheet becomes a skin."""
    space(70)
    G = earth(1.75)
    VL = K.prim("uv_sphere", "vl", K.pbr("trv", (.90, .78, .80), .9, alpha=.62, emit=(1, .72, .62), es=.16, bump=.5, bscale=2.5), None, scale=(1,) * 3, segments=128, ring_count=80)
    base = [w.co.copy() for w in VL.data.vertices]
    VL.visible_shadow = False
    M = Gas((0, 0, 0), .55, (.60, .88, 1), 1.2)

    def anim(t, lt, u):
        G.rotation_euler = (.25, 0, .5 * lt)
        k = ease(seg(lt, .2, T.we(3) - T.w(3) + .3))
        lat = lerp(.10, 1.0, k)
        for i, c in enumerate(base):
            z = math.asin(max(-1, min(1, c.z)))
            z2 = z * lat                                       # a belt that grows to both poles
            a = math.atan2(c.y, c.x)
            e = z2 + .05 * math.sin(5 * a + 2 * lt) * (1 - abs(z) / (PI / 2)) * (1 - k)
            r = 1.94 + .03 * math.sin(6 * a + 9 * e + 1.6 * lt)
            VL.data.vertices[i].co = (r * math.cos(e) * math.cos(a), r * math.cos(e) * math.sin(a), r * math.sin(e))
        VL.data.update()
        VL.rotation_euler = (.1, 0, .9 * lt)
        M.E.location = (lerp(-2.3, -1.9, u), -1.1, lerp(.2, 1.0, u))
        M.E.rotation_euler = (0, .1, .5)
        M.pose(t, look=(.6, -.2), smile=1.4, brow=.5, arms=(1.2, 1.8 + .3 * math.sin(lt * 7)), roll=.08 * math.sin(lt * 2), blink=lt - 1.4)
        cam((lerp(1.6, -.6, ease(u)), lerp(-6.6, -7.6, u), lerp(-.6, 1.3, u)), (lerp(-.2, -.4, u), 0, .10), 29, roll=lerp(.10, -.08, u))
        return {}
    return anim


def brolly(col, s=1., par=None, stripes=None, name=""):
    """An umbrella; opens with brolly.open(k)."""
    U = K.empty("umb", (0, 0, 0), par)
    U.scale = (s,) * 3
    n, v, m = 8, [], 10
    N = n * 6
    for j in range(m + 1):
        for i in range(N):
            a, q = 2 * PI * i / N, j / m
            sc = 1 - .07 * abs(math.sin(a * n / 2)) ** .5 * q
            v.append((.82 * q * sc * math.cos(a), .82 * q * sc * math.sin(a), .36 * (1 - q * q) + .03 * (1 - abs(math.sin(a * n / 2))) * q))
    ma = K.pbr("umc" + name, col, .55, sss=.15, coat=.3)
    o = K.mesh("u0", v, [(j * N + i, (j + 1) * N + i, (j + 1) * N + (i + 1) % N, j * N + (i + 1) % N) for j in range(m) for i in range(N)], ma, U)
    if stripes:
        o.data.materials.append(K.pbr("umd" + name, stripes, .55, sss=.15, coat=.3))
        for i, p in enumerate(o.data.polygons):
            p.material_index = ((i % N) // 6) % 2
    wd = K.pbr("bxw", (.50, .26, .10), .65, bump=.5, bscale=7)
    K.prim("cylinder", "u1", wd, U, loc=(0, 0, -.30), radius=.018, depth=1.4, vertices=14)
    K.prim("cone", "u2", wd, U, loc=(0, 0, .42), radius1=.02, radius2=0, depth=.12, vertices=12)
    return U, o


def s_umbrella(S, T):
    """The planet under an umbrella that nobody paid for."""
    space(80)
    G = earth(1.25)
    G.location = (.75, .2, .15)
    U, o = brolly((.48, .30, .40), 2.5, None, (.72, .50, .52), "gl")
    b = V.burghi(False)
    BL = K.empty("bl")
    K.prim("cube", "r0", K.pbr("dpp", (.93, .87, .72), .85, sss=.2, bump=.15, bscale=30), BL, scale=(.10, .003, .15), size=2)
    for i in range(4):
        K.prim("cube", "r1", K.pbr("5k", (.01, .01, .02), .04, coat=1.), BL, loc=(-.01 * (i % 2), -.005, .09 - .05 * i), scale=(.07, .002, .006), size=2)
    K.light("AREA", (-2.2, -3.5, 2.2), 70, (1, .85, .7), 1., (-1.2, 0, 1))

    def anim(t, lt, u):
        G.rotation_euler = (.25, 0, .5 * lt)
        k = ease(seg(lt, 0, .5))
        ov = 1 + .10 * math.exp(-5 * max(0, lt - .5)) * math.sin(16 * max(0, lt - .5))
        U.scale = (2.5 * lerp(.15, 1, k * ov), 2.5 * lerp(.15, 1, k * ov), 2.5 * lerp(1.7, 1, k))
        U.location, U.rotation_euler = (.78, .2, 1.62), (.06, .10 + .03 * math.sin(lt * 2), .3 * lt)
        s = math.sin(lt * 2)
        place(b, -1.45, -.30, -.85 + .05 * s, .45)
        b.rotation_euler.y = .06 * s
        C.act(t, T.amp(t, "B"), look=(.6, .35), wide=.3, brow=-.5, tilt=.08, arms=(.6, 2.2), blink=lt - .7)
        BL.location, BL.rotation_euler = (-.98, -.55, .52 + .05 * s), (.1, .1 * s, .2)
        cam((lerp(.9, -.5, ease(u)), lerp(-6.4, -7.0, u), lerp(-.1, .7, u)), (.05, 0, lerp(.80, .85, u)), 29, roll=lerp(-.10, .06, u))
        return {}
    return anim


def pagoda(loc, s=1., snow=True):
    E = K.empty("pg", loc)
    E.scale = (s,) * 3
    rd, rf, go = K.pbr("pgr2", (.62, .03, .02), .55, coat=.3), K.pbr("pgf", (.03, .16, .14), .6, bump=.8, bscale=18), K.pbr("gol", (1, .66, .22), .22, 1.)
    lit = K.pbr("fwi", (1, .7, .3), .4, emit=(1, .42, .09), es=2.2)
    sn = K.pbr("scp", (.94, .97, 1), .75, sss=.35, bump=.3, bscale=14)
    z = 0
    for k in range(4):
        w = .95 - .16 * k
        K.prim("cube", "a0", rd, E, loc=(0, 0, z + .36), scale=(w * .62, w * .62, .36), size=2)
        for x in (-.3, .3):
            K.prim("cube", "a1", lit, E, loc=(x * w, -w * .625, z + .36), scale=(.12 * w, .01, .20), size=2)
        n, v = 10, []
        for j in range(5):
            q = j / 4
            r = w * lerp(.50, 1.12, q)
            for i in range(4 * n):
                a = i / (4 * n) * 4
                e, f_ = int(a), a % 1
                p = ((-1 + 2 * f_, -1), (1, -1 + 2 * f_), (1 - 2 * f_, 1), (-1, 1 - 2 * f_))[e]
                c = abs(2 * f_ - 1) ** 4
                v.append((p[0] * r, p[1] * r, z + 1.02 - .30 * q ** .6 + .26 * c * q * q))
        N = 4 * n
        f = [(j * N + i, (j + 1) * N + i, (j + 1) * N + (i + 1) % N, j * N + (i + 1) % N) for j in range(4) for i in range(N)]
        K.mesh("a2", v, f, rf, E).modifiers.new("s", "SOLIDIFY").thickness = .05
        if snow:
            K.mesh("a3", [(x * .97, y * .97, h + .045) for x, y, h in v], f, sn, E).modifiers.new("s", "SOLIDIFY").thickness = .06
        for q in ((-1, -1), (1, -1)):
            K.prim("uv_sphere", "a4", go, E, loc=(q[0] * w * 1.10, q[1] * w * 1.10, z + .90), scale=(.035, .035, .05), segments=16, ring_count=10)
        z += .92
    K.prim("cone", "a5", go, E, loc=(0, 0, z + .35), radius1=.09, radius2=0, depth=.7, vertices=20)
    return E


def s_china(S, T):
    """Red lanterns, green rice, white rice. The fan is the wrong instrument."""
    V.grey(.0)
    V.snowfield(43)
    pagoda((1.4, 6.0, 0), 1.0)
    TB.rice(((-3.6, 3.2), (.6, 3.6), .03), 330, 8, .22)
    F = TB.Farmer((-.85, -.15, 0), .25, (.75, .10, .06), 1.35)
    CH = TB.Farmer((.15, .25, 0), -.1, (.90, .55, .04), 1.0)
    FN = K.empty("fn", (.09, -.06, -.30), F.arms[1][1])
    n = 16
    K.mesh("f0", [(0, 0, 0)] + [(.26 * math.sin(lerp(-1.1, 1.1, i / n)), (.008 if i % 2 else -.008), -.26 * math.cos(lerp(-1.1, 1.1, i / n))) for i in range(n + 1)], [(0, i + 1, i + 2) for i in range(n)], K.pbr("fnm", (.05, .40, .55), .7, sss=.2), FN, smooth=False)
    wd = K.pbr("bxw", (.50, .26, .10), .65, bump=.5, bscale=7)
    K.tube("ln", [(-3.4, .9, 2.35), (-1.2, .8, 2.02), (1.0, .8, 2.02), (3.2, .9, 2.35)], .008, wd)
    LS = []
    for i, x in enumerate((-2.3, -1.15, 0, 1.15, 2.3)):
        E = K.empty("lt", (x, .82, 2.06 + .035 * x * x))
        rl = K.pbr("rdl", (.85, .03, .02), .6, sss=.2, emit=(1, .05, .01), es=.8)
        V.lathe("l0", [(.06, 0), (.15, -.05), (.20, -.15), (.15, -.25), (.06, -.30)], rl, E, n=30)
        for z in (0, -.30):
            K.prim("cylinder", "l1", K.pbr("gol", (1, .66, .22), .22, 1.), E, loc=(0, 0, z), radius=.07, depth=.02, vertices=24)
        K.tube("l2", [(0, 0, -.30), (0, 0, -.40), (0, 0, -.52)], .012, K.pbr("gol", (1, .66, .22), .22, 1.), E)
        snowcap(E, (0, 0, .03), (.10, .10, .045), i)
        LS.append((E, i))
    S_ = flakes(420, 44)
    V.snowlight(1., (0, 0, 1))
    K.light("AREA", (-.4, -2.4, 1.0), 30, (1, .72, .5), .7, (-.4, 0, .8))

    def anim(t, lt, u):
        s = math.sin(lt * 9)
        F.pose(t, look=(.4, .5), wide=.6, mouth=.5, arms=(.4, 1.9 + .35 * s), nod=-.12, yaw=.2, blink=lt - 1.)
        CH.pose(t, look=(0, .8), wide=.4, mouth=.9, arms=(2.5, 2.5), nod=-.25, hop=.12 * abs(math.sin(lt * 7)), blink=lt - 1.3)
        for E, i in LS:
            E.rotation_euler = (0, .16 * math.sin(lt * 2.2 + i), 0)
        snowfall(S_, t, .5, .20)
        cam((lerp(-1.6, .4, ease(u)), lerp(-3.7, -4.3, u), lerp(.6, 1.3, u)), (.10, 0, lerp(1.10, 1.38, u)), 27, roll=lerp(-.08, .06, u))
        return {}
    return anim


def s_spy(S, T):
    """He looks for London through a very long telescope. The Moon looks back."""
    Q.dusk(top=(.01, .02, .10), mid=(.08, .10, .30), low=(.42, .28, .40), sun=None, k=.9)
    stars(80, 42)
    V.snowfield(44)
    b = V.burghi()
    MN = K.prim("uv_sphere", "mn", K.pbr("mnm2", (.80, .80, .74), .9, bump=.9, bscale=3, emit=(.8, .86, 1), es=.35), None, loc=(5.2, 20, 8.2), scale=(1.9,) * 3, segments=60, ring_count=40)
    me = Z5.eyes(K.empty("me", (5.2, 20, 8.2)), .34, .55, -1.65, .15)
    SG = K.empty("sg")
    for i, (r, l) in enumerate(((.050, .45), (.065, .45), (.082, .50))):
        K.prim("cylinder", "g%d" % i, K.pbr("gol", (1, .66, .22), .22, 1.), SG, loc=(0, -.25 - .40 * i, 0), rot=(PI / 2, 0, 0), radius=r, depth=l, vertices=40, bevel=.006)
    wd = K.pbr("bxw", (.50, .26, .10), .65, bump=.5, bscale=7)
    for a in (0, 2.1, 4.2):
        K.tube("tp", [(.62, -.45, 1.12), (.62 + .30 * math.cos(a), -.45 + .30 * math.sin(a), 0)], .018, wd)
    V.farm((-3.4, 6.0, .1), 1.3, .3)
    F = flakes(240, 45)
    V.snowlight(.7, (0, 0, 1.2))

    def anim(t, lt, u):
        place(b, -.30, -.10, 0, .75)
        C.act(t, T.amp(t, "B"), look=(.8, .2), wide=.4, brow=-.3, tilt=.12, arms=(.5, 1.9), blink=lt - .6)
        SG.location, SG.rotation_euler = (.02, -.28, 1.36), (-.12 + .03 * math.sin(lt * 3), 0, 1.02)
        Z5.look(me, -.6, -.6, .34, lt - .9)
        snowfall(F, t, .4, .15)
        cam((lerp(-1.1, .3, ease(u)), lerp(-3.2, -3.7, u), lerp(1.0, 1.3, u)), (.22, 0, lerp(1.28, 1.42, u)), 28, roll=lerp(.08, -.06, u))
        return {}
    return anim


def s_london(S, T):
    """A gentleman in a straw boater on the river bank; he ordered lemonade. The dome wears white."""
    Q.dusk(top=(.09, .12, .19), mid=(.27, .30, .38), low=(.66, .56, .50), sun=None, k=.9)
    V.snowfield(45)
    wl = K.pbr("ldw", (.42, .40, .40), .85, bump=.4, bscale=6)
    sn = K.pbr("scp", (.94, .97, 1), .75, sss=.35, bump=.3, bscale=14)
    ST = K.empty("sp", (1.4, 13, .2))                          # the great dome of London
    ST.scale = (1.35,) * 3
    K.prim("cube", "d0", wl, ST, loc=(0, 0, .7), scale=(2.4, 1.0, .75), size=2)
    K.mesh("d1", [(-1.0, -1.05, 1.45), (1.0, -1.05, 1.45), (0, -1.05, 1.95)], [(0, 1, 2)], wl, ST, smooth=False).modifiers.new("s", "SOLIDIFY").thickness = .3
    for i in range(6):
        K.prim("cylinder", "d2", wl, ST, loc=(-.85 + .34 * i, -1.15, .75), radius=.08, depth=1.35, vertices=16)
    V.lathe("d3", [(.80, 1.4), (.80, 1.6), (.72, 1.65), (.72, 2.25), (.84, 2.3), (.84, 2.4)], wl, ST, n=50)
    for i in range(16):
        a = 2 * PI * i / 16
        K.prim("cylinder", "d4", wl, ST, loc=(.80 * math.cos(a), .80 * math.sin(a), 1.95), radius=.04, depth=.6, vertices=10)
    V.lathe("d5", [(.78, 2.4), (.76, 2.7), (.64, 3.05), (.42, 3.35), (.16, 3.50), (0, 3.52)], sn, ST, n=60)
    V.lathe("d6", [(.15, 3.5), (.15, 3.8), (.08, 3.9), (.03, 4.0), (0, 4.35)], K.pbr("gol", (1, .66, .22), .22, 1.), ST, n=24)
    for q in (-1, 1):
        V.lathe("d7", [(.28, 1.4), (.28, 2.2), (.20, 2.3), (.16, 2.6), (0, 2.75)], wl, ST, n=24).location = (q * 1.9, -.7, 0)
    r = random.Random(9)
    for i in range(16):                                      # chimneys and roofs
        x = -8 + 1.05 * i
        if abs(x - 1.4) < 3.0:
            continue
        h = r.uniform(.9, 1.7)
        K.prim("cube", "h0", K.pbr("ldh%d" % (i % 3), ((.24, .12, .09), (.30, .24, .20), (.18, .15, .16))[i % 3], .85), None, loc=(x, 9.5 + r.uniform(-.5, .8), h / 2), scale=(.50, .5, h / 2), size=2)
        K.prim("cube", "h1", sn, None, loc=(x, 9.4, h + .06), scale=(.54, .55, .07), bevel=.04, size=2)
        K.prim("cube", "h2", K.pbr("fwi", (1, .7, .3), .4, emit=(1, .42, .09), es=2.2), None, loc=(x + r.uniform(-.2, .2), 8.95 + 0, h * .55), scale=(.07, .02, .11), size=2)
    K.prim("plane", "rv", K.pbr("rvm", (.03, .07, .10), .06, coat=1., bump=.3, bscale=6), None, loc=(0, 5.6, .12), size=1).scale = (40, 4.0, 1)
    P = V.Guest("poet", (-.35, .05, 0), .12)
    HT = K.empty("bt", (0, .03, .47), P.H)
    st = K.pbr("strw", (.80, .56, .22), .85, bump=.8, bscale=30, col2=(.62, .38, .12), cscale=6)
    K.prim("cylinder", "s0", st, HT, radius=.36, depth=.022, vertices=60)
    K.prim("cylinder", "s1", st, HT, loc=(0, 0, .075), radius=.215, depth=.15, vertices=60, bevel=.01)
    K.prim("cylinder", "s2", K.pbr("rbb", (.70, .03, .05), .6), HT, loc=(0, 0, .04), radius=.219, depth=.05, vertices=60)
    snowcap(HT, (0, 0, .15), (.23, .23, .07), 3)
    snowcap(HT, (.24, -.10, .02), (.10, .10, .04), 4)
    GS = K.empty("gs")
    V.lathe("g0", [(0, 0), (.06, 0), (.065, .02), (.075, .20), (.070, .20), (.058, .03), (0, .03)], K.pbr("glg", (.85, .95, 1), .02, coat=1., alpha=.30), GS, n=40)
    K.prim("cylinder", "g1", K.pbr("lem", (1, .85, .25), .1, coat=1., alpha=.9), GS, loc=(0, 0, .09), radius=.062, depth=.12, vertices=30)
    snowcap(GS, (0, 0, .19), (.075, .075, .055), 5)
    K.tube("g2", [(.02, 0, .10), (.05, -.01, .22), (.10, -.03, .30)], .008, K.pbr("rbb", (.70, .03, .05), .6), GS)
    z, sc, A = V.ziad((.85, .25, 0), -.35)
    F = flakes(420, 46)
    V.snowlight(1., (0, 0, 1.2))

    def anim(t, lt, u):
        s = math.sin(lt * 26) * .012
        P.pose(t, look=(lerp(-.3, .0, u), lerp(-.55, -.1, ease(seg(lt, .6, 1.1)))), lids=.5, mad=.4, brow=-.2, smile=-.9, roll=s * 2, blink=lt - 1.1, hands=[(-.20 + s, -.36, 1.05), (.24, -.22, .98)])
        GS.location = P.R.matrix_basis @ Vector((-.20 + s, -.42, 1.04))
        k = ease(seg(lt, .1, .5))
        hands(z, HANG, ((.40, -.30, 1.35, .4, .2), (-.38, -.30, 1.10, .1, .5)), k)
        K.face(z, brows=.3, lids=0, jaw=T.amp(t, "Z"), yaw=-.20, pitch=.0, blink=lt - .8)
        sc.rotation_euler = (.1 + .1 * math.sin(lt * 5), .3, 0)
        snowfall(F, t, .5, .20)
        cam((lerp(-1.3, .3, ease(u)), lerp(-3.4, -3.9, u), lerp(.9, 1.35, u)), (.24, 0, lerp(1.25, 1.42, u)), 27, roll=lerp(-.07, .05, u))
        return {}
    return anim


def sheep(loc=(0, 0, 0), rot=0., s=1.):
    E = K.empty("shp", loc)
    E.rotation_euler.z, E.scale = rot, (s,) * 3
    wo = K.pbr("woo", (.92, .90, .84), .95, sss=.4, bump=.9, bscale=16)
    bk = K.pbr("shf", (.05, .04, .045), .6)
    r = random.Random(4)
    for i in range(26):
        a, h = i * 2.39996, lerp(-.9, .95, i / 25)
        q = math.sqrt(max(0, 1 - h * h))
        K.prim("ico_sphere", "w", wo, E, loc=(.24 * q * math.cos(a), .10 + .34 * q * math.sin(a), .48 + .20 * h), subdivisions=3, radius=r.uniform(.13, .17))
    K.prim("ico_sphere", "w", wo, E, loc=(0, .1, .48), scale=(.27, .38, .24), subdivisions=4)
    H = K.empty("sh", (0, -.34, .64), E)
    K.prim("ico_sphere", "h0", bk, H, loc=(0, -.06, 0), scale=(.105, .16, .12), subdivisions=5)
    K.prim("ico_sphere", "h1", wo, H, loc=(0, .02, .11), scale=(.10, .10, .07), subdivisions=3)
    for q in (-1, 1):
        K.prim("ico_sphere", "h2", bk, H, loc=(q * .13, .0, .04), rot=(0, q * .5, 0), scale=(.07, .025, .035), subdivisions=3)
    e = Z5.eyes(H, .042, .055, -.135, .05)
    for x in (-.13, .13):
        for y in (-.10, .30):
            K.tube("l", [(x, y, .32), (x, y, .15), (x, y, 0)], .035, bk, E)
    return E, H, e


def s_sheep(S, T):
    """A pair of boots, a robot, and a sheep that has already understood."""
    Q.dusk(top=(.06, .10, .14), mid=(.18, .26, .28), low=(.42, .48, .42), sun=None, k=.85)
    ground(47)
    b = V.burghi()
    E, H, e = sheep((.85, .15, 0), -.55, 1.15)
    R = V.Rain(((-3, 3), (-1.6, 3), (0, 4)), 200, 9, .26, (.70, .80, .90))
    U, o = brolly((.85, .75, .05), .62, H, (.05, .45, .20), "sh")
    U.location = (.0, .06, .62)
    st = K.pbr("hst", (.46, .42, .38), .8, bump=.5, bscale=9, col2=(.32, .28, .26), cscale=2)
    r = random.Random(3)
    for i in range(34):
        K.prim("ico_sphere", "sw", st, None, loc=(-5 + .32 * i, 3.4 + r.uniform(-.05, .05), .18 + .26 * (i % 2)), scale=(.22, .18, .15), subdivisions=3)
    TB.day(k=.55, tgt=(0, 0, 1))
    K.light("AREA", (0, -4, 3), 130, (.7, .85, 1), 2, (0, 0, .9))

    def anim(t, lt, u):
        R.move(t, 9., 1.6)
        place(b, -.55, 0, 0, .55)
        C.act(t, T.amp(t, "B"), look=(.7, -.2), wide=.5, brow=-.6, tilt=.08, arms=(.6, 1.3), blink=lt - .8)
        H.rotation_euler = (.05 * math.sin(lt * 2), 0, .15 * math.sin(lt * 1.3))
        Z5.look(e, -.5, .1, .042, lt - .5)
        for x in e:
            x[0].scale.z *= .65
        cam((lerp(1.2, -.3, ease(u)), lerp(-3.2, -3.5, u), lerp(.6, 1.1, u)), (.15, 0, lerp(.98, 1.05, u)), 28, roll=lerp(.08, -.05, u))
        return {}
    return anim


def s_ireland(S, T):
    """Eight weeks later: green hills to the neck in water, a flock that floats, and a cottage that goes to sea."""
    Q.dusk(top=(.06, .10, .14), mid=(.18, .26, .28), low=(.42, .48, .42), sun=None, k=.85)
    g = K.terrain("hl", TB.painted("gdm"), (40, 26), 170, lambda x, y: 1.5 * max(0, K.fbm(x * .22 + 5, y * .22, 1, 3) + .1) * ease(seg(y, 0, 9)) - .55)
    g.location.y = 8
    TB.paint(g, lambda c, n: TB.mix(TB.GREEN, TB.LIME, .5 + K.fbm(c.x * 1.5, c.y * 1.5, 0, 3)))
    W = K.terrain("wt", K.pbr("wtr", (.02, .10, .11), .10, coat=1., bump=.7, bscale=6), (40, 34), 200, lambda x, y: .035 * math.sin(x * 1.7 + y) + .03 * K.fbm(x, y, 1, 3))
    W.location = (0, 8, .0)
    SH = [(sheep((x, y, -.32), r_, s), i) for i, (x, y, r_, s) in enumerate(((-1.5, .2, .5, 1.), (.25, 1.0, -.2, 1.), (1.75, .1, -.6, 1.05), (-.55, 2.6, .3, .9), (1.2, 3.2, .1, .9)))]
    CT = K.empty("ct", (-2.5, 4.2, -.1))                        # a thatched cottage
    wh, th = K.pbr("ctw", (.86, .84, .78), .85, bump=.4, bscale=8), K.pbr("hth", (.42, .27, .10), .95, bump=1., bscale=22, col2=(.30, .17, .06), cscale=5)
    K.prim("cube", "c0", wh, CT, loc=(0, 0, .45), scale=(.95, .5, .5), bevel=.03, size=2)
    K.mesh("c1", [(-1.1, -.68, .85), (1.1, -.68, .85), (1.1, .68, .85), (-1.1, .68, .85), (-1.0, 0, 1.62), (1.0, 0, 1.62)], [(0, 1, 5, 4), (2, 3, 4, 5), (1, 2, 5), (3, 0, 4), (3, 2, 1, 0)], th, CT, smooth=False).modifiers.new("b", "BEVEL").width = .08
    K.prim("cube", "c2", wh, CT, loc=(.7, 0, 1.65), scale=(.14, .14, .28), size=2)
    for x in (-.55, .55):
        K.prim("cube", "c3", K.pbr("fwi", (1, .7, .3), .4, emit=(1, .42, .09), es=2.2), CT, loc=(x, -.51, .55), scale=(.13, .02, .15), size=2)
    K.prim("cube", "c4", K.pbr("cdr", (.02, .30, .12), .5, coat=.3), CT, loc=(0, -.51, .40), scale=(.17, .02, .40), size=2)
    OR = [K.tube("oa", [(-.6 + 1.2 * i, -.55, .25), (-.6 + 1.2 * i, -1.1, .02), (-.6 + 1.2 * i, -1.5, -.12)], .03, K.pbr("bxw", (.50, .26, .10), .65, bump=.5, bscale=7), CT) for i in (0, 1)]
    R = V.Rain(((-5, 5), (-2, 6), (0, 5.)), 420, 11, .30, (.70, .80, .90))
    m = K.pbr("rng", (.75, .88, .92), .3, emit=(.6, .75, .8), es=.15)
    r = random.Random(2)
    RP = [(K.prim("torus", "rp", m, None, major_radius=1., minor_radius=.05, major_segments=40, minor_segments=8), r.uniform(-4, 4), r.uniform(-2, 5), r.random()) for _ in range(46)]
    TB.day(k=.6, tgt=(0, 1, .6))
    K.light("AREA", (0, -4.5, 3), 170, (.7, .85, 1), 2, (0, 1, .5)).visible_glossy = False

    def anim(t, lt, u):
        R.move(t, 10., 2.2)
        for (E, H, e), i in SH:
            E.location.z = -.32 + .05 * math.sin(lt * 1.8 + i * 1.3)
            E.rotation_euler.y = .07 * math.sin(lt * 1.5 + i)
            H.rotation_euler = (-.10, 0, .2 * math.sin(lt * 1.1 + i))
            Z5.look(e, .2 * math.sin(lt + i), .3, .042, (lt + .4 * i) % 2.1)
        CT.location = (-2.5 + .25 * lt, 4.2, -.1 + .05 * math.sin(lt * 1.5))
        CT.rotation_euler = (0, .04 * math.sin(lt * 1.3), .15 + .05 * math.sin(lt))
        for i, o in enumerate(OR):
            o.rotation_euler.x = .25 * math.sin(lt * 3)
        for o, x, y, p in RP:
            q = (lt * 1.5 + p) % 1
            o.location, o.scale = (x, y, .045), (.03 + .22 * q, .03 + .22 * q, .3 * (1 - q) + .01)
        cam((lerp(-1.8, .6, ease(u)), lerp(-4.2, -4.8, u), lerp(.5, 1.7, u)), (lerp(-.4, .0, u), 1, lerp(.65, .72, u)), 28, roll=lerp(-.08, .05, u))
        return {}
    return anim


def s_tower(S, T):
    """One is not enough. Two are not enough. Science will tell us how many are enough."""
    Q.dusk(top=(.06, .10, .14), mid=(.18, .26, .28), low=(.42, .48, .42), sun=None, k=.85)
    ground(48)
    b = V.burghi()
    cs = (((.90, .10, .08), (.98, .92, .80)), ((.98, .70, .05), None), ((.05, .45, .60), (.95, .95, .92)), ((.70, .08, .40), None), ((.10, .50, .16), (.98, .85, .20)), ((.95, .40, .05), None))
    US = [(brolly(c, .92 + .10 * (i % 2), None, d, "t%d" % i)[0], i) for i, (c, d) in enumerate(cs)]
    R = V.Rain(((-3.5, 3.5), (-1.6, 3), (0, 6)), 300, 12, .28, (.70, .80, .90))
    TB.day(k=.6, tgt=(0, 0, 1.6))
    K.light("AREA", (0, -4, 3), 170, (.7, .85, 1), 2, (0, 0, 1.6))
    st = K.pbr("hst", (.46, .42, .38), .8, bump=.5, bscale=9, col2=(.32, .28, .26), cscale=2)
    for i in range(34):
        K.prim("ico_sphere", "sw", st, None, loc=(-5 + .32 * i, 3.4, .18 + .26 * (i % 2)), scale=(.22, .18, .15), subdivisions=3)

    def anim(t, lt, u):
        R.move(t, 9., 1.4)
        sw = math.sin(lt * 2.6)
        place(b, -.10, 0, 0, .06 * sw)
        C.act(t, T.amp(t, "B"), look=(.1 * sw, .8), wide=.4, brow=-.4, nod=-.08, tilt=.06 * sw, arms=(1.9, 2.1), blink=lt - .8)
        for U, i in US:
            a = .15 + .42 * i
            k = ease(seg(lt, a, a + .28))
            ov = 1 + .12 * math.exp(-6 * max(0, lt - a - .28)) * math.sin(20 * max(0, lt - a - .28))
            s = (.92 + .10 * (i % 2))
            U.scale = (s * lerp(.10, 1, k * ov), s * lerp(.10, 1, k * ov), s * lerp(1.5, 1, k)) if k > 0 else (1e-4,) * 3
            U.location = (.10 + .035 * i * sw + .05 * math.sin(i * 2.1), -.12, 1.95 + .52 * i + .5 * (1 - k))
            U.rotation_euler = (.03 * math.sin(i * 1.7), .05 * i * sw * .5 + .05 * math.sin(i * 2.7), i + lt * .4 * (1 if i % 2 else -1))
        cam((lerp(-1.3, .3, ease(u)), lerp(-3.4, -5.6, ease(u)), lerp(.9, 1.6, u)), (0, 0, lerp(1.35, 2.45, ease(u))), 27, roll=lerp(-.07, .06, u))
        return {}
    return anim
