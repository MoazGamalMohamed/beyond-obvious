"""FILM 6, scene 7: the morning before. A dark room near London, a white screen, and a man who draws the Sun.

Lines: 0 Z in the morning of that day. in England. a man, drawing the Sun | 1 B he looks at it?! | 2 Z no! he draws its picture on a screen. this is how eyes are protected | 3 B clever. what is his name? | 4 Z Richard Carrington. his father wanted him to be a man of religion |
5 B so he became the man of the Sun! | 6 Z he drew its spots every day. then... suddenly!   (two points of white fire open on the paper sun) | 7 Z two white lights! stronger than the Sun itself! | 8 B maybe the screen has a hole | 9 Z that is what he feared. so he ran to look for a witness | 10 B run, man! |
11 Z he came back after a minute. and found the light... going out | 12 B a minute! and they missed the whole film!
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
    from f601_key import desk
    from mathutils import Vector
    from m001_knock import HANG, UP, cam, hands, live
    seg, ease, lerp = K.seg, K.ease, K.lerp
    W.KIND["carr"] = dict(skin=(.84, .54, .42), cloth=(.045, .055, .11), pants=(.24, .20, .16), hair=(.20, .09, .035), w=.90, h=1.08)
    W.KIND["dad"] = dict(skin=(.80, .50, .40), cloth=(.02, .02, .025), pants=(.03, .03, .035), hair=(.50, .49, .48), w=1.10, h=1.02)
    W.KIND["aide"] = dict(skin=(.80, .48, .36), cloth=(.40, .06, .09), pants=(.05, .05, .07), hair=(.03, .02, .02), w=.98, h=1.0)
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
FULL = ("s_run",)
SOURCES = [(0, 2, "NOAA Research"), (4, 4, "NOAA Research"), (7, 7, "National Academies"), (9, 11, "National Academies")]


def shots(T):
    w = T.w
    return [dict(t0=0, f=live(s_dome)), dict(t0=w(1) - .3, f=live(s_mask)), dict(t0=w(2) - .3, f=live(s_screen)), dict(t0=w(3) - .3, f=live(s_rabbit)), dict(t0=w(4) - .3, f=live(s_frames)), dict(t0=w(5) - .3, f=live(s_balloon)),
            dict(t0=w(6) - .3, f=live(s_spots)), dict(t0=T.we(6) + .2, f=live(s_open)), dict(t0=w(7) - .3, f=live(s_two)), dict(t0=w(8) - .3, f=live(s_hole)), dict(t0=w(9) - .3, f=live(s_run)), dict(t0=w(10) - .3, f=live(s_go)),
            dict(t0=w(11) - .3, f=live(s_back)), dict(t0=w(12) - .3, f=live(s_film))]


def carr(kind="carr", loc=(0, 0, 0), rot=0., s=1., hat=False):
    """A gentleman: tail coat, cravat, whiskers."""
    F = W.Folk(kind, loc, rot, s)
    w = F.w
    wh, ha = K.pbr("lin", (.92, .90, .86), .8, sss=.2), K.pbr("fh" + kind, (.2, .09, .035), .6)
    for o in F.B.children:                                                               # no braces, no buckle on a gentleman
        if o.name.startswith(("f6", "f7", "f5")):
            o.hide_render = True
    K.prim("ico_sphere", "sh", wh, F.B, loc=(0, -.155 * w, .70 * F.h), scale=(.095, .075, .16), subdivisions=5)
    if kind != "dad":                                                                    # a parting, combed this morning
        K.prim("ico_sphere", "hr", ha, F.H, loc=(.02, .03, .335), rot=(0, .12, 0), scale=(.222, .195, .135), subdivisions=5)
        K.prim("ico_sphere", "hr", ha, F.H, loc=(.10, -.12, .385), rot=(0, .25, .5), scale=(.115, .075, .055), subdivisions=4)
    for q in (-1, 1):
        K.prim("ico_sphere", "ct", K.pbr("crv", (.55, .04, .06) if kind == "carr" else (.02, .02, .03), .5, coat=.3), F.B, loc=(q * .050, -.225, .845 * F.h), scale=(.052, .026, .034), subdivisions=4)
        K.tube("ta", [(q * .13, .17, .50), (q * .15, .24, .32), (q * .13, .22, .13)], .085, F.cl, F.B, taper=(1.1, 1, .35))
        for k in range(4):
            K.prim("ico_sphere", "wk", ha, F.H, loc=(q * (.215 - .012 * k), -.045 - .025 * k, .20 - .055 * k), subdivisions=3, radius=.050)
        for k in range(3):
            K.prim("uv_sphere", "bt", K.pbr("gol", (1, .66, .22), .22, 1.), F.B, loc=(q * .115 * w, -.235 * w, (.52 + .075 * k) * F.h), scale=(.016,) * 3, segments=14, ring_count=10)
    if hat:
        bk = K.pbr("tph", (.012, .012, .016), .35, coat=.4)
        V.lathe("tp", [(.235, 0), (.215, .10), (.225, .33), (.215, .345), (0, .35)], bk, F.H, n=56).location = (0, .02, .37)
        V.lathe("tp", [(.22, .01), (.34, .03), (.345, .04), (.22, .03)], bk, F.H, n=56).location = (0, .01, .365)
        K.prim("torus", "tp", K.pbr("tpr", (.45, .03, .05), .5), F.H, loc=(0, .02, .40), scale=(1, 1, 2.2), major_radius=.228, minor_radius=.010, major_segments=60)
    return F


def day(tgt=(0, 0, 1)):
    """An English morning: milk-blue, soft, a little mist on the hills."""
    K.world((.30, .52, .80), .85)
    K.light("SUN", (-6, -8, 9), 3.0, (1, .84, .62), .08, tgt)
    K.light("AREA", (4, -5, 4), 90, (.65, .80, 1), 3., tgt)
    r = random.Random(3)
    cl = K.pbr("clw", (.96, .95, .97), 1., sss=.4, emit=(1, .9, .85), es=.10)
    O = []
    for i in range(9):
        E = K.empty("cw", (r.uniform(-17, 17), r.uniform(20, 32), r.uniform(5.5, 12)))
        for k in range(6):
            K.prim("ico_sphere", "cl", cl, E, loc=((k - 2.5) * .85, r.uniform(-.3, .3), r.uniform(-.1, .35)), scale=(1, .8, .72), subdivisions=4, radius=r.uniform(.6, 1.05) * (1 - .12 * abs(k - 2.5)))
        O.append((E, E.location.x, r.uniform(.12, .3)))

    def f(t):
        for E, x, v in O:
            E.location.x = x + v * t
    return f


def meadow(seed=1., flat=6., size=(60, 56)):
    """Green hills with buttercups and hedges. Returns h."""
    g = K.pbr("gra", (.13, .34, .05), .9, bump=.7, bscale=10, col2=(.26, .44, .08), cscale=.5, sss=.05)

    def h(x, y):
        d = math.hypot(x, y - 1)
        k = K.ease(K.seg(d, flat, flat + 9))
        return k * (1.0 + 2.1 * K.fbm(x * .07 + seed, y * .07, 0, 4)) + .02 * math.sin(x * 3) * math.sin(y * 2.6)
    K.terrain("md", g, size, 170, h)
    r = random.Random(int(seed * 7))
    ye, wh, st = K.pbr("bcp", (1, .72, .02), .5, coat=.4), K.pbr("dsy", (.95, .95, .92), .6), K.pbr("stk", (.10, .30, .05), .8)
    for i in range(120):
        x, y = r.uniform(-7, 7), r.uniform(-3.2, 9)
        if abs(x) < 1.6 and y < 1.2:
            continue
        z, c = h(x, y), r.uniform(.10, .22)
        K.prim("cylinder", "s", st, None, loc=(x, y, z + c / 2), radius=.006, depth=c, vertices=6)
        K.prim("ico_sphere", "s", ye if i % 3 else wh, None, loc=(x, y, z + c), scale=(1, 1, .55), subdivisions=2, radius=.035)
    hd = K.pbr("hdg", (.05, .17, .04), .95, bump=1., bscale=9, col2=(.09, .26, .05), cscale=2)
    for i in range(26):
        x, y = -13 + 1.05 * i, 9.5 + 1.2 * math.sin(i * .4)
        K.prim("ico_sphere", "hg", hd, None, loc=(x, y, h(x, y) + .22), scale=(1.1, .7, .8), subdivisions=3, radius=.62)
    for i in range(9):
        x, y = r.uniform(-15, 15), r.uniform(13, 24)
        K.prim("cylinder", "tr", K.pbr("trk", (.14, .07, .04), .9), None, loc=(x, y, h(x, y) + .6), radius=.16, depth=1.6, vertices=14)
        for k in range(5):
            K.prim("ico_sphere", "tr", hd, None, loc=(x + r.uniform(-.7, .7), y + r.uniform(-.4, .4), h(x, y) + 1.9 + r.uniform(-.3, .7)), subdivisions=4, radius=r.uniform(.6, .95))
    return h


def observatory(loc=(0, 0, 0), s=1.):
    """A small brick drum with a copper dome and a telescope that looks out. Returns (E, dome, door)."""
    E = K.empty("ob", loc)
    E.scale = (s,) * 3
    br, cp = K.pbr("obk", (.48, .16, .09), .85, bump=.5, bscale=16, col2=(.36, .11, .07), cscale=5), K.pbr("ocp", (.13, .50, .42), .38, .5, coat=.3, bump=.2, bscale=6)
    wh, go = K.pbr("hst", (.62, .50, .34), .8, bump=.3, bscale=9), K.pbr("gol", (1, .66, .22), .22, 1.)
    V.lathe("o0", [(1.32, -.4), (1.32, 0), (1.25, .06), (1.22, 1.85), (1.34, 1.90), (1.34, 2.02), (0, 2.02)], br, E, n=80)
    K.prim("torus", "o1", wh, E, loc=(0, 0, 1.95), major_radius=1.33, minor_radius=.07, major_segments=90)
    D = K.empty("od", (0, 0, 2.02), E)
    n, m = 96, 26
    v = [(1.24 * math.cos(PI / 2 * j / m) * math.sin(2 * PI * i / n), -1.24 * math.cos(PI / 2 * j / m) * math.cos(2 * PI * i / n), 1.24 * math.sin(PI / 2 * j / m)) for j in range(m + 1) for i in range(n)]
    f = [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for j in range(m) for i in range(n) if not (abs((i + n / 2 + .5) % n - n / 2) * 2 * PI / n * math.cos(PI / 2 * j / m) < .20 and j < 23)]
    o = K.mesh("o2", v, f, cp, D)
    o.modifiers.new("t", "SOLIDIFY").thickness = .04
    for q in (-1, 1):
        K.tube("o3", [(q * .24, -1.26 * math.cos(a), 1.26 * math.sin(a)) for a in (i * 1.42 / 12 for i in range(13))], .030, go, D)
    for i in range(8):
        a = PI / 4 * (i + .5)
        K.tube("o4", [(1.255 * math.cos(b) * math.sin(a), -1.255 * math.cos(b) * math.cos(a), 1.255 * math.sin(b)) for b in (k * PI / 2 / 10 for k in range(11))], .014, cp, D)
    TB = K.empty("tb", (0, 0, .35), D)
    TB.rotation_euler.x = -.85
    K.prim("cylinder", "o5", go, TB, loc=(0, -.75, 0), rot=(PI / 2, 0, 0), radius=.13, depth=1.6, vertices=40, bevel=.02)
    K.prim("cylinder", "o5", go, TB, loc=(0, -1.50, 0), rot=(PI / 2, 0, 0), radius=.17, depth=.22, vertices=40, bevel=.02)
    K.prim("cylinder", "o6", K.pbr("lns", (.35, .60, 1), .02, coat=1., emit=(.3, .6, 1), es=.3), TB, loc=(0, -1.615, 0), rot=(PI / 2, 0, 0), radius=.14, depth=.01, vertices=40)
    DR = K.empty("dr", (.95 - .33, -.93, 0), E)                                           # the door, on the right
    P = K.empty("dp", (.78, -.95, 0), E)
    P.rotation_euler.z = .69
    K.prim("cube", "o7", K.pbr("5h", (.004, .003, .006), .9), P, loc=(0, .0, .78), scale=(.36, .03, .76), size=2)
    for x in (-.39, .39):
        K.prim("cube", "o7", wh, P, loc=(x, -.02, .80), scale=(.05, .06, .80), bevel=.01, size=2)
    K.prim("cube", "o7", wh, P, loc=(0, -.02, 1.62), scale=(.46, .07, .06), bevel=.01, size=2)
    H = K.empty("dh", (-.35, -.03, 0), P)
    K.prim("cube", "o8", K.pbr("dgr", (.05, .22, .14), .45, coat=.6), H, loc=(.35, -.02, .78), scale=(.35, .025, .76), bevel=.01, size=2)
    K.prim("uv_sphere", "o8", go, H, loc=(.62, -.07, .76), scale=(.035,) * 3)
    return E, D, H


SPOTS = [(-.22, .16, .050), (-.16, .20, .034), (-.10, .14, .026), (.26, -.12, .038), (.31, -.08, .022), (.05, .38, .020), (-.38, -.22, .024)]


def paperdisc(par, r=.34, es=1.):
    """The Sun on paper: warm disc, darker at the rim, spots with a grey fringe. Lies in the xz plane, faces -y. Returns (E, [spot empties], materials)."""
    E = K.empty("pd", (0, 0, 0), par)
    M = []
    for i in range(7):                                                                  # limb darkening, ring by ring
        c = mix3((1, .80, .42), (1, .42, .08), (i / 6) ** 2.2)
        m = K.pbr("pd%d" % i, c, .8, emit=c, es=1.05 * es)
        M.append(m)
        K.prim("cylinder", "p", m, E, loc=(0, -.0015 * (6 - i), 0), rot=(PI / 2, 0, 0), radius=r * math.sqrt((i + 1) / 7), depth=.002, vertices=90)
    pe, um = K.pbr("spp", (.55, .20, .05), .9, emit=(.55, .16, .02), es=.6 * es), K.pbr("spu", (.02, .008, .004), .9)
    S_ = []
    for x, z, q in SPOTS:
        s = K.empty("sp", (x * r / .5, -.014, z * r / .5), E)
        rr = random.Random(int(x * 100) + 50)
        for k, (mm, f) in enumerate(((pe, 1.7), (um, 1.0))):
            n = 26
            P = [(q * r / .5 * f * (1 + .22 * math.sin(3 * a + x * 9) + .10 * math.sin(7 * a)) * math.cos(a), -.001 * k, q * r / .5 * f * (1 + .22 * math.sin(3 * a + x * 9) + .1 * math.sin(7 * a)) * math.sin(a)) for a in (2 * PI * i / n for i in range(n))]
            K.mesh("sq", P, [tuple(range(n))], mm, s, smooth=False)
        S_.append(s)
    return E, S_, M


def mix3(a, b, k):
    return tuple(p * (1 - k) + q * k for p, q in zip(a, b))


def flares(par, r=.34):
    """The two beads of white fire. f(t, k): k = strength."""
    m = K.pbr("wfl", (1, 1, 1), .4, emit=(.92, .96, 1), es=9.)
    O = []
    for x, z, a in ((-.225, .235, .5), (-.105, .085, .35)):
        E = K.empty("fw", (x * r / .5, -.026, z * r / .5), par)
        E.rotation_euler.y = -a
        P = [(-.075, 0, -.03), (-.03, 0, .022), (.03, 0, .028), (.075, 0, -.012)]
        K.tube("w", [tuple(c * r / .34 for c in p) for p in P], .020 * r / .34, m, E, taper=(.25, 1, 1, .25))
        ry = [K.prim("cube", "ry", m, E, rot=(0, PI * i / 4, 0), scale=(.0022, .0010, .20 * r / .34), size=2) for i in range(4)]
        O.append((E, ry))

    def f(t, k):
        for i, (E, ry) in enumerate(O):
            E.scale = (max(1e-4, k * (1 + .10 * math.sin(t * 27 + i * 2))),) * 3
            for j, o in enumerate(ry):
                o.scale = (.0022, .001, .20 * r / .34 * (.5 + .5 * math.sin(t * 9 + j * 2 + i) ** 2))
    return f


def room(warm=1.):
    """Inside the dome: dark planks, one shaft of sun, brass, the white screen. Returns (easel empty, tube empty, light)."""
    K.world((.010, .009, .022), 1)
    cp = K.pbr("rcp", (.05, .10, .13), .6, .3, bump=.4, bscale=5)
    n, m = 60, 16
    v = [(3.0 * math.cos(PI / 2 * j / m) * math.cos(PI * i / n), .2 + 2.6 * math.cos(PI / 2 * j / m) * math.sin(PI * i / n), 1.5 + 2.4 * math.sin(PI / 2 * j / m)) for j in range(m + 1) for i in range(n + 1)]
    K.mesh("rd", v, [(j * (n + 1) + i, j * (n + 1) + i + 1, (j + 1) * (n + 1) + i + 1, (j + 1) * (n + 1) + i) for j in range(m) for i in range(n)], cp)
    for i in range(9):
        a = PI * (i + .5) / 9
        K.tube("rb", [(2.96 * math.cos(b) * math.cos(a), .2 + 2.56 * math.cos(b) * math.sin(a), 1.5 + 2.36 * math.sin(b)) for b in (k * PI / 2 / 8 for k in range(9))], .035, K.pbr("gol2", (.55, .30, .10), .3, 1.))
    bk = K.pbr("rbk", (.20, .065, .045), .9, bump=.6, bscale=14)
    pr = [(2.95, 0), (2.95, 1.5), (3.05, 1.55), (3.05, 1.62), (2.92, 1.62)]                # the back half of a round wall
    v = [(r_ * math.cos(PI * i / 60), .2 + .87 * r_ * math.sin(PI * i / 60), z) for r_, z in pr for i in range(61)]
    K.mesh("rw", v, [(j * 61 + i, j * 61 + i + 1, (j + 1) * 61 + i + 1, (j + 1) * 61 + i) for j in range(4) for i in range(60)], bk)
    fl = K.pbr("flw", (.20, .08, .04), .5, coat=.3, bump=.5, bscale=6)
    for i in range(16):
        K.prim("cube", "fl", fl, None, loc=(-3 + .4 * i, 0, -.03), scale=(.195, 3.4, .03), bevel=.006, size=2)
    K.light("AREA", (-2.2, -2.6, 2.6), 125 * warm, (1, .72, .42), 1.1, (0, .3, 1))
    K.light("AREA", (2.6, 1.2, 2.4), 110 * warm, (.25, .45, 1), 1.2, (0, .3, 1))


def scope(a, b, r=.085):
    """A brass telescope whose eye end is at a and points on to b."""
    a, b = Vector(a), Vector(b)
    E = K.empty("tl", a)
    E.rotation_euler = (b - a).to_track_quat("Z", "Y").to_euler()
    go, bk = K.pbr("gol", (1, .66, .22), .22, 1.), K.pbr("trb", (.05, .055, .07), .25, .8, coat=.6)
    V.lathe("t", [(0, 0), (.03, 0), (.035, .10), (.055, .11), (.055, .30), (r, .34), (r, 1.35), (r * 1.35, 1.40), (r * 1.35, 1.62), (0, 1.62)], go, E, n=50)
    for z in (.62, 1.05):
        K.prim("torus", "t", bk, E, loc=(0, 0, z), scale=(1, 1, 1.6), major_radius=r, minor_radius=.014, major_segments=50)
    return E


def beam(a, b, ra, rb, col=(1, .78, .42), es=.16, al=.10):
    """A visible cone of light from a (thin) to b (wide)."""
    a, b = Vector(a), Vector(b)
    E = K.empty("bm", a)
    E.rotation_euler = (b - a).to_track_quat("Z", "Y").to_euler()
    m = K.pbr("bmm", col, 1., emit=col, es=es, alpha=al)
    o = V.lathe("b", [(ra, 0), (rb, (b - a).length)], m, E, n=60)
    o.visible_shadow = False
    r = random.Random(3)
    d = K.pbr("dus", (1, .8, .5), .5, emit=(1, .75, .4), es=2.)
    D = [(K.prim("ico_sphere", "du", d, None, subdivisions=1, radius=.0045), r.random(), r.uniform(0, 6.28), r.random()) for _ in range(40)]

    def f(t):
        for o_, q, an, p in D:
            z = (q + .03 * t) % 1
            c = a.lerp(b, z)
            rr = lerp(ra, rb, z) * math.sqrt(p) * .9
            o_.location = c + Vector((rr * math.cos(an + .4 * t), .02 * math.sin(t + an), rr * math.sin(an + .4 * t)))
    return f


def easel(loc=(0, 0, 0), r=.34, h=1.25, lean=0.):
    """The white screen on three legs with the Sun on it. Returns (E, disc, spots, mats)."""
    E = K.empty("es", loc)
    wd = K.pbr("rkw", (.30, .10, .04), .5, coat=.4, bump=.4, bscale=8)
    for x0, x1, y in ((-.30, -.45, -.02), (.30, .45, -.02), (0, 0, .55)):
        K.tube("e", [(x0 * .8, .03, h + .3), (x1, y, 0)], .024, wd, E)
    B = K.empty("eb", (0, 0, h), E)
    B.rotation_euler.x = -lean
    K.prim("cube", "e", K.pbr("lin", (.92, .90, .86), .8, sss=.2), B, scale=(r * 1.28, .012, r * 1.28), bevel=.006, size=2)
    for q in (-1, 1):
        K.prim("cube", "e", wd, B, loc=(0, .0, q * r * 1.30), scale=(r * 1.36, .022, .028), bevel=.008, size=2)
        K.prim("cube", "e", wd, B, loc=(q * r * 1.30, 0, 0), scale=(.028, .022, r * 1.36), bevel=.008, size=2)
    P, S_, M = paperdisc(B, r)
    P.location.y = -.016
    return E, P, S_, M


def s_dome(S, T):
    """A green hill, larks, hedges. The copper dome turns with a groan and opens an eye to the Sun."""
    f = day((0, 0, 1.4))
    h = meadow(1., 6.)
    E, D, H = observatory((.25, 1.2, 0), 1.)
    BB = [W.bird((-1.9 + .8 * i, -.7 + .3 * i, .0), 1.0, c, i + 20) for i, c in enumerate(((.55, .32, .12), (.20, .45, .85)))]
    SN = K.prim("ico_sphere", "su", K.pbr("sun7", (1, .85, .5), .5, emit=(1, .78, .35), es=7.), None, loc=(-6.0, 26, 14.2), subdivisions=5, radius=1.3)

    def anim(t, lt, u):
        f(t)
        D.rotation_euler.z = lerp(1.9, -.30, ease(seg(lt, .2, max(1.6, T.we(0) - .8))))
        H.rotation_euler.z = -1.2 * ease(seg(lt, 1.2, 2.0))
        for i, (B, g) in enumerate(BB):
            g(lt + i, 1 if (lt * 1.5 + i) % 2 < 1 else 0, .8, (.3, .3), lt - .7 - i * .4)
        q = ease(u)
        cam((lerp(-3.4, 1.0, q), lerp(-3.6, -5.8, q), lerp(.55, 1.9, q)), (lerp(-.3, .15, q), 1.2, lerp(1.5, 1.75, q)), lerp(26, 25, u), roll=lerp(-.08, .04, u))
        return {}
    return anim


def s_mask(S, T):
    """Before he even thinks of it he puts on a welder's mask, an umbrella and a mitten."""
    f = day((0, 0, 1.3))
    meadow(2., 7.)
    b = W.burghi()
    MK = K.empty("mk", (0, -.02, .30), bpy.data.objects["b_head"])
    ir, go = K.pbr("msk", (.09, .10, .12), .35, .6, coat=.4), K.pbr("gol", (1, .66, .22), .22, 1.)
    n, m = 40, 14
    v = [(.36 * math.sin(a) * (1 - .12 * (j / m) ** 2), -.36 * math.cos(a) * (1 - .10 * (j / m) ** 2), .06 - .52 * j / m) for j in range(m + 1) for a in (lerp(-1.45, 1.45, i / n) for i in range(n + 1))]
    o = K.mesh("k", v, [(j * (n + 1) + i, j * (n + 1) + i + 1, (j + 1) * (n + 1) + i + 1, (j + 1) * (n + 1) + i) for j in range(m) for i in range(n)], ir, MK)
    o.modifiers.new("t", "SOLIDIFY").thickness = .02
    K.prim("cube", "k", K.pbr("mgw", (.01, .10, .06), .05, coat=1., emit=(.02, .5, .2), es=.35), MK, loc=(0, -.375, -.18), scale=(.17, .015, .075), bevel=.012, size=2)
    for x, z, a, c in ((0, -.09, .20, .014), (0, -.27, .20, .014), (-.19, -.18, .014, .10), (.19, -.18, .014, .10)):
        K.prim("cube", "k", go, MK, loc=(x, -.38, z), scale=(a, .014, c), bevel=.005, size=2)
    d = .55

    def anim(t, lt, u):
        f(t)
        k = ease(seg(lt, d, d + .18))
        j = math.exp(-7 * max(0, lt - d - .15)) * math.sin(max(0, lt - d - .15) * 40) * (lt > d + .15)
        MK.rotation_euler.x = lerp(-1.75, 0, k) - .12 * j
        place(b, 0, 0, .02 * abs(j), 0)
        C.act(t, T.amp(t, "B"), look=(-.3, .7), wide=1, brow=-.9, nod=-.06 + .10 * abs(j), arms=(2.3 - .3 * k, 1.0 + 1.2 * k), tilt=.05 * math.sin(lt * 5), blink=9)
        cam((lerp(-1.0, .4, ease(u)), lerp(-1.7, -2.4, u), lerp(1.0, 1.32, u)), (0, 0, lerp(1.35, 1.30, u)), 28, roll=lerp(-.12, .07, u))
        return {}
    return anim


def s_screen(S, T):
    """The dark room: a shaft of light comes out of the telescope and paints the Sun on paper. He draws around its spots."""
    room(1.1)
    E, P, S_, M = easel((-.55, .55, 0), .40, 1.22)
    TS = scope((.72, -.25, 1.72), (1.9, -.7, 3.1))
    TS.location = (.55, -.12, 1.55)
    f = beam((.55, -.12, 1.55), (-.55, .52, 1.22), .012, .38)
    L = K.light("SPOT", (.62, -.45, 1.62), 26, (1, .76, .40), .05, (-.55, .55, 1.22), angle=44)
    F = carr("carr", (-1.28, .30, 0), .85, 1.12)
    PN = K.prim("cylinder", "pn", K.pbr("pcl", (1, .55, .03), .35, coat=.5), None, radius=.010, depth=.17, vertices=8)
    z = W.ziad((1.25, .55, 0), -.55)

    def anim(t, lt, u):
        f(t)
        a = lt * 3.1
        tip = Vector((-.72 + .05 * math.cos(a), .50, 1.36 + .045 * math.sin(a)))
        hd = tip + Vector((-.08, -.10, .02))
        F.pose(t, look=(.75, -.1), wide=.1, brow=.1, yaw=.35, nod=.02, a=F.R.matrix_world.inverted() @ hd, b=(-.34, -.30, .80), blink=lt - 1.1)
        PN.location, PN.rotation_euler = (tip + hd) / 2, (hd - tip).to_track_quat("Z", "Y").to_euler()
        hands(z, HANG, ((.36, -.36, 1.12, -.2, .8), (-.42, -.40, 1.28 + .03 * math.sin(lt * 5), .4, .8)), ease(seg(lt, .1, .5)))
        K.face(z, brows=.4, lids=.05, jaw=T.amp(t, "Z"), yaw=lerp(-.35, -.1, ease(seg(lt, 1.2, 1.6))), pitch=.03, blink=lt - .7)
        S3.wear(z)
        cam((lerp(1.6, -.15, ease(u)), lerp(-2.5, -3.2, u), lerp(1.0, 1.45, u)), (lerp(-.35, .0, u), .2, lerp(1.25, 1.30, u)), 27, roll=lerp(.10, -.05, u))
        return {}
    return anim


def s_rabbit(S, T):
    """A robot in front of a projector does what everybody does in front of a projector: a rabbit."""
    room(.8)
    E, P, S_, M = easel((.45, .60, -.05), .62, 1.42)
    f = beam((-.35, -2.0, 1.75), (.45, .56, 1.38), .02, .60, es=.10, al=.06)
    sh = K.pbr("shw", (.10, .035, .012), 1.)
    R = K.empty("rb", (.45, .565, 1.25))

    def blob(x, z, a, c, rot=0, par=R):
        return K.prim("cylinder", "s", sh, par, loc=(x, 0, z), rot=(PI / 2, 0, 0) if not rot else (PI / 2, rot, 0), scale=(a, c, 1), radius=1, depth=.004, vertices=50)
    blob(0, 0, .17, .13)
    blob(-.10, -.20, .15, .17)
    EA = []
    for q in (-1, 1):
        e = K.empty("ea", (.02 + q * .05, 0, .10), R)
        blob(0, .15, .042, .16, 0, e)
        EA.append((q, e))
    NS = blob(.17, -.02, .045, .035)
    HO = K.prim("cylinder", "s", M[2], R, loc=(.07, -.004, .03), rot=(PI / 2, 0, 0), radius=.018, depth=.004, vertices=24)
    b = W.burghi()

    def anim(t, lt, u):
        f(t)
        for q, e in EA:
            e.rotation_euler.y = q * .16 + .22 * math.sin(lt * 9 + q)
        R.location.z = 1.28 + .035 * abs(math.sin(lt * 7))
        NS.scale.y = .035 * (1 + .4 * math.sin(lt * 17))
        place(b, -.72, -.15, 0, .55)
        C.act(t, T.amp(t, "B"), look=(.8 if (lt % 1.8) < 1.1 else -.1, .2), wide=.3, brow=.8, tilt=.10 * math.sin(lt * 3), arms=(1.95 + .1 * math.sin(lt * 9), 2.2), blink=lt - .9)
        cam((lerp(-1.3, .25, ease(u)), lerp(-2.9, -3.1, u), lerp(1.7, 1.35, u)), (-.05, .1, lerp(1.32, 1.28, u)), 28, roll=lerp(-.08, .07, u))
        return {}
    return anim


def frame(par, w=.62, h=.82):
    go = K.pbr("gol", (1, .66, .22), .22, 1.)
    for x, z, a, c in ((0, h, w + .09, .09), (0, -h, w + .09, .09), (-w, 0, .09, h), (w, 0, .09, h)):
        K.prim("cube", "g", go, par, loc=(x, 0, z), scale=(a, .07, c), bevel=.03, size=2)
    for x in (-w, w):
        for z in (-h, h):
            K.prim("ico_sphere", "g", go, par, loc=(x, -.05, z), scale=(1, .5, 1), subdivisions=4, radius=.13)
    for i in range(9):
        for z in (-h, h):
            K.prim("uv_sphere", "g", go, par, loc=((i - 4) * w / 4.6, -.07, z), scale=(.035, .025, .035), segments=16, ring_count=10)


def s_frames(S, T):
    """Two living portraits. The father points at a church, the son leans out of his frame, a small sun in his hands."""
    K.world((.02, .012, .02), 1)
    wp = K.pbr("wpp", (.16, .035, .055), .85, bump=.3, bscale=6)
    K.prim("cube", "wl", wp, None, loc=(0, 1.35, 1.6), scale=(5, .05, 3), size=2)
    dm = K.pbr("wpd", (.42, .20, .08), .5, .6)
    for i in range(13):
        for j in range(6):
            K.prim("cube", "wd", dm, None, loc=(-3 + .5 * i + (.25 if j % 2 else 0), 1.295, .3 + .5 * j), rot=(0, PI / 4, 0), scale=(.045, .006, .045), size=2)
    E1, E2 = K.empty("f1", (-1.0, 1.0, 1.35)), K.empty("f2", (1.0, 1.0, 1.35))
    for E, c in ((E1, (.05, .09, .14)), (E2, (.10, .22, .38))):
        frame(E)
        K.prim("cube", "bk", K.pbr("bk%.2f" % c[0], c, .9), E, loc=(0, .30, 0), scale=(.62, .02, .82), size=2)
    D, F = carr("dad", (-1.0, 1.02, .52), .12, .98), carr("carr", (1.0, 1.0, .50), -.10, .98)
    ch = K.empty("ch", (-.38, -.42, 1.02), D.B)                                            # a model church in his hand
    st, rf = K.pbr("chs", (.72, .66, .55), .8, bump=.3, bscale=14), K.pbr("chr", (.22, .07, .05), .7)
    K.prim("cube", "c", st, ch, loc=(.05, 0, .08), scale=(.10, .055, .08), size=2)
    K.prim("cylinder", "c", rf, ch, loc=(.05, 0, .165), rot=(0, PI / 2, 0), scale=(1, 1.15, 1), radius=.065, depth=.21, vertices=3)
    K.prim("cube", "c", st, ch, loc=(-.08, 0, .13), scale=(.045, .045, .13), size=2)
    K.prim("cone", "c", rf, ch, loc=(-.08, 0, .34), rot=(0, 0, PI / 4), radius1=.068, radius2=.002, depth=.17, vertices=4)
    SN = K.empty("sn", (0, 0, 0), F.B)
    m = K.pbr("sn7", (1, .62, .10), .6, emit=(1, .42, .05), es=1.3)
    K.prim("ico_sphere", "s", m, SN, subdivisions=5, radius=.15)
    RY = [K.prim("cone", "s", m, SN, radius1=.032, radius2=.002, depth=.09, vertices=16) for _ in range(12)]
    e = Z5.eyes(SN, .035, .042, -.125, .03)
    L = K.light("POINT", (1, .3, 1.5), 7, (1, .55, .15), .12)
    K.light("AREA", (-1.8, -2.6, 3.0), 120, (1, .80, .58), 1.1, (0, 1, 1.3))
    K.light("AREA", (2.8, -1.6, 1.0), 40, (.4, .6, 1), 1.2, (0, 1, 1.3))
    p = T.w(4, 2) - T.w(4) + .3 if len(T.lines[4]["words"]) > 3 else 1.4

    def anim(t, lt, u):
        k = ease(seg(lt, p - .2, p + .3))
        D.pose(t, look=(.9, .1), wide=.0, brow=-.8, yaw=.35 * k, a=(.42, -.38, lerp(.9, 1.22 + .05 * math.sin(lt * 9), k)), b=(-.36, -.38, 1.0), talk=k * abs(math.sin(lt * 9)), blink=lt - 1.2)
        F.R.location.y = lerp(1.0, .72, k)
        sz = .74 + .03 * math.sin(lt * 4)
        F.pose(t, look=(-.5 * k * (math.sin(lt * 2) > 0), -.5), wide=.3, brow=.7, tilt=.12 * math.sin(lt * 2), lean=.10 * k, a=(.20, -.44, sz), b=(-.20, -.44, sz), blink=lt - .8)
        SN.location, SN.rotation_euler.y = (0, -.48, sz + .15), .1 * math.sin(lt * 3)
        for i, o in enumerate(RY):
            a = PI * i / 6 + lt
            o.location, o.rotation_euler = (.215 * math.sin(a), 0, .215 * math.cos(a)), (0, a, 0)
        Z5.look(e, .4 * math.sin(lt * 3), .2, .035, lt - 1.0, .2)
        cam((lerp(-1.3, .8, ease(u)), lerp(-2.0, -2.5, u), lerp(1.5, 1.42, u)), (lerp(-.75, .35, ease(u)), .9, 1.36), 27, roll=lerp(-.07, .06, u))
        return {}
    return anim


def s_balloon(S, T):
    """The Sun is a balloon; the man of the Sun hangs on the string over the hills and waves his hat. Burghi drives below."""
    f = day((0, 0, 2))
    h = meadow(4., 5.)
    SN = K.empty("sn")
    m = K.pbr("sn8", (1, .60, .08), .45, coat=.6, emit=(1, .40, .03), es=.55)
    K.prim("ico_sphere", "s", m, SN, subdivisions=6, radius=.72)
    RY = [K.prim("cone", "s", m, SN, radius1=.13, radius2=.005, depth=.34, vertices=24) for _ in range(14)]
    e = Z5.eyes(SN, .13, .17, -.60, .12)
    mo = K.tube("m", [(-.20, 0, .05), (-.10, -.03, -.05), (0, -.04, -.08), (.10, -.03, -.05), (.20, 0, .05)], .026, K.pbr("smo", (.25, .03, .01), .5), SN)
    mo.location = (0, -.68, -.16)
    F = carr("carr", (0, 0, 0), .1, .95)
    ro = K.tube("st", [(0, 0, 0), (0, 0, 1)], .010, K.pbr("whs", (.95, .92, .85), .4))
    b = W.burghi()

    def anim(t, lt, u):
        f(t)
        x, z = .35 * math.sin(lt * 1.3) + .15, 3.15 + .12 * math.sin(lt * 2.1) + .5 * u
        SN.location, SN.rotation_euler.y = (x, .8, z), .06 * math.sin(lt * 2)
        for i, o in enumerate(RY):
            a = 2 * PI * i / 14 + .5 * lt
            o.location, o.rotation_euler = (.88 * math.sin(a), 0, .88 * math.cos(a)), (0, a, 0)
        Z5.look(e, .2 * math.sin(lt * 2), -.6, .13, lt - .9, .1)
        sw = .22 * math.sin(lt * 1.3 - .7)
        top, hd = Vector((x, .8, z - .74)), Vector((x - .35 * math.sin(sw) + .25, .75, z - 1.32))
        F.R.location, F.R.rotation_euler = (hd.x - .22, .82, z - 1.32 - 1.25), (0, sw, .1)
        F.pose(t, look=(0, -.3), wide=.6, brow=.9, a=F.R.matrix_basis.inverted() @ hd, b=(-.50, -.15, 1.15 + .12 * math.sin(lt * 8)), talk=.6, blink=lt - 1.1)
        ro.location, ro.scale = hd, (1, 1, (top - hd).length)
        ro.rotation_euler = (top - hd).to_track_quat("Z", "Y").to_euler()
        place(b, -.95, -.35, .02 * abs(math.sin(lt * 9)), .45)
        C.act(t, T.amp(t, "B"), look=(.7, .9), wide=.5, brow=.8, nod=-.28, tilt=.08, arms=(1.0, 2.5), blink=lt - .8)
        cam((lerp(-1.7, .6, ease(u)), lerp(-4.2, -5.2, u), lerp(.6, 1.1, u)), (lerp(-.35, -.15, u), .3, lerp(1.75, 2.15, u)), 26, roll=lerp(-.09, .06, u))
        return {}
    return anim


def s_spots(S, T):
    """Day after day after day: sheet over sheet, the spots wander across the Sun. Then the pencil stops."""
    K.world((.014, .010, .02), 1)
    D = desk((0, .1, .80), 1.4, .75)
    pp = K.pbr("lin", (.92, .90, .86), .8, sss=.2)
    SH = []
    for i in range(7):
        E = K.empty("sh")
        K.prim("cube", "s", pp, E, scale=(.40, .40, .0015), size=2)
        P, S_, M = paperdisc(E, .34, .42)
        P.rotation_euler.x = -PI / 2
        P.location.z = .003
        for (x, z, q), s in zip(SPOTS, S_):
            a = math.asin(max(-.98, min(.98, x / .46))) + .20 * (i - 6)
            if abs(a) > 1.35:
                s.scale = (1e-4,) * 3
            else:
                s.location.x, s.scale.x = .46 * math.sin(a) * .34 / .5, max(.12, math.cos(a))
        SH.append((E, i, S_))
    F = K.empty("hnd")
    sk = K.pbr("fscarr", (.84, .54, .42), .5, sss=.25, coat=.1)
    K.prim("ico_sphere", "h", sk, F, scale=(.085, .10, .06), subdivisions=5)
    for k in range(4):
        K.tube("h", [((k - 1.5) * .038, .06, .01), ((k - 1.5) * .040, .13, .025 - .01 * k), ((k - 1.5) * .030, .165, -.02)], .025, sk, F, taper=(1, 1, .8))
    K.tube("h", [(0, -.05, 0), (.03, -.25, .02), (.06, -.55, .03)], .085, K.pbr("fccarr", (.045, .055, .11), .8, bump=.35, bscale=60), F, taper=(.8, 1, 1.1))
    K.prim("torus", "h", pp, F, loc=(.01, -.09, .005), rot=(PI / 2, 0, -.1), major_radius=.066, minor_radius=.018)
    PN = K.empty("pn", (0, .16, .0), F)
    PN.rotation_euler = (.75, 0, .2)
    K.prim("cylinder", "p0", K.pbr("pcl", (1, .55, .03), .35, coat=.5), PN, loc=(0, 0, .14), radius=.011, depth=.26, vertices=6)
    K.prim("cone", "p1", K.pbr("pcw", (.80, .60, .38), .7), PN, rot=(PI, 0, 0), radius1=.011, radius2=.001, depth=.035, vertices=12)
    K.light("AREA", (-1.5, -1.0, 2.6), 42, (1, .80, .55), .8, (0, .1, .8))
    K.light("AREA", (1.8, 1.0, 1.8), 34, (.35, .55, 1), .9, (0, .1, .8))
    stop = max(1.8, T.we(6) - T.w(6) - .55)

    def anim(t, lt, u):
        n = min(6., lt / stop * 6.6)
        for E, i, S_ in SH:
            k = seg(n, i - .55, i)
            E.hide_render = k <= 0
            q = ease(k)
            E.location = (lerp(1.5, .0, q) + .015 * math.sin(i * 3), .1 + .012 * math.cos(i * 5), .802 + .004 * i + .35 * math.sin(PI * q))
            E.rotation_euler = (0, -.8 * (1 - q), .03 * math.sin(i * 7) + 1.2 * (1 - q))
        a = lt * 9
        on = lt < stop
        F.location = (-.12 + .05 * math.cos(a) * on, -.05 + .04 * math.sin(a) * on, .88 + (.10 * ease(seg(lt, stop, stop + .12))))
        cam((lerp(-.9, .25, ease(u)), lerp(-1.25, -.85, u), lerp(1.75, 2.15, u)), (.02, lerp(.05, .10, u), .80), 28, roll=lerp(-.22, .12, u))
        return {}
    return anim


def s_open(S, T):
    """On the paper sun two white seams tear open."""
    K.world((.010, .008, .018), 1)
    E, P, S_, M = easel((0, 0, 0), .60, 1.3)
    f = flares(P, .60)
    K.light("AREA", (-1.4, -2.0, 2.4), 16, (1, .75, .45), .8, (0, 0, 1.3))
    L = K.light("POINT", (-.18, -.35, 1.5), 0, (.85, .92, 1), .05)

    def anim(t, lt, u):
        k = ease(seg(lt, .25, .75)) * (1 + .5 * seg(lt, .75, 1.6))
        f(t, k)
        L.data.energy = 14 * k
        j = .006 * k * math.sin(lt * 53)
        q = ease(seg(lt, .05, 1.2))
        cam((lerp(.45, -.12, q) + j, lerp(-2.1, -1.15, q), lerp(1.2, 1.45, q) + j), (lerp(0, -.17, q), 0, lerp(1.3, 1.49, q)), 27, roll=lerp(.12, -.12, u))
        return {}
    return anim


def s_two(S, T):
    """He is as close as his nose allows. White light from below on his face; the pencil breaks."""
    room(.55)
    E, P, S_, M = easel((.62, .10, 0), .42, 1.28)
    E.rotation_euler.z = -1.0
    f = flares(P, .42)
    F = carr("carr", (-.35, .10, 0), .85, 1.14)
    L = K.light("POINT", (.36, -.12, 1.42), 0, (.85, .92, 1), .05)
    pc = K.pbr("pcl", (1, .55, .03), .35, coat=.5)
    PN = [K.prim("cylinder", "pn", pc, None, radius=.012, depth=.10, vertices=6) for _ in range(2)]

    def anim(t, lt, u):
        f(t, 1.15)
        L.data.energy = 11 * (.85 + .15 * math.sin(lt * 31))
        k = ease(seg(lt, .35, .6))
        F.pose(t, look=(lerp(.2, .8, k), .1), wide=k, brow=-.6 - .3 * k, yaw=.30, lean=lerp(-.06, .14, ease(seg(lt, .7, 1.4))), a=(.40, -.36, lerp(1.0, 1.32, k)), b=(-.40, -.26, lerp(.8, 1.30, k)), talk=.7 * k, blink=lt - 1.6)
        h = F.R.matrix_world @ Vector((.40, -.42, lerp(1.0, 1.32, k)))
        for i, o in enumerate(PN):
            q = max(0, lt - .55)
            o.location = h + Vector(((i - .5) * (.10 + .8 * q), -.05, .05 + .9 * q - 3.2 * q * q))
            o.rotation_euler = (0, PI / 2 + (9 * q) * (1 if i else -1), 0)
        cam((lerp(1.0, -.25, ease(u)), lerp(-2.3, -1.9, u), lerp(1.75, 1.42, u)), (lerp(.12, .0, u), 0, lerp(1.28, 1.36, u)), 28, roll=lerp(.13, -.07, u))
        return {}
    return anim


def s_hole(S, T):
    """He tests it: one claw, then one eye, through the paper Sun. It has a hole now."""
    room(.9)
    E = K.empty("sc", (0, 0, 1.28))
    r = .46
    M = [K.pbr("pd%d" % i, mix3((1, .80, .42), (1, .42, .08), (i / 6) ** 2.2), .8, emit=mix3((1, .80, .42), (1, .42, .08), (i / 6) ** 2.2), es=1.0) for i in range(7)]
    lin = K.pbr("lin", (.92, .90, .86), .8, sss=.2)
    n = 110
    hc, hr = (.06, .05), .165                                                             # the hole
    rr = random.Random(5)
    jag = [1 + rr.uniform(-.13, .13) for _ in range(n)]
    G = K.empty("g", (0, 0, 0), E)
    lv = [0] + [math.sqrt((i + 1) / 7) for i in range(7)] + [1.32]
    for i in range(8):                                                                  # rings from the hole to the rim
        v = []
        for q in (lv[i], lv[i + 1]):
            for k in range(n):
                a = 2 * PI * k / n
                p0 = (hc[0] + hr * jag[k] * math.cos(a), hc[1] + hr * jag[k] * math.sin(a))
                R_ = r if q <= 1 else r
                if q > 1:
                    c = max(abs(math.cos(a)), abs(math.sin(a)))
                    p1 = (r * 1.30 / c * math.cos(a), r * 1.30 / c * math.sin(a))
                    v.append((p1[0], 0, p1[1]))
                else:
                    p1 = (r * math.cos(a), r * math.sin(a))
                    v.append((lerp(p0[0], p1[0], q), 0, lerp(p0[1], p1[1], q)))
        K.mesh("rg", v, [(k, (k + 1) % n, n + (k + 1) % n, n + k) for k in range(n)], M[i] if i < 7 else lin, G, smooth=False)
    wd = K.pbr("rkw", (.30, .10, .04), .5, coat=.4, bump=.4, bscale=8)
    for q in (-1, 1):
        K.prim("cube", "e", wd, E, loc=(0, .0, q * r * 1.30), scale=(r * 1.36, .022, .028), bevel=.008, size=2)
        K.prim("cube", "e", wd, E, loc=(q * r * 1.30, 0, 0), scale=(.028, .022, r * 1.36), bevel=.008, size=2)
        K.tube("e", [(q * .42, .03, -.5), (q * .55, .0, -1.28)], .024, wd, E)
    for i in range(9):                                                                  # torn flaps around the hole
        a = 2 * PI * i / 9
        c = Vector((hc[0] + hr * math.cos(a), 0, hc[1] + hr * math.sin(a)))
        d, sd = Vector((math.cos(a), 0, math.sin(a))), Vector((-math.sin(a), 0, math.cos(a)))
        K.mesh("fl", [tuple(c - sd * .055), tuple(c + sd * .055), tuple(c + d * .05 + Vector((0, -.075, 0)))], [(0, 1, 2)], lin, E, smooth=False)
    b = W.burghi()

    def anim(t, lt, u):
        s = ease(seg(lt, .15, .6))
        place(b, .06 - .115 + .0, lerp(.95, .46, s), .02 + lerp(-.12, 0, s), 0)
        C.act(t, T.amp(t, "B"), look=(.6 * math.sin(lt * 4), .1), wide=.8, brow=-.2, tilt=.05 * math.sin(lt * 5), arms=(1.9, 1.9), blink=lt - 1.0)
        E.rotation_euler = (0, .02 * math.sin(lt * 9), 0)
        cam((lerp(.95, -.2, ease(u)), lerp(-1.9, -1.55, u), lerp(1.15, 1.35, u)), (.03, 0, 1.28), 28, roll=lerp(.10, -.09, u))
        return {}
    return anim


def s_run(S, T):
    """Out of the door, over the lawn, coat tails flat in the wind, hat behind him. He shouts, the larks go up."""
    f = day((0, 0, 1.2))
    h = meadow(3., 60., (70, 50))
    E, D, H = observatory((-3.0, 3.0, 0), 1.)
    D.rotation_euler.z = -.3
    F = carr("carr", (0, 0, 0), 0, 1.10)
    TH = K.empty("th")
    bk = K.pbr("tph", (.012, .012, .016), .35, coat=.4)
    V.lathe("tp", [(.235, 0), (.215, .10), (.225, .33), (.215, .345), (0, .35)], bk, TH, n=56)
    V.lathe("tp", [(.22, .01), (.34, .03), (.345, .04), (.22, .03)], bk, TH, n=56)
    BB = [W.bird((0, 0, 0), 1.0, c, i + 30) for i, c in enumerate(((.55, .32, .12), (.20, .45, .85), (.85, .35, .12)))]
    PF = [(K.prim("ico_sphere", "pf", K.pbr("dgr2", (.55, .60, .30), 1., sss=.3, alpha=.6), None, subdivisions=3), i) for i in range(12)]
    L_ = [(o, o.location.x) for o in bpy.data.objects if o.type == "LIGHT"]

    def anim(t, lt, u):
        f(t)
        x = -2.0 + 3.6 * lt
        for o, x0 in L_:
            o.location.x = x0 + x
        st = math.sin(lt * 17)
        H.rotation_euler.z = -1.6
        F.R.location, F.R.rotation_euler = (x, .25, .14 * abs(math.cos(lt * 17))), (0, .06 * st, 1.05)
        F.pose(t, look=(.3, 0), wide=1, brow=-.8, lean=.32, nod=-.20, a=(.36, -.30 - .25 * st, 1.05), b=(-.36, -.30 + .25 * st, 1.05), talk=.6 + .4 * math.sin(lt * 12), blink=9)
        q = min(1.4, lt * .9)
        TH.location, TH.rotation_euler = (x - .25 - 1.1 * q, .25, 1.75 + .9 * q - .55 * q * q), (4 * q, -3 * q, 2 * q)
        for i, (B, g) in enumerate(BB):
            k = max(0, lt - .25 - .15 * i)
            B.location = (.3 + .7 * i + 1.2 * k, -.35 + .2 * i, .02 + 1.5 * k)
            B.rotation_euler = (-.4, 0, .9)
            g(lt, 1, 0, (0, .3))
            B.location.z = .02 + 1.5 * k
        for o, i in PF:
            p = (lt * 2 + i / 12) % 1
            o.location, o.scale = (x - .3 - 1.4 * p, .3 + .25 * math.sin(i * 3), .08 + .25 * p), (.03 + .16 * p * (1.1 - p),) * 3
        cam((x + lerp(2.6, .1, ease(u)), lerp(-2.8, -4.0, u), lerp(.7, 1.35, u)), (x + lerp(.0, .15, u), .2, lerp(1.05, 1.1, u)), 27, roll=lerp(.13, -.10, u) + .01 * math.sin(lt * 34))
        return {}
    return anim


def s_go(S, T):
    """Burghi at the edge of the track with a chequered flag and a stop watch as big as a plate."""
    f = day((0, 0, 1.2))
    meadow(5., 7.)
    b = W.burghi()
    FG = K.empty("fg")
    wh, bk = K.pbr("whs", (.95, .92, .85), .4), K.pbr("5k", (.01, .01, .02), .04, coat=1.)
    K.prim("cylinder", "f0", K.pbr("rkw", (.30, .10, .04), .5, coat=.4), FG, loc=(0, 0, .28), radius=.014, depth=.80, vertices=14)
    n, m = 24, 16
    o = K.mesh("f1", [(0, 0, 0)] * ((n + 1) * (m + 1)), [(j * (n + 1) + i, j * (n + 1) + i + 1, (j + 1) * (n + 1) + i + 1, (j + 1) * (n + 1) + i) for j in range(m) for i in range(n)], wh, FG)
    o.data.materials.append(bk)
    o.data.polygons.foreach_set("material_index", [((i // 4) + (j // 4)) % 2 for j in range(m) for i in range(n)])
    from f602_breakfast import clock
    CK, hh, mm = clock(None, .21)
    K.prim("cylinder", "kn", K.pbr("gol", (1, .66, .22), .22, 1.), CK, loc=(0, 0, .27), radius=.035, depth=.08, vertices=20)

    def anim(t, lt, u):
        f(t)
        s = math.sin(lt * 10)
        place(b, 0, 0, .06 * abs(math.sin(lt * 10)), .10 * s)
        C.act(t, T.amp(t, "B"), look=(.6, 0), wide=.9, brow=-.5, tilt=.10 * s, arms=(1.35, 2.35 + .35 * s), blink=lt - 1.0)
        bpy.context.view_layer.update()
        h = sorted((bpy.data.objects[q].matrix_world.translation.copy() for q in ("b_hand.1", "b_hand.-1")), key=lambda v: v.z)
        FG.location, FG.rotation_euler = h[1] + Vector((0, -.04, 0)), (.1, .25 * s, 0)
        co = []
        for j in range(m + 1):
            for i in range(n + 1):
                x = i / n
                co += (.60 * x, .07 * x * math.sin(x * 7 - lt * 13), .64 - .38 * j / m + .04 * x * math.sin(x * 5 - lt * 11))
        o.data.vertices.foreach_set("co", co)
        o.data.update()
        CK.location, CK.rotation_euler = h[0] + Vector((0, -.10, .20)), (-.1, .06 * s, 0)
        mm.rotation_euler.y, hh.rotation_euler.y = lt * 5, .4
        cam((lerp(-1.1, .6, ease(u)), lerp(-2.2, -2.9, u), lerp(.7, 1.15, u)), (.10, 0, lerp(1.25, 1.28, u)), 28, roll=lerp(-.14, .09, u))
        return {}
    return anim


def s_back(S, T):
    """He drags the assistant in by the hand. On the paper two sparks as small as pin heads. Then none."""
    room(1.)
    E, P, S_, M = easel((.62, .70, 0), .48, 1.32)
    f = flares(P, .48)
    b1 = beam((1.9, -1.2, 2.6), (.62, .68, 1.32), .02, .46, es=.10, al=.06)
    F, A2 = carr("carr", (0, 0, 0), .8, 1.10), carr("aide", (0, 0, 0), .8, 1.0)
    d = max(1.6, T.we(11) - T.w(11) - .3)

    def anim(t, lt, u):
        b1(t)
        k = ease(seg(lt, 0, .9))
        st = abs(math.sin(lt * 14)) * (k < 1)
        F.R.location, F.R.rotation_euler.z = (lerp(-2.4, -.10, k), .18, .06 * st), .95
        A2.R.location, A2.R.rotation_euler.z = (lerp(-3.4, -.92, k), .30, .07 * st), .95
        g = ease(seg(lt, d, d + .4))
        f(t, lerp(.55, .0, seg(lt, .6, d)))
        F.pose(t, look=(.7, lerp(.2, -.2, g)), wide=1 - .5 * g, brow=-.8 + .1 * g, lean=.05, yaw=.15, a=(.42, -.40, lerp(1.24, .78, g)), b=(-.40, .05, .72), talk=.6 * (lt < .9), blink=lt - d - .1)
        A2.pose(t, look=(.6, .3), wide=.5, brow=.3, yaw=.15, a=(.40, -.36, .74), b=(-.30, -.20, lerp(.6, 1.12, ease(seg(lt, 1.2, 1.6)))), tilt=.10 * ease(seg(lt, 1.2, 1.6)), blink=lt - 1.4)
        cam((lerp(-1.6, .35, ease(u)), lerp(-3.4, -2.7, u), lerp(1.7, 1.38, u)), (lerp(-.4, .05, u), .3, lerp(1.10, 1.22, u)), 28, roll=lerp(-.10, .05, u))
        return {}
    return anim


def s_film(S, T):
    """A small cinema: red seats, three viewers, on the screen a perfectly quiet Sun."""
    K.world((.010, .006, .012), 1)
    rd, go = K.pbr("cur", (.55, .015, .03), .75, sss=.1, bump=.2, bscale=20), K.pbr("gol", (1, .66, .22), .22, 1.)
    fl = K.pbr("cfl", (.08, .012, .02), .9)
    K.prim("cube", "fl", fl, None, loc=(0, 0, -.03), scale=(6, 6, .03), size=2)

    def seat(x, y):
        E = K.empty("st", (x, y, 0))
        K.prim("cube", "s", rd, E, loc=(0, .24, .62), rot=(-.12, 0, 0), scale=(.29, .07, .42), bevel=.06, size=2)
        K.prim("cube", "s", rd, E, loc=(0, -.02, .36), scale=(.29, .26, .07), bevel=.05, size=2)
        for q in (-1, 1):
            K.prim("cube", "s", go, E, loc=(q * .33, .0, .52), scale=(.035, .25, .03), bevel=.012, size=2)
            K.prim("cube", "s", fl, E, loc=(q * .33, .05, .25), scale=(.03, .10, .25), size=2)
    for j in range(3):
        for i in range(7):
            seat((i - 3) * .82, .1 + 1.05 * j)
    F, A2 = carr("carr", (-.82, .02, .10), 0, 1.0), carr("aide", (.82, .02, .10), 0, 1.0)
    b = W.burghi()
    L = K.light("AREA", (0, -3.6, 2.2), 95, (1, .66, .25), 1.5, (0, .2, 1))
    K.light("AREA", (-3.2, 2.6, 2.6), 90, (.9, .15, .25), 1.4, (0, .5, .8))
    K.light("AREA", (3.2, 2.6, 2.6), 90, (.25, .35, 1), 1.4, (0, .5, .8))
    r = random.Random(8)
    pc = K.pbr("pcn", (1, .86, .48), .7, sss=.3)
    PC = [(K.prim("ico_sphere", "pc", pc, None, subdivisions=2, radius=r.uniform(.018, .028)), r.uniform(-1, 1), r.random()) for _ in range(26)]
    p = T.w(12, 1) - T.w(12) + .3

    def anim(t, lt, u):
        L.data.energy = 80 + 12 * math.sin(lt * 7)
        k = ease(seg(lt, .15, .35))
        place(b, 0, -.06, .20 + .10 * k, 0)
        C.act(t, T.amp(t, "B"), look=(.8 * math.sin(lt * 3.5), 0), wide=.9, brow=-1, tilt=.12 * math.sin(lt * 3.5), arms=(2.4, 2.4), blink=lt - 1.1)
        F.pose(t, look=(0, -.6), brow=-.7, nod=.16, a=(.18, -.30, 1.05), b=(-.30, -.30, .62), blink=lt - .8)
        A2.pose(t, look=(-.8, .2), wide=.4, brow=.5, a=(.30, -.36, .62), b=(-.18, -.34, .95 + .05 * math.sin(lt * 7)), talk=.4 * abs(math.sin(lt * 7)), blink=lt - 1.0)
        for o, x, q in PC:                                                               # popcorn, thrown in despair
            s = max(0, lt - .2 - .3 * q)
            o.location = (.9 * x * s * 1.3, -.35 - .4 * q * s, 1.35 + (2.0 + q) * s - 4.2 * s * s)
            o.hide_render = s <= 0 or o.location.z < .02
        cam((lerp(-1.5, .4, ease(u)), lerp(-3.0, -3.5, u), lerp(1.2, 1.5, u)), (0, .1, lerp(.95, 1.0, u)), 27, roll=lerp(-.08, .06, u))
        return {}
    return anim
