"""FILM 6, scene 14: July 2012. The biggest near miss that nobody noticed.

Lines: 0 Z and in the year two thousand and twelve the Sun sneezed again. with the strength of that night! | 1 B and where were we?! | 2 Z we had already passed by there. a week before | 3 B a week?! I come a week late to the doctor! |
4 Z and the storm hit a spacecraft | 5 B poor thing! and what did it do? | 6 Z it measured the storm, and sent us the numbers | 7 B in the face of the storm... while writing the report! |
8 Z and one of the scientists said: if it had hit us, we would still be picking up the pieces | 9 B from today on I will never say that a week does not matter
"""
import math
import random

try:
    import bpy
    import cast as C
    import kit as K
    import sea5 as Z5
    import space3 as S3
    import villa as V
    import wire as W
    from f402_crowd import place
    from f606_chase import globe
    from f608_race import space, sun
    from f609_sneeze import Rope
    from f613_blackout import City
    from mathutils import Vector
    from m001_knock import HANG, UP, cam, hands, live
    seg, ease, lerp = K.seg, K.ease, K.lerp
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
FULL = ("s_again",)
SOURCES = [(0, 0, "NASA 2014"), (2, 2, "NASA 2014"), (4, 4, "NASA 2014"), (6, 6, "NASA 2014"), (8, 8, "NOAA NESDIS")]


def shots(T):
    w = T.w
    return [dict(t0=0, f=live(s_again)), dict(t0=w(1) - .3, f=live(s_orrery)), dict(t0=w(2) - .3, f=live(s_corner)), dict(t0=w(3) - .3, f=live(s_doctor)), dict(t0=w(4) - .3, f=live(s_craft)), dict(t0=w(5) - .3, f=live(s_poor)),
            dict(t0=w(6) - .3, f=live(s_numbers)), dict(t0=w(7) - .3, f=live(s_desk)), dict(t0=w(8) - .3, f=live(s_pieces)), dict(t0=w(9) - .3, f=live(s_kiss))]


def probe(par=None, s=1.):
    """A little spacecraft with a face: gold box, two blue wings, a dish for a hat, a long nose for measuring. Returns (E, eyes, wings, mouth)."""
    E = K.empty("pr", (0, 0, 0), par)
    E.scale = (s,) * 3
    go, st, wh = K.pbr("foil", (1, .62, .16), .28, 1., bump=.9, bscale=9), K.pbr("rls", (.55, .56, .60), .25, 1.), K.pbr("whs", (.95, .92, .85), .4)
    K.prim("cube", "p", go, E, scale=(.30, .26, .30), bevel=.05, size=2)
    for z in (-.31, .31):
        K.prim("cube", "p", st, E, loc=(0, 0, z), scale=(.27, .23, .02), bevel=.01, size=2)
    W_ = []
    for q in (-1, 1):
        J = K.empty("pw", (q * .30, 0, .05), E)
        K.prim("cylinder", "p", st, J, loc=(q * .08, 0, 0), rot=(0, PI / 2, 0), radius=.02, depth=.18, vertices=14)
        for k in range(3):
            K.prim("cube", "p", K.pbr("cel", (.015, .06, .32), .12, .3, coat=1.), J, loc=(q * (.33 + .32 * k), 0, 0), scale=(.150, .012, .22), bevel=.006, size=2)
            for z in (-.075, .075):
                K.prim("cube", "p", st, J, loc=(q * (.33 + .32 * k), -.014, z), scale=(.150, .002, .004), size=2)
        W_.append((q, J))
    D = K.empty("pd", (0, 0, .36), E)
    V.lathe("p", [(0, .02), (.12, .05), (.24, .13), (.30, .20), (.295, .205), (.23, .145), (.11, .07), (0, .045)], wh, D, n=50)
    K.tube("p", [(0, 0, .04), (0, 0, .27)], .010, st, D)
    K.prim("ico_sphere", "p", K.pbr("um0", (.95, .10, .08), .4), D, loc=(0, 0, .28), subdivisions=3, radius=.026)
    e = Z5.eyes(E, .085, .115, -.24, .07)
    m = K.prim("uv_sphere", "p", K.pbr("gmo", (.22, .01, .015), .4), E, loc=(0, -.262, -.12), scale=(.06, .02, .02), segments=30, ring_count=18)
    return E, e, W_, m, D


def fire(n=60, seed=3):
    """A front of hot gas: puffs in three reds. f(t, x, r) lays it round (x, y, z) as a wall."""
    r = random.Random(seed)
    cs = (((.95, .12, .02), (1, .10, .01), 1.0), ((1, .42, .04), (1, .34, .03), 1.5), ((.55, .03, .25), (.8, .03, .25), .7))
    ms = [K.pbr("fr%d" % i, c, .7, emit=e, es=k, sss=.1) for i, (c, e, k) in enumerate(cs)]
    O = []
    for i in range(n):
        o = K.prim("ico_sphere", "fr", ms[i % 3], None, subdivisions=4, radius=r.uniform(.35, .75))
        for v in o.data.vertices:
            v.co *= 1 + .28 * K.fbm(v.co.x * 2 + i, v.co.y * 2, v.co.z * 2, 3)
        O.append((o, r.uniform(-1, 1), r.uniform(-1, 1), r.uniform(0, 1), i))
    return O


def s_again(S, T):
    """The Sun holds its breath, its cheeks swell, and a wall of fire leaves it, straight at the lens, and past it."""
    space(21)
    E, look = sun((0, 7, 1.2), 2.6, True)
    F = fire(70)
    mo = K.prim("uv_sphere", "mo", K.pbr("gmo2", (.12, .0, .0), .8), E, loc=(0, -2.46, -.72), scale=(.3, .1, .3), segments=40, ring_count=24)
    R = [Rope(3, 80, (1, .30, .04), 2.2, .05, None, i) for i in range(4)]
    K.light("AREA", (0, 1, 3), 60, (1, .6, .3), 2., (0, 6, 1))
    d = T.w(1) - .3
    a = d * .52

    def anim(t, lt, u):
        h = ease(seg(lt, .2, a - .1))
        x = seg(lt, a, a + .10)
        E.scale = (1 + .07 * h - .10 * x, 1, 1 + .05 * h - .06 * x)
        E.location.y = 7 + .5 * h - .5 * x
        E.rotation_euler = (-.16 * h + .30 * x * math.exp(-1.5 * max(0, lt - a)), .02 * math.sin(lt * 34) * h * (1 - x), 0)
        look(t, (0, .4 * h - .3 * x), .9 * h * (1 - x), .09 if lt > a else 9)
        o = x * math.exp(-1.0 * max(0, lt - a - .2))
        mo.scale = (.22 + .30 * o, .1, .06 + .55 * o)
        g = max(0, lt - a)
        for o_, p, q, r, i in F:
            s = g * (2.6 + 1.6 * r)
            o_.location = (p * (.3 + .62 * s), 4.4 - s * 1.55, .35 + q * (.2 + .48 * s))
            o_.scale = ((.25 + .30 * s) * (1 + .1 * math.sin(t * 9 + i)),) * 3
            o_.rotation_euler = (t * 2 + i, t, 0)
            o_.hide_render = g <= 0 or o_.location.y < -3.4
        for i, rp in enumerate(R):
            b = 2 * PI * i / 4 + .5
            L = .6 + .35 * math.sin(t * 2 + i) + .8 * x
            P = lambda q, b=b, L=L: Vector((0, 6.4, 1.2)) + Vector((math.cos(b + .5 * (q - .5)), 0, math.sin(b + .5 * (q - .5)))) * (2.5 + L * math.sin(PI * q))
            rp.lay(P, 4, .07)
        sh = .05 * x * math.exp(-2 * g)
        cam((lerp(-1.4, .6, ease(u)) + sh * math.sin(lt * 60), lerp(-4.0, -5.2, u), lerp(.4, 1.5, u) + sh * math.cos(lt * 51)), (0, 6, 1.25), 25, roll=lerp(-.09, .07, u))
        return {}
    return anim


def s_orrery(S, T):
    """A brass solar system on the table. He turns the handle and looks for us; we are not where we were."""
    K.world((.012, .012, .03), 1)
    K.prim("cube", "w", K.pbr("wlb", (.10, .07, .22), .85, bump=.3, bscale=12), None, loc=(0, 2.8, 1.5), scale=(6, .05, 3), size=2)
    wd, go = K.pbr("clb", (.24, .085, .035), .4, coat=.5, bump=.4, bscale=6), K.pbr("gol", (1, .66, .22), .22, 1.)
    K.prim("cylinder", "tb", wd, None, loc=(0, 0, .70), radius=1.25, depth=.06, vertices=80, bevel=.015)
    K.prim("cylinder", "tb", wd, None, loc=(0, 0, .34), radius=.10, depth=.68, vertices=30)
    V.lathe("o", [(0, 0), (.20, 0), (.18, .04), (.05, .08), (.035, .42), (0, .43)], go, None, n=50).location = (0, 0, .73)
    K.prim("ico_sphere", "o", K.pbr("sunb", (1, .6, .1), .4, emit=(1, .42, .05), es=2.6), None, loc=(0, 0, 1.24), subdivisions=5, radius=.15)
    K.light("POINT", (0, 0, 1.24), 13, (1, .62, .25), .15)
    AR = []
    for i, (r, z, rad, c, v) in enumerate(((.34, .92, .045, (.6, .5, .45), 2.6), (.52, .98, .065, (.95, .65, .25), 1.6), (.76, 1.05, .10, None, 1.), (1.02, 1.0, .06, (.85, .22, .06), .55))):
        A = K.empty("ar", (0, 0, 0))
        K.tube("o", [(0, 0, z - .10), (r, 0, z - .10), (r, 0, z)], .011, go, A)
        K.prim("torus", "o", go, None, loc=(0, 0, z - .10), major_radius=r, minor_radius=.004, major_segments=90, minor_segments=8)
        if c:
            K.prim("ico_sphere", "o", K.pbr("plt%d" % i, c, .5, bump=.3, bscale=9), A, loc=(r, 0, z + .03), subdivisions=5, radius=rad)
        else:
            G = globe((r, 0, z + .06), rad, A)
        AR.append((A, v))
    GR = K.empty("gr", (.74, .92, .80))
    GR.rotation_euler.z = PI                                                            # the crank is on his side of the table
    K.tube("o", [(0, .3, 0), (0, 0, 0), (0, 0, .14), (0, -.12, .14)], .014, go, GR)
    b = W.burghi()
    K.light("AREA", (-2.4, -2.6, 2.6), 60, (.45, .55, 1), 1., (0, 0, 1))
    K.light("AREA", (2.6, -1.4, 2.4), 45, (1, .5, .3), 1., (0, 0, 1))

    def anim(t, lt, u):
        for A, v in AR:
            A.rotation_euler.z = lt * v * 1.7 + 1.6 * v
        GR.rotation_euler.y = lt * 9
        an = lt * 1.7 + 1.6
        place(b, .05 + .3 * math.sin(lt * 2), .95, .25 + .05 * abs(math.sin(lt * 8)), .05)
        C.act(t, T.amp(t, "B"), look=(.8 * math.cos(an), -.35), wide=.9, brow=.5, tilt=.12 * math.sin(lt * 4), nod=.10, arms=(1.7, 1.5 + .3 * math.sin(lt * 9)), blink=lt - .8)
        cam((lerp(-1.7, .8, ease(u)), lerp(-2.6, -2.9, u), lerp(2.1, 1.5, u)), (0, .15, lerp(1.08, 1.2, u)), 28, roll=lerp(-.10, .07, u))
        return {}
    return anim


def s_corner(S, T):
    """The Earth in a bowler hat turns the corner, whistling. Behind it, the crossroads disappear in fire."""
    space(23)
    cs = K.pbr("cbs", (.20, .16, .34), .8, bump=.7, bscale=5, col2=(.13, .10, .26), cscale=4)
    K.prim("cube", "rd", cs, None, loc=(0, 1.0, -.06), scale=(9, 1.6, .06), bevel=.02, size=2)
    K.prim("cube", "rd", cs, None, loc=(-2.6, 7, -.06), scale=(1.4, 5, .06), size=2)
    for i in range(16):
        K.prim("cube", "ln", K.pbr("um1", (1, .93, .80), .5, emit=(1, .9, .7), es=.3), None, loc=(-7 + i, 1.0, .008), scale=(.26, .04, .004), size=2)
    st = K.pbr("5t", (.03, .05, .06), .4, .6)
    LP = []
    for x, y in ((-.9, 2.35), (2.9, 2.35), (-4.4, 2.4)):
        V.lathe("lp", [(.14, 0), (.12, .06), (.04, .14), (.03, 2.5), (.05, 2.55)], st, None, n=30).location = (x, y, 0)
        K.prim("ico_sphere", "lp", K.pbr("lpg", (1, .9, .6), .3, emit=(1, .78, .40), es=2.4), None, loc=(x, y, 2.72), subdivisions=4, radius=.17)
        LP.append(K.light("POINT", (x, y - .25, 2.6), 26, (1, .74, .40), .15))
    G = K.empty("gg")
    g = globe((0, 0, 1.18), .62, G)
    e = Z5.eyes(G, .115, .155, -.60, 1.30)
    ch = K.pbr("gck", (.9, .25, .2), .6, sss=.3)
    mo = K.prim("torus", "mo", K.pbr("um0", (.95, .10, .08), .4), G, loc=(0, -.655, 1.02), rot=(PI / 2, 0, 0), major_radius=.035, minor_radius=.018, major_segments=30)
    bk = K.pbr("tph", (.012, .012, .016), .35, coat=.4)
    V.lathe("bw", [(.40, 0), (.42, .02), (.30, .03), (.29, .16), (.20, .29), (0, .33)], bk, G, n=60).location = (.02, .02, 1.70)
    LG = []
    sh = K.pbr("trr", (.70, .03, .03), .35, coat=.6)
    for q in (-1, 1):
        J = K.empty("lg", (q * .20, 0, .62), G)
        K.tube("l", [(0, 0, 0), (0, 0, -.28), (0, 0, -.52)], .045, bk, J)
        K.prim("ico_sphere", "l", sh, J, loc=(0, -.09, -.55), scale=(.085, .18, .07), subdivisions=4)
        LG.append((q, J))
    ar = K.tube("a", [(.58, -.05, 1.12), (.78, -.18, .92), (.80, -.30, .72)], .040, bk, G)
    K.tube("a", [(-.58, -.05, 1.12), (-.76, -.10, .90), (-.66, -.25, .74)], .040, bk, G)
    CN = K.empty("cn", (.80, -.32, .70), G)
    K.tube("a", [(0, 0, -.66), (0, 0, .02), (0, .05, .09), (0, .13, .05)], .018, K.pbr("gol", (1, .66, .22), .22, 1.), CN)
    F = fire(80, 7)
    nt = W.notes(7)
    L = K.light("POINT", (-2.6, 3.5, 1.5), 0, (1, .34, .06), 1.)
    K.light("AREA", (2.8, -2.8, 3), 110, (1, .80, .58), 1.2, (0, .6, 1.1))
    K.light("AREA", (-3, -2.4, 2.2), 50, (.4, .5, 1), 1.2, (0, .6, 1.1))
    d = T.w(3) - T.w(2)
    a = d * .48

    def anim(t, lt, u):
        s = lt * 7.5
        x = lerp(-1.6, 1.25, u)
        G.location = (x, .75, .05 * abs(math.sin(s)))
        G.rotation_euler = (0, .06 * math.sin(s), .85 - .35 * u)
        g.rotation_euler.z = lt * .5
        for q, J in LG:
            J.rotation_euler.x = .75 * math.sin(s + (0 if q > 0 else PI))
        CN.rotation_euler.x = .5 * math.sin(s)
        Z5.look(e, .3, .25, .115, lt - .8 if lt < 1.5 else lt - 2.4, .1)
        mo.scale = (1 + .25 * math.sin(lt * 13),) * 3
        nt(t, [Vector((x + .3, .0, 1.3))], 1, .9)
        g_ = max(0, lt - a)
        L.data.energy = 900 * min(1, g_ * 3) * (.8 + .2 * math.sin(t * 23))
        for o, p, q, r, i in F:
            k = g_ * (1.6 + r)
            o.location = (-2.7 + p * min(1.5, .5 + .5 * k), 11 - 10 * min(.86, k * .42) + 1.2 * q, .7 + abs(q) * min(2.6, k * .9))
            o.scale = (min(1.7, .4 + .45 * k) * (1 + .1 * math.sin(t * 8 + i)),) * 3
            o.rotation_euler = (t * 1.5 + i, t, 0)
            o.hide_render = g_ <= 0
        sh_ = .03 * math.exp(-2 * g_) * (g_ > 0)
        cam((lerp(2.0, .5, ease(u)) + sh_ * math.sin(lt * 60), lerp(-4.0, -4.9, u), lerp(.7, 1.5, u)), (lerp(-.7, .15, u), .9, lerp(1.15, 1.28, u)), 26, roll=lerp(.09, -.06, u))
        return {}
    return anim


def s_doctor(S, T):
    """The waiting room, a week too late: dust, cobwebs, and a cactus on the next chair that has grown a flower."""
    K.world((.02, .025, .03), 1)
    K.prim("cube", "f", K.pbr("til", (.10, .30, .36), .2, coat=.8, col2=(.70, .80, .80), cscale=1.6), None, loc=(0, 1, -.05), scale=(6, 5, .05), size=2)
    wl = K.pbr("wdr", (.62, .80, .66), .85)
    K.prim("cube", "w", wl, None, loc=(0, 1.3, 1.5), scale=(6, .05, 2.5), size=2)
    K.prim("cube", "w", K.pbr("wdr2", (.16, .42, .36), .7), None, loc=(0, 1.24, .45), scale=(6, .03, .45), size=2)
    st, og = K.pbr("rls", (.55, .56, .60), .25, 1.), K.pbr("cho", (.95, .42, .05), .45, coat=.6)
    CH = (-1.15, -.05, 1.05)
    for x in CH:
        K.prim("cube", "c", og, None, loc=(x, .55, .46), scale=(.38, .34, .035), bevel=.03, size=2)
        K.prim("cube", "c", og, None, loc=(x, .92, .88), rot=(-.12, 0, 0), scale=(.38, .035, .30), bevel=.03, size=2)
        for q in (-1, 1):
            K.tube("c", [(x + q * .33, .24, .44), (x + q * .35, .20, 0)], .018, st)
            K.tube("c", [(x + q * .33, .88, .60), (x + q * .33, .90, .2), (x + q * .35, .96, 0)], .018, st)
    CK = K.empty("ck", (.0, 1.18, 2.15))
    K.prim("cylinder", "k", K.pbr("whs", (.95, .92, .85), .4), CK, rot=(PI / 2, 0, 0), radius=.30, depth=.05, vertices=60, bevel=.01)
    K.prim("torus", "k", og, CK, loc=(0, -.02, 0), rot=(PI / 2, 0, 0), major_radius=.30, minor_radius=.03, major_segments=60)
    bk = K.pbr("5k", (.01, .01, .02), .04, coat=1.)
    for i in range(12):
        a = PI * i / 6
        K.prim("cube", "k", bk, CK, loc=(.24 * math.sin(a), -.03, .24 * math.cos(a)), rot=(0, a, 0), scale=(.007, .004, .022), size=2)
    HN = []
    for l, w in ((.15, .013), (.22, .008)):
        J = K.empty("hn", (0, -.035, 0), CK)
        K.prim("cube", "k", bk, J, loc=(0, 0, l / 2), scale=(w, .004, l / 2), size=2)
        HN.append(J)
    wb = K.pbr("web", (.92, .94, .96), .6, emit=(.9, .95, 1), es=.10)
    for x0, z0, s in ((-1.55, 1.95, 1), (1.62, 1.85, -1)):                                # cobwebs in the corners of things
        for k in range(6):
            a = s * (.1 + .27 * k) if s > 0 else PI - (.1 + .27 * k)
            K.tube("wb", [(x0, 1.20, z0), (x0 + .75 * math.cos(a), 1.20, z0 - .75 * abs(math.sin(a)))], .0035, wb)
        for r in (.2, .36, .52, .68):
            K.tube("wb", [(x0 + s * r * math.cos(.1 + .27 * k * .5) * (1 - .06 * (k % 2)), 1.20, z0 - r * math.sin(.1 + .27 * k * .5) * (1 - .06 * (k % 2))) for k in range(11)], .003, wb)
    b = W.burghi()
    PT = K.empty("pt", (1.05, .52, .50))
    V.lathe("p", [(0, 0), (.13, 0), (.18, .20), (.20, .20), (.20, .25), (.16, .25), (0, .22)], K.pbr("pot", (.65, .22, .09), .8, bump=.3, bscale=9), PT, n=40)
    gr = K.pbr("cgr", (.08, .38, .16), .6, coat=.2, sss=.1)
    K.prim("ico_sphere", "p", gr, PT, loc=(0, 0, .52), scale=(.155, .155, .32), subdivisions=5)
    for i in range(10):
        a = PI * i / 5
        K.tube("p", [(.150 * math.cos(a) * m, .150 * math.sin(a) * m, z) for z, m in ((.30, .8), (.45, 1.02), (.60, 1.0), (.75, .70))], .016, gr, PT)
    ce = Z5.eyes(PT, .050, .068, -.145, .60)
    FW = K.empty("fw", (.02, 0, .84), PT)
    for k in range(7):
        K.prim("ico_sphere", "p", K.pbr("plh2", (1, .22, .50), .5, sss=.3), FW, loc=(.07 * math.cos(k * .9), .07 * math.sin(k * .9), 0), scale=(1.2, 1.2, .5), subdivisions=3, radius=.045)
    K.prim("ico_sphere", "p", K.pbr("bcp", (1, .72, .02), .5), FW, loc=(0, 0, .02), subdivisions=3, radius=.035)
    r = random.Random(2)
    NW = K.empty("nw", (-1.15, .50, .50))
    for i in range(9):
        K.prim("cube", "n", K.pbr("ev%d" % (i % 3), ((.93, .88, .74), (.70, .85, .92), (.95, .72, .60))[i % 3], .8), NW, loc=(r.uniform(-.03, .03), r.uniform(-.03, .03), .018 + .034 * i), rot=(0, 0, r.uniform(-.25, .25)), scale=(.21, .16, .016), bevel=.004, size=2)
    K.light("AREA", (-2.4, -2.8, 2.8), 95, (1, .86, .66), 1.2, (0, .5, 1))
    K.light("AREA", (2.6, -1.6, 2.4), 55, (.45, .75, 1), 1.2, (0, .5, 1))

    def anim(t, lt, u):
        for J, v in zip(HN, (1.1, 13.)):
            J.rotation_euler.y = lt * v + 1
        k = ease(seg(lt, .3, .7))
        place(b, -.05, .10, .30, .05)
        C.act(t, T.amp(t, "B"), look=(lerp(-.4, .7, ease(seg(lt, 1.0, 1.3))), .15), wide=.7, brow=.5, tilt=.10 * math.sin(lt * 3.2), nod=.03, arms=(lerp(1.0, 2.4, k), lerp(1.0, 1.9, k)), blink=lt - 1.1)
        Z5.look(ce, -.8, lerp(-.2, .3, seg(lt, .8, 1.0)), .050, lt - 1.6, .1)
        s = 1 + .10 * math.sin(lt * 4)
        FW.scale = (s,) * 3
        cam((lerp(1.5, -.4, ease(u)), lerp(-2.7, -3.5, u), lerp(1.0, 1.55, u)), (lerp(.2, .02, u), .3, lerp(1.10, 1.22, u)), 28, roll=lerp(.10, -.07, u))
        return {}
    return anim


def wavefront(F, t, x, k=1.):
    for o, p, q, r, i in F:
        o.location = (x - 1.3 * r - .5 * math.sin(t * 3 + i), 1.0 + 1.7 * p, 1.2 + 2.0 * q)
        o.scale = (k * (1.0 + .5 * r) * (1 + .10 * math.sin(t * 8 + i)),) * 3
        o.rotation_euler = (t * 1.4 + i, t, 0)


def s_craft(S, T):
    """It is alone out there. It hears something behind it. It opens an umbrella."""
    space(27)
    E, e, WG, m, D = probe(None, 1.)
    F = fire(80, 11)
    UM = K.empty("um")
    st = K.pbr("rls", (.55, .56, .60), .25, 1.)
    K.tube("u", [(0, 0, 0), (0, 0, .62)], .012, st, UM)
    SG = []
    for i in range(10):
        g = K.empty("ug", (0, 0, .62), UM)
        n, v = 8, []
        for k in range(n + 1):
            q = k / n
            for s in (-1, 1):
                v.append((.55 * q * math.cos(s * PI / 10), .55 * q * math.sin(s * PI / 10), .02 - .22 * q * q))
        o = K.mesh("u", v, [(2 * k, 2 * k + 1, 2 * k + 3, 2 * k + 2) for k in range(n)], K.pbr("ub%d" % (i % 2), ((.10, .65, .75), (1, .93, .80))[i % 2], .6, sss=.3), g)
        o.modifiers.new("t", "SOLIDIFY").thickness = .008
        SG.append(g)
    L = K.light("POINT", (-3.2, .6, 1.4), 0, (1, .36, .08), 1.2)
    K.light("AREA", (2.6, -2.8, 2.8), 90, (.60, .75, 1), 1.1, (0, 0, 1.2))
    K.light("AREA", (-1.6, -3.0, .6), 30, (1, .6, .35), 1.1, (0, 0, 1.2))
    d = T.w(5) - T.w(4)
    a = d * .55

    def anim(t, lt, u):
        h = seg(lt, a, a + .15)
        k = max(0, lt - a)
        E.location = (.15 + .10 * math.sin(lt) + .55 * h * (1 - math.exp(-3 * k)), 0, 1.15 + .07 * math.sin(lt * 1.6))
        E.rotation_euler = (.05 * math.sin(lt * 1.3), .35 * h + .10 * math.sin(lt * 27) * h, .12 * math.sin(lt * .8))
        for q, J in WG:
            J.rotation_euler.z = -q * .5 * h if q > 0 else .35 * h
            J.rotation_euler.x = .15 * math.sin(lt * 20 + q) * h
        s = ease(seg(lt, .25, .5))
        Z5.look(e, lerp(.2, -1, s), .1, .085, lt - .2 if lt < .5 else (.09 if h and k < .35 else 9), .3 + .7 * s)
        m.scale = (.06, .02, .02 + .05 * s)
        wavefront(F, t, lerp(-7.5, -1.35, seg(lt, .1, a) ** 1.6) - .1 * h)
        L.data.energy = 60 + 420 * seg(lt, .1, a) ** 2
        op = ease(seg(lt, a - .45, a - .2))
        UM.location = Vector(E.location) + Vector((-.52, -.30, -.10))
        UM.rotation_euler = (.15, -1.0 + .10 * math.sin(lt * 31) * h, 0)
        UM.scale = (max(.01, seg(lt, a - .55, a - .42)),) * 3
        for i, g in enumerate(SG):
            g.rotation_euler = (0, 1.25 * (1 - op), 2 * PI * i / 10)
        sh = .03 * h * math.exp(-1.5 * k)
        cam((lerp(1.6, -.5, ease(u)) + sh * math.sin(lt * 57), lerp(-3.4, -4.3, u), lerp(.8, 1.5, u)), (lerp(.1, -.25, u), 0, 1.22), 27, roll=lerp(-.10, .08, u))
        return {}
    return anim


def s_poor(S, T):
    """He looks up through a telescope with a handkerchief in the other hand."""
    A = W.night(1.0, W.VIOLET, (0, 0, 1.3), seed=145.)
    A.x = 60                                                                             # the curtains run far past both edges of the picture
    for o_ in A.O:
        o_[0].location.x = 25
    W.desert(145, flat=9)
    b = W.burghi()
    go = K.pbr("gol", (1, .66, .22), .22, 1.)
    TL = K.empty("tl", (.62, -.30, 1.42))
    TL.rotation_euler = (0, .85, -.35)
    te, bk = K.pbr("tlt", (.03, .26, .30), .35, coat=.6), K.pbr("tlb", (.03, .03, .035), .5)
    for z0, z1, r_, m in ((.0, .10, .070, bk), (.10, .36, .095, te), (.34, .39, .112, go), (.39, .74, .125, te), (.72, .77, .145, go), (.77, 1.08, .160, te), (1.06, 1.13, .185, go)):   # three square-shouldered tubes, brass rings
        K.prim("cylinder", "t", m, TL, loc=(0, 0, (z0 + z1) / 2), radius=r_, depth=z1 - z0, vertices=60, bevel=.006)
    K.prim("cylinder", "t", K.pbr("tlg", (.10, .45, .55), .03, coat=1., emit=(.10, .55, .60), es=.35), TL, loc=(0, 0, 1.128), radius=.160, depth=.012, vertices=60)
    K.prim("cylinder", "t", go, TL, loc=(-.02, -.17, .56), rot=(PI / 2, 0, 0), radius=.045, depth=.06, vertices=40, bevel=.006)   # the focus wheel
    for q in (-.35, 0, .4):
        K.tube("t", [(.85, -.45, 1.55), (.85 + q, -.45 + .4 * abs(q) + .15, 0)], .022, K.pbr("rkw", (.30, .10, .04), .5, coat=.4))
    HK = K.mesh("hk", [(0, 0, 0)] * 121, [(j * 11 + i, j * 11 + i + 1, (j + 1) * 11 + i + 1, (j + 1) * 11 + i) for j in range(10) for i in range(10)], K.pbr("hkc", (.95, .30, .35), .9, sss=.3))
    HK.modifiers.new("t", "SOLIDIFY").thickness = .006

    def anim(t, lt, u):
        A.move(t)
        place(b, .02, 0, 0, .35)
        C.act(t, T.amp(t, "B"), look=(.7, .5), wide=.8, brow=.9, tilt=-.10 + .05 * math.sin(lt * 3), nod=-.12, arms=(1.4, 2.0 + .25 * math.sin(lt * 6)), blink=lt - 1.0)
        bpy.context.view_layer.update()
        h = min((bpy.data.objects[k].matrix_world.translation.copy() for k in ("b_hand.1", "b_hand.-1")), key=lambda p: p.x)
        co = []
        for j in range(11):
            for i in range(11):
                x, z = (i / 10 - .5) * .38, -.40 * j / 10
                g = .25 + .75 * min(1, j / 5)
                co += (h.x + x * g + .03 * math.sin(j * .7 + lt * 7), h.y - .06 + .05 * math.sin(i * 1.4 + j * .4) * g, h.z + .02 + z)
        HK.data.vertices.foreach_set("co", co)
        HK.data.update()
        cam((lerp(-1.3, .8, ease(u)), lerp(-2.4, -3.2, u), lerp(1.7, 1.3, u)), (.28, 0, lerp(1.35, 1.42, u)), 28, roll=lerp(-.09, .07, u))
        return {}
    return anim


def s_numbers(S, T):
    """A paper tape with holes in it rolls out of the small craft, across the dark, and into our dish."""
    space(29)
    E, e, WG, m, D = probe(None, .80)
    G = globe((3.3, 5.0, -1.2), 2.2)
    n = 170
    TP = K.mesh("tp", [(0, 0, 0)] * (2 * n), [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(n - 1)], K.pbr("pap", (.95, .88, .70), .8, sss=.3))
    TP.modifiers.new("t", "SOLIDIFY").thickness = .005
    r = random.Random(4)
    HO = [(K.prim("cylinder", "ho", K.pbr("5k", (.01, .01, .02), .04, coat=1.), None, rot=(PI / 2, 0, 0), radius=.020, depth=.02, vertices=14), i / 120., r.choice((-.055, 0, .055))) for i in range(120)]
    DS = K.empty("ds", (1.75, .55, .12))
    wh, st = K.pbr("whs", (.95, .92, .85), .4), K.pbr("rls", (.55, .56, .60), .25, 1.)
    DD = K.empty("dd", (0, 0, .62), DS)
    V.lathe("d", [(0, 0), (.20, .03), (.42, .14), (.56, .28), (.55, .29), (.41, .16), (.19, .05), (0, .02)], wh, DD, n=70)
    for k in range(3):
        a = 2 * PI * k / 3
        K.tube("d", [(.5 * math.cos(a), .5 * math.sin(a), .25), (0, 0, .52)], .010, st, DD)
    K.prim("ico_sphere", "d", K.pbr("um0", (.95, .10, .08), .4), DD, loc=(0, 0, .53), subdivisions=3, radius=.04)
    for q in (-1, 1):
        K.tube("d", [(0, 0, .6), (q * .28, 0, 0)], .035, st, DS)
    K.prim("cylinder", "d", K.pbr("asp", (.055, .06, .085), .5), DS, loc=(0, 0, -.04), radius=.62, depth=.08, vertices=60)
    DD.rotation_euler = (0, -.75, 0)
    z = W.ziad((.72, -.40, .12 - .10), -.25)
    K.prim("cylinder", "ped", K.pbr("asp", (.055, .06, .085), .5), None, loc=(.72, -.35, -.02), radius=.45, depth=.08, vertices=50)
    F = fire(26, 5)
    K.light("AREA", (-3, -2.6, 2.4), 90, (1, .50, .22), 1.1, (0, 0, 1.2))
    K.light("AREA", (2.8, -2.8, 3), 110, (.75, .85, 1), 1.1, (.8, 0, 1))
    K.light("SUN", (-6, -2, 3), 1.6, (1, .85, .7), .1, (3, 5, -1))

    def anim(t, lt, u):
        E.location = (-1.85 + .05 * math.sin(lt * 19) * .3, .1, 1.72 + .07 * math.sin(lt * 1.6))
        E.rotation_euler = (.04 * math.sin(lt * 2), .10 + .05 * math.sin(lt * 17), .25)
        for q, J in WG:
            J.rotation_euler.x = .12 * math.sin(lt * 18 + q)
        Z5.look(e, .5, -.4, .085, lt - 1.2, .2)
        m.scale = (.05, .02, .012)
        for o, p, q, r_, i in F:
            o.location = (-4.4 - 1.0 * r_ + .2 * math.sin(t * 3 + i), 1.4 + 1.4 * p, 1.8 + 1.7 * q)
            o.scale = ((1 + .5 * r_) * (1 + .1 * math.sin(t * 8 + i)),) * 3
        a, b = Vector(E.location) + Vector((.10, -.22, -.10)), DS.location + Vector((-.32, -.05, .98))
        k = ease(seg(lt, .15, 1.5))

        def P(q):
            p = a.lerp(b, q)
            return p + Vector((0, -.25 * math.sin(PI * q), -.35 * math.sin(PI * q) + .16 * math.sin(q * 15 - lt * 5) * math.sin(PI * q)))
        co = []
        for i in range(n):
            p = P(k * i / (n - 1))
            co += (p.x, p.y, p.z - .085, p.x, p.y - .02, p.z + .085)
        TP.data.vertices.foreach_set("co", co)
        TP.data.update()
        for o, q, dz in HO:
            q = (q + lt * .16) % 1
            o.location = P(q) + Vector((0, -.012, dz))
            o.hide_render = q > k * .985
        hands(z, HANG, ((.42, -.34, 1.08, .2, .5), (-.42, -.34, lerp(1.20, 1.62, ease(seg(lt, .4, .8))), .0, .7)), ease(seg(lt, .1, .5)))
        K.face(z, brows=.6, lids=.05, jaw=T.amp(t, "Z"), yaw=-.10, pitch=-.04, blink=lt - .9)
        S3.wear(z)
        cam((lerp(-1.9, .5, ease(u)), lerp(-3.9, -4.7, u), lerp(1.9, 1.35, u)), (lerp(-.6, .10, u), .1, lerp(1.35, 1.2, u)), 26, roll=lerp(.09, -.06, u))
        return {}
    return anim


def s_desk(S, T):
    """In the storm it sits at its desk: tie in the wind, papers flying, one hand on the lamp. It goes on writing."""
    space(31)
    E, e, WG, m, D = probe(None, .92)
    E.location = (0, .35, 1.28)
    wd = K.pbr("clb", (.24, .085, .035), .4, coat=.5, bump=.4, bscale=6)
    DK = K.empty("dk")
    K.prim("cube", "d", wd, DK, loc=(0, -.20, .78), scale=(.92, .36, .035), bevel=.012, size=2)
    for q in (-1, 1):
        K.prim("cube", "d", wd, DK, loc=(q * .72, -.18, .40), scale=(.17, .30, .37), bevel=.012, size=2)
        for k in range(3):
            K.prim("cube", "d", K.pbr("cld", (.10, .035, .018), .45, coat=.4), DK, loc=(q * .72, -.49, .20 + .21 * k), scale=(.14, .012, .085), bevel=.01, size=2)
            K.prim("ico_sphere", "d", K.pbr("gol", (1, .66, .22), .22, 1.), DK, loc=(q * .72, -.515, .20 + .21 * k), subdivisions=3, radius=.022)
    LM = K.empty("lm", (-.66, -.20, .81), DK)
    og = K.pbr("um0", (.95, .10, .08), .4, coat=.6)
    V.lathe("l", [(0, 0), (.12, 0), (.11, .03), (.02, .04), (.016, .34)], og, LM, n=40)
    V.lathe("l", [(.17, .30), (.06, .46), (0, .47)], og, LM, n=40)
    K.prim("ico_sphere", "l", K.pbr("lpg", (1, .9, .6), .3, emit=(1, .78, .40), es=3.), LM, loc=(0, 0, .33), subdivisions=3, radius=.055)
    K.light("POINT", (0, -.05, .30), 5, (1, .75, .4), .06).parent = LM
    TI = K.mesh("ti", [(0, 0, 0)] * 24, [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(11)], K.pbr("tie", (.05, .20, .75), .6, sss=.2))
    TI.modifiers.new("t", "SOLIDIFY").thickness = .014
    PN = K.empty("pn")
    K.prim("cylinder", "p", K.pbr("pcl", (1, .55, .03), .35, coat=.5), PN, loc=(0, 0, .16), radius=.018, depth=.28, vertices=14)
    K.prim("cone", "p", K.pbr("waf", (.85, .50, .18), .7), PN, loc=(0, 0, .0), rot=(PI, 0, 0), radius1=.018, radius2=.002, depth=.05, vertices=14)
    K.prim("cube", "p", K.pbr("lin", (.92, .90, .86), .8, sss=.2), DK, loc=(.10, -.30, .820), rot=(0, 0, .06), scale=(.20, .14, .004), size=2)
    LN = [K.prim("cube", "ln", K.pbr("5k", (.01, .01, .02), .04, coat=1.), DK, loc=(.10, -.22 - .035 * i, .826), scale=(.001, .004, .001), size=2) for i in range(6)]
    r = random.Random(7)
    PP = [(K.prim("cube", "pp", K.pbr("ev%d" % (i % 3), ((.93, .88, .74), (.70, .85, .92), (.95, .72, .60))[i % 3], .8, sss=.2), None, scale=(.14, .10, .003), size=2), r.uniform(-1, .9), r.uniform(.6, 2.4), r.random(), r.uniform(1.1, 1.9)) for i in range(26)]
    F = fire(46, 9)
    SK = [(K.prim("cube", "sk", K.pbr("prt", (1, .8, .4), .4, emit=(1, .58, .14), es=4.), None, scale=(.16, .004, .004), size=2), r.uniform(-1.2, 1.2), r.uniform(.2, 2.6), r.random()) for _ in range(40)]
    K.light("AREA", (-3.2, -1.8, 2.4), 150, (1, .45, .16), 1.1, (0, 0, 1.1))
    K.light("AREA", (2.6, -2.8, 2.6), 60, (.55, .72, 1), 1.1, (0, 0, 1.1))

    def anim(t, lt, u):
        E.rotation_euler = (.10, .10 + .05 * math.sin(lt * 23), 0)
        for q, J in WG:
            J.rotation_euler = (.12 * math.sin(lt * 21 + q), 0, .35 if q < 0 else -.12)
        for o, p, q, r_, i in F:
            o.location = (-3.4 - .9 * r_ + .3 * math.sin(t * 5 + i), 1.6 + 1.6 * p, 1.3 + 1.9 * q)
            o.scale = ((.9 + .5 * r_) * (1 + .1 * math.sin(t * 9 + i)),) * 3
        Z5.look(e, .25 + .15 * math.sin(lt * 11), -.9 if (lt % 1.7) < 1.2 else .1, .085, lt - 1.0, .0)
        m.scale = (.05, .02, .010)
        DK.rotation_euler.y = .015 * math.sin(lt * 25)
        LM.rotation_euler.y = .25 + .10 * math.sin(lt * 19)
        co = []
        for i in range(12):
            q = i / 11
            w = .030 + .045 * q if i else .05
            x, z = .02 + .55 * q, .98 - .03 * q + .10 * q * math.sin(q * 9 - lt * 22)
            co += (x, .05 - .03 * q, z - w, x, .03 - .03 * q, z + w)
        TI.data.vertices.foreach_set("co", co)
        TI.data.update()
        ln = min(5.999, lt * 2.6)
        for i, o in enumerate(LN):
            f = min(1, max(0, ln - i))
            o.scale.x = max(.001, .16 * f)
            o.location.x = -.06 + .16 * f
        i = int(ln)
        PN.location = (-.06 + .32 * (ln - i), -.22 - .035 * i, .85)
        PN.rotation_euler = (-.35, .45 + .1 * math.sin(lt * 30), 0)
        for o, y, z, p, v in PP:
            g = (lt * .5 * v + p) % 1
            o.location = (-3.2 + 6.8 * g, y + .3 * math.sin(g * 9 + p * 6), z + .3 * math.sin(g * 12 + p * 9))
            o.rotation_euler = (t * 5 * v + p * 9, t * 4, p * 6)
        for o, y, z, p in SK:
            g = (lt * 2.2 + p) % 1
            o.location = (-3.2 + 7 * g, y, z)
        cam((lerp(1.5, -.4, ease(u)), lerp(-3.0, -3.8, u), lerp(1.9, 1.45, u)), (0, 0, lerp(1.10, 1.18, u)), 28, roll=lerp(.12, -.09, u))
        return {}
    return anim


def s_pieces(S, T):
    """What would have been: a dawn street, a broom, and a mountain of toasters, telephones and satellites."""
    K.world((.62, .32, .34), .55)
    K.light("SUN", (-5, -6, 3), 2.6, (1, .62, .40), .08, (0, 0, 1))
    K.light("AREA", (4, -4, 4), 110, (.45, .55, 1), 2.2, (0, 0, 1))
    K.prim("cylinder", "g", K.pbr("pav", (.34, .26, .28), .75, bump=.4, bscale=6, col2=(.26, .19, .23), cscale=3), None, loc=(0, 3, -.10), radius=17, depth=.2, vertices=90)
    r = random.Random(6)
    dk = K.pbr("bdk", (.16, .13, .24), .8)
    for i in range(15):
        a = PI * (i + .5) / 15
        h = r.uniform(2.2, 6)
        K.prim("cube", "b", K.pbr("bd%d" % (i % 3), ((.50, .22, .24), (.38, .22, .36), (.62, .36, .26))[i % 3], .8), None, loc=(11 * math.cos(a), 3 + 9 * math.sin(a), h / 2), rot=(0, 0, a - PI / 2), scale=(.95, .8, h / 2), bevel=.02, size=2)
        for j in range(int(h / .7)):
            for k in (-1, 0, 1):
                K.prim("cube", "b", dk, None, loc=(11 * math.cos(a) - .82 * math.cos(a) + k * .55 * math.sin(a), 3 + 9 * math.sin(a) - .82 * math.sin(a) - k * .55 * math.cos(a), .5 + .7 * j), rot=(0, 0, a - PI / 2), scale=(.17, .03, .22), size=2)
    st, bk, sm = K.pbr("rls", (.55, .56, .60), .25, 1.), K.pbr("5k", (.01, .01, .02), .04, coat=1.), K.pbr("smk", (.30, .26, .32), 1., alpha=.35, sss=.2)
    cs = ((.95, .10, .08), (.10, .60, .62), (1, .62, .06), (.92, .90, .84), (.40, .18, .62), (.25, .55, .20))
    IT = []
    for i in range(74):
        q = (i / 74) ** .62
        a = i * 2.39996
        R = 1.75 * q
        z = 1.55 * (1 - q) ** 1.1 + .15
        E = K.empty("it", (.95 + R * math.cos(a), 1.1 + .8 * R * math.sin(a), z))
        E.rotation_euler = (r.uniform(-1, 1), r.uniform(-1, 1), r.uniform(0, 6))
        c = K.pbr("jk%d" % (i % 6), cs[i % 6], .4, coat=.6)
        k = i % 6
        if k == 0:                                                                       # toaster
            K.prim("cube", "i", c, E, scale=(.22, .13, .15), bevel=.05, size=2)
            K.prim("cube", "i", bk, E, loc=(0, 0, .15), scale=(.15, .03, .008), size=2)
        elif k == 1:                                                                     # television
            K.prim("cube", "i", c, E, scale=(.25, .17, .20), bevel=.03, size=2)
            K.prim("cube", "i", bk, E, loc=(-.03, -.17, 0), scale=(.18, .012, .14), bevel=.03, size=2)
            for s in (-1, 1):
                K.tube("i", [(0, 0, .2), (s * .16, 0, .42)], .008, st, E)
        elif k == 2:                                                                     # telephone
            K.prim("cube", "i", c, E, scale=(.17, .13, .07), bevel=.04, size=2)
            K.tube("i", [(-.20, 0, .10), (-.14, 0, .15), (.14, 0, .15), (.20, 0, .10)], .04, c, E, taper=(1.4, .8, .8, 1.4))
        elif k == 3:                                                                     # wing of a satellite
            K.prim("cube", "i", K.pbr("cel", (.015, .06, .32), .12, .3, coat=1.), E, scale=(.34, .012, .17), size=2)
            K.prim("cube", "i", st, E, loc=(0, -.014, 0), scale=(.34, .002, .006), size=2)
            K.prim("cube", "i", K.pbr("foil", (1, .62, .16), .28, 1., bump=.9, bscale=9), E, loc=(-.45, 0, 0), scale=(.11, .11, .11), bevel=.02, size=2)
        elif k == 4:                                                                     # lamp
            V.lathe("i", [(.0, 0), (.12, 0), (.02, .04), (.02, .30)], st, E, n=30)
            V.lathe("i", [(.19, .26), (.08, .48)], c, E, n=30)
        else:                                                                            # dish
            V.lathe("i", [(0, 0), (.14, .04), (.26, .15), (.25, .155), (.13, .055), (0, .015)], K.pbr("whs", (.95, .92, .85), .4), E, n=40)
        IT.append((E, Vector(E.location), r.random()))
    SM = [(K.prim("ico_sphere", "sm", sm, None, subdivisions=3, radius=.22), r.random(), r.uniform(-.9, .9)) for _ in range(16)]
    z = W.ziad((-1.35, -.15, 0), .45)
    BR = K.empty("br")
    K.prim("cylinder", "b", K.pbr("rkw", (.30, .10, .04), .5, coat=.4), BR, loc=(0, 0, .85), radius=.022, depth=1.3, vertices=16)
    for i in range(26):
        a = 2 * PI * i / 26
        K.tube("b", [(.02 * math.cos(a), .02 * math.sin(a), .28), (.07 * math.cos(a), .05 * math.sin(a), .15), ((.16 + .02 * (i % 2)) * math.cos(a), .09 * math.sin(a), 0)], .012, K.pbr("str", (.92, .66, .22), .8), BR)
    K.prim("torus", "b", K.pbr("um0", (.95, .10, .08), .4), BR, loc=(0, 0, .25), major_radius=.045, minor_radius=.014, major_segments=30)
    b = W.burghi()

    def anim(t, lt, u):
        s = math.sin(lt * 4.2)
        for E, p, q in IT:
            E.location = p + Vector((0, 0, .015 * math.sin(lt * 8 + 9 * q) * (q > .8)))
        for o, p, x in SM:
            g = (lt * .28 + p) % 1
            o.location = (.95 + x + .5 * g, 1.2, 1.2 + 2.6 * g)
            o.scale = (.4 + 1.8 * g,) * 3
        hands(z, HANG, ((.40 + .10 * s, -.42, 1.02, .1, .1), (.12 + .06 * s, -.40, 1.34, .1, .1)), ease(seg(lt, .0, .2)))
        K.face(z, brows=.2, lids=.12, jaw=T.amp(t, "Z"), yaw=.25 - .1 * s, pitch=.06, blink=lt - 1.3)
        S3.wear(z)
        a, c = z.matrix_world @ Vector((.40 + .10 * s, -.45, 1.02)), z.matrix_world @ Vector((.12 + .06 * s, -.42, 1.34))
        d = (c - a).normalized()
        BR.rotation_euler = d.to_track_quat("Z", "Y").to_euler()
        BR.location = a - d * (a.z / max(.2, d.z))
        k = ease(seg(u, .35, .5))
        place(b, 1.05, .35 - .55 * k, lerp(-.75, .0, k), -.25)
        C.act(t, 0, look=(-.3, .3), wide=.9, brow=.5, tilt=.10 * math.sin(lt * 5), arms=(2.3 * k + .5, 2.3 * k + .5), blink=lt - 2.2)
        cam((lerp(-2.2, .5, ease(u)), lerp(-3.8, -5.0, u), lerp(.8, 1.8, u)), (lerp(-.4, .12, u), .4, lerp(1.0, 1.2, u)), 26, roll=lerp(-.08, .06, u))
        return {}
    return anim


def s_kiss(S, T):
    """Seven squares on the wall, seven little suns. He kisses each one good night."""
    K.world((.014, .012, .035), 1)
    K.prim("cube", "w", K.pbr("wll", (.10, .20, .42), .85, bump=.3, bscale=12), None, loc=(0, 1.0, 1.5), scale=(5, .05, 3), size=2)
    for i in range(24):
        r = random.Random(i)
        K.prim("ico_sphere", "w", K.pbr("wst", (.95, .75, .25), .6), None, loc=(-3 + .28 * (i * 7 % 24), .94, .3 + 2.7 * r.random()), scale=(1, .2, 1), subdivisions=2, radius=.030)
    SQ = []
    cs = ((.95, .15, .12), (1, .48, .05), (1, .75, .08), (.20, .62, .30), (.08, .60, .68), (.15, .32, .85), (.55, .22, .72))
    K.tube("w", [(-1.75, .90, 1.98), (-.8, .88, 1.90), (.2, .88, 1.89), (1.0, .88, 1.92), (1.85, .90, 2.0)], .010, K.pbr("rop", (.55, .38, .18), .9))
    for i in range(7):
        x = -1.45 + .48 * i
        E = K.empty("sq", (x, .86, 1.90))
        K.prim("cube", "q", K.pbr("lin", (.92, .90, .86), .8, sss=.2), E, loc=(0, 0, -.27), scale=(.205, .010, .24), bevel=.012, size=2)
        K.prim("cube", "q", K.pbr("sq%d" % i, cs[i], .6), E, loc=(0, -.006, -.07), scale=(.205, .012, .045), bevel=.01, size=2)
        S_ = K.empty("qs", (0, -.02, -.31), E)
        ye = K.pbr("bcp2", (1, .66, .02), .5, coat=.3, emit=(1, .5, .02), es=.35)
        K.prim("cylinder", "q", ye, S_, rot=(PI / 2, 0, 0), radius=.082, depth=.014, vertices=40)
        for k in range(10):
            a = 2 * PI * k / 10
            K.prim("cube", "q", ye, S_, loc=(.120 * math.cos(a), 0, .120 * math.sin(a)), rot=(0, -a, 0), scale=(.022, .006, .009), size=2)
        ZZ = Z5.eyes(S_, .018, .030, -.012, .012)
        for s in (-1, 1):
            K.prim("cube", "q", K.pbr("rkw", (.30, .10, .04), .5), E, loc=(s * .12, -.01, .0), scale=(.014, .018, .045), bevel=.005, size=2)
        SQ.append((E, S_, ZZ, x))
    b = W.burghi()
    ht = K.pbr("hrt", (1, .06, .20), .3, coat=.8, emit=(1, .04, .15), es=.4)
    HR = []
    for i in range(12):
        E = K.empty("ht")
        for s in (-1, 1):
            K.prim("ico_sphere", "h", ht, E, loc=(s * .026, 0, .018), rot=(0, s * .7, 0), scale=(.034, .020, .052), subdivisions=3)
        HR.append((E, i))
    K.light("AREA", (-2.4, -2.6, 2.6), 75, (1, .74, .46), 1., (0, .6, 1.4))
    K.light("AREA", (2.6, -1.4, 2.4), 55, (.35, .55, 1), 1., (0, .4, 1.4))
    d = max(1.5, T.dur - T.w(9))

    def anim(t, lt, u):
        n = min(6.999, 7 * min(1, lt / (d * .82)))
        i = int(n)
        f = n - i
        for j, (E, S_, ZZ, x) in enumerate(SQ):
            k = max(0, 1 - abs(n - j - .55) * 2.2)
            E.rotation_euler = (-.12 * k, .10 * math.sin(lt * 2 + j) + .15 * k * math.sin(lt * 20), 0)
            S_.scale = (1 + .35 * k,) * 3
            Z5.look(ZZ, 0, 0, .018, .09 if n > j + .55 else 9, .2)
        x = lerp(SQ[i][3], SQ[min(6, i + 1)][3], ease(seg(f, .7, 1)))
        p = math.sin(PI * seg(f, .25, .75))
        place(b, x - .05, .30 + .10 * p, .06 + .05 * math.sin(PI * f), .25)
        C.act(t, T.amp(t, "B"), look=(.4, .3), wide=.0, brow=.9, tilt=.12 * math.sin(lt * 5), nod=-.08 - .14 * p, arms=(1.3, 1.3), blink=.08 if p > .4 else 9)
        for E, j in HR:
            k = j % 7
            g = max(0, n - k - .5) * d * .82 / 7
            q = .5 if j >= 7 else 0
            E.location = (SQ[k][3] + .10 * math.sin(g * 5 + j), .62 - .15 * g, 1.75 + .55 * g - q * .2)
            s = min(1, g * 5) * max(0, 1 - g / 1.3)
            E.scale = (max(1e-3, 1.5 * s),) * 3
        cam((lerp(-1.9, .9, ease(u)), lerp(-2.9, -3.3, math.sin(PI * u)), lerp(1.2, 1.7, u)), (lerp(-.75, .45, ease(u)), .4, 1.42), 28, roll=lerp(-.08, .07, u))
        return {}
    return anim
