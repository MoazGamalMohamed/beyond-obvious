"""FILM 7: the accused. A violin in spruce and maple, its bow, the museum it lives in, and the marks experts leave on things."""
import math
import random

import bpy
import kit as K
import villa as V
from mathutils import Vector

seg, ease, lerp, PI = K.seg, K.ease, K.lerp, math.pi
HL = 1.775                                                                               # half the length of the body
OUT = ((0, 0), (.004, .30), (.02, .55), (.06, .80), (.12, .95), (.20, 1.035), (.28, 1.01), (.345, .90), (.375, .87), (.390, .885), (.405, .74), (.44, .615), (.50, .555), (.56, .565), (.61, .64),
       (.640, .755), (.655, .745), (.70, .735), (.78, .83), (.85, .845), (.91, .76), (.95, .61), (.98, .41), (.995, .22), (1, .10))


def width(s):
    """Half width of the body at s = 0 (chin) .. 1 (neck)."""
    s = min(1, max(0, s))
    for (a, u), (b, w) in zip(OUT, OUT[1:]):
        if s <= b:
            k = (s - a) / (b - a)
            return lerp(u, w, k if .37 < s < .41 or .63 < s < .66 or s < .03 or s > .97 else k * k * (3 - 2 * k) * .5 + k * .5)
    return OUT[-1][1]


def arch(x, y):
    """Height of the belly above its edge."""
    s = (y / HL + 1) / 2
    w = max(.02, width(s))
    c = min(1, abs(x) / w)
    e = math.sin(PI * min(1, max(0, s))) ** .55
    return .20 * e * (.5 + .5 * math.cos(PI * min(1, c * 1.08))) + .015 * ease(seg(c, .90, .97)) * (1 - seg(c, .985, 1))


def grain(xs, mat, par, w=.0045, up=.0035, y0=-HL, y1=HL, n=150, name="gr"):
    """Spruce lines along the belly at the given x."""
    v, f = [], []
    for x in xs:
        run = []
        for j in range(n + 1):
            y = lerp(y0, y1, j / n)
            xx = x + .006 * math.sin(y * 2.3 + x * 5)
            if abs(xx) < width((y / HL + 1) / 2) * .93:
                b = len(v)
                v += [(xx - w, y, arch(xx - w, y) + up), (xx + w, y, arch(xx + w, y) + up)]
                run.append((j, b))
        f += [(a, a + 1, b + 1, b) for (i, a), (j, b) in zip(run, run[1:]) if j == i + 1]
    return K.mesh(name, v, f, mat, par)


def rings109(seed=5):
    """109 lines, narrow and wide, as the weather wanted."""
    q = random.Random(seed)
    w = [q.uniform(.6, 1.5) for _ in range(110)]
    k, x, X = 1.96 / sum(w), -.98, []
    for a in w[:-1]:
        x += a * k
        X.append(x)
    return X


def violin(par=None, strings=True, lines=True, tone=1.):
    """The body lies in the xy plane, the neck along +y, the belly looks up. Body 3.55 long. Returns E (scale it)."""
    E = K.empty("vio", (0, 0, 0), par)
    be = K.pbr("vbe", tuple(c * tone for c in (.84, .27, .035)), .20, coat=1., bump=.06, bscale=40, col2=tuple(c * tone for c in (.62, .13, .015)), cscale=.9)
    ri = K.pbr("vri", (.42, .085, .015), .22, coat=1., col2=(.62, .16, .03), cscale=5)
    bk, pu = K.pbr("5k", (.01, .01, .02), .04, coat=1.), K.pbr("pur", (.05, .02, .01), .5)
    N_, M, v = 56, 190, []
    ss = [.5 - .5 * math.cos(PI * j / M) for j in range(M + 1)]
    for s in ss:
        y, w = lerp(-HL, HL, s), width(s)
        for i in range(N_ + 1):
            x = w * math.sin(PI / 2 * lerp(-1, 1, i / N_))
            v.append((x, y, arch(x, y)))
    f = [(j * (N_ + 1) + i, j * (N_ + 1) + i + 1, (j + 1) * (N_ + 1) + i + 1, (j + 1) * (N_ + 1) + i) for j in range(M) for i in range(N_)]
    b = K.mesh("v", v, f, be, E)
    b.modifiers.new("t", "SOLIDIFY").thickness = .045
    v2 = [(x, y, -.46 - .7 * z) for x, y, z in v]
    b = K.mesh("v", v2, [tuple(reversed(q)) for q in f], ri, E)
    b.modifiers.new("t", "SOLIDIFY").thickness = .04
    P = [(.965 * width(s), lerp(-HL, HL, s) * .985) for s in ss] + [(-.965 * width(s), lerp(-HL, HL, s) * .985) for s in reversed(ss)]
    n = len(P)
    K.mesh("v", [(x, y, -.02) for x, y in P] + [(x, y, -.47) for x, y in P], [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)], ri, E)
    for side in (-1, 1):                                                                 # the thin black line along the edge
        pv = [(side * width(s) * .945, lerp(-HL, HL, s) * .982) for s in ss[4:-4]]
        K.mesh("v", [q for x, y in pv for q in ((x, y, arch(x, y) + .003), (x - side * .014, y, arch(x - side * .014, y) + .003))], [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(len(pv) - 1)], pu, E)
    for side in (-1, 1):                                                                 # the two f holes
        C_ = []
        for i in range(41):
            k = i / 40
            C_.append((side * (.265 + .27 * k + .055 * math.sin(2 * PI * k)), lerp(.36, -.42, k), .012 + .030 * math.sin(PI * k) ** 1.5))
        fv = [q for x, y, w in C_ for q in ((x - w, y, arch(x - w, y) + .009), (x + w, y, arch(x + w, y) + .009))]
        K.mesh("v", fv, [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(40)], bk, E)
        for (x, y, _), r, dx in ((C_[0], .046, side * .034), (C_[-1], .058, -side * .044)):
            K.mesh("v", [(x + dx + r * math.cos(a), y + r * math.sin(a), arch(x + dx + r * math.cos(a), y + r * math.sin(a)) + .009) for a in (2 * PI * i / 24 for i in range(24))], [tuple(range(24))], bk, E)
        K.mesh("v", [(side * (.40 + d) + .004 * q, -.03 + .012 * q, arch(side * .40, -.03) + .010) for d, q in ((-.07, -1), (.07, -1), (.07, 1), (-.07, 1))], [(0, 1, 2, 3)], bk, E)
    if lines:
        grain(rings109(), K.pbr("vgr", (.30, .055, .008), .3, coat=.8), E)
    # neck, fingerboard, scroll
    K.tube("v", [(0, HL - .10, -.16), (0, HL + .7, -.02), (0, HL + 1.32, .0)], .115, ri, E, [1.5, 1, .95])
    b = K.prim("cube", "v", bk, E, loc=(0, 1.55, .305), rot=(.045, 0, 0), scale=(.125, 1.36, .035), bevel=.028, size=2)
    K.tube("v", [(0, HL + 1.30, 0), (0, HL + 1.75, -.06), (0, HL + 2.08, -.20)], .105, ri, E, [1, .95, .7])
    K.tube("v", [(.0, HL + 2.08 + .17 * (1 - i / 34) * math.sin(i * .42), -.30 - .17 * (1 - i / 34) * math.cos(i * .42)) for i in range(30)], .085, ri, E, [1, .8, .5])
    K.prim("cylinder", "v", ri, E, loc=(0, HL + 2.08, -.30), rot=(0, PI / 2, 0), radius=.045, depth=.30, vertices=30, bevel=.01)
    for i in range(4):
        s = 1 if i % 2 else -1
        K.prim("cylinder", "v", bk, E, loc=(s * .17, HL + 1.45 + .14 * i, -.03), rot=(0, PI / 2, 0), radius=.026, depth=.34, vertices=20)
        K.prim("uv_sphere", "v", bk, E, loc=(s * .37, HL + 1.45 + .14 * i, -.03), scale=(.085, .03, .062))
    # bridge, tail, chin
    br = K.pbr("vbr", (.86, .56, .26), .5)
    BR = K.empty("vb", (0, -.03, .185), E)
    K.mesh("v", [(-.20, 0, 0), (-.13, 0, 0), (-.09, 0, .07), (.09, 0, .07), (.13, 0, 0), (.20, 0, 0), (.19, 0, .11), (.13, 0, .17), (.18, 0, .25), (.10, 0, .315), (0, 0, .33), (-.10, 0, .315), (-.18, 0, .25), (-.13, 0, .17), (-.19, 0, .11)], [tuple(range(15))], br, BR, smooth=False).modifiers.new("t", "SOLIDIFY").thickness = .05
    K.mesh("v", [(-.055, 0, 0), (.055, 0, 0), (.115, 1.02, .09), (-.115, 1.02, .09)], [(0, 1, 2, 3)], bk, E, loc=(0, -1.62, .27)).modifiers.new("t", "SOLIDIFY").thickness = .055
    K.prim("uv_sphere", "v", bk, E, loc=(-.46, -1.45, .20), scale=(.34, .27, .10))
    SR = []
    if strings:
        st = K.pbr("rls", (.75, .76, .80), .18, 1.)
        for i in range(4):
            x = -.105 + .07 * i
            z = .50 + .012 * (1 - abs(i - 1.5))
            o = K.mesh("vs", [(x * a + .004 * c, y, zz + .004 * d) for a, y, zz in ((.8, -.62, .385), (1, -.03, z + .015), (.55, HL + 1.32, .14)) for c, d in ((-1, -1), (1, -1), (0, 1))], [(3 * j + i_, 3 * j + (i_ + 1) % 3, 3 * j + 3 + (i_ + 1) % 3, 3 * j + 3 + i_) for j in range(2) for i_ in range(3)], st, E)
            SR.append(o)
    E["n"] = len(SR)
    return E, SR, BR


def bow(par=None):
    """The bow along x, 4.4 long (same scale as the violin)."""
    E = K.empty("bw", (0, 0, 0), par)
    st, h, bk = K.pbr("bst", (.36, .09, .02), .25, coat=.9), K.pbr("bhr", (.96, .94, .86), .6), K.pbr("5k", (.01, .01, .02), .04, coat=1.)
    K.tube("b", [(-2.2, 0, .10), (-.8, 0, .02), (.8, 0, .02), (2.1, 0, .14)], .035, st, E, [1.2, 1, .9, .7])
    K.prim("cube", "b", h, E, loc=(0, 0, -.13), scale=(2.05, .045, .006), size=2)
    K.prim("cube", "b", bk, E, loc=(-1.95, 0, -.04), scale=(.17, .05, .09), bevel=.03, size=2)
    K.prim("cube", "b", bk, E, loc=(2.10, 0, .0), rot=(0, .3, 0), scale=(.04, .045, .15), bevel=.02, size=2)
    K.prim("cylinder", "b", K.pbr("rls", (.75, .76, .80), .18, 1.), E, loc=(-2.28, 0, .10), rot=(0, PI / 2, 0), radius=.05, depth=.10, vertices=30, bevel=.012)
    return E


def tick(kind, mat, par=None, s=1., r=.022):
    """Marks: yes, no, ask (the Arabic one: its hook opens to the right)."""
    E = K.empty("tk", (0, 0, 0), par)
    E.scale = (s,) * 3
    if kind == "yes":
        o = [K.tube("t", [(-.13, 0, .01), (-.04, 0, -.10), (.15, 0, .13)], r, mat, E)]
    elif kind == "no":
        o = [K.tube("t", [(-.11, 0, -.11 * k), (.11, 0, .11 * k)], r, mat, E) for k in (-1, 1)]
    else:
        o = [K.tube("t", [(-(.085 * math.cos(a)), 0, .06 + .085 * math.sin(a)) for a in (PI * .95 - i * .5 for i in range(9))] + [(0, 0, -.06)], r, mat, E)]
        K.prim("uv_sphere", "t", mat, E, loc=(0, 0, -.135), scale=(r * 1.25,) * 3)
    if kind in ("yes", "no"):
        for q in o:
            for p in q.data.splines[0].bezier_points:
                p.handle_left_type = p.handle_right_type = "VECTOR"
    return E


def hall(k=1., y=4.2, seed=1, frames=True):
    """A museum after closing time: wine-red walls, gold frames, a chessboard floor."""
    K.world((.035, .035, .080), 1.1 * k)
    wl, go = K.pbr("hwl", (.34, .035, .055), .85, sss=.05, bump=.25, bscale=50), K.pbr("gol", (1, .66, .22), .22, 1.)
    K.prim("cube", "h", wl, None, loc=(0, y, 3), scale=(12, .05, 3.2), size=2)
    K.prim("cube", "h", K.pbr("hwd", (.10, .04, .025), .4, coat=.5), None, loc=(0, y - .06, .45), scale=(12, .05, .45), size=2)
    K.prim("cube", "h", go, None, loc=(0, y - .10, .93), scale=(12, .03, .025), size=2)
    a, b = K.pbr("flA", (.72, .66, .56), .12, coat=.8), K.pbr("flB", (.03, .06, .07), .12, coat=.8)
    for c, m in ((0, a), (1, b)):
        v, f = [], []
        for i in range(-13, 13):
            for j in range(-8, 7):
                if (i + j) % 2 == c:
                    n = len(v)
                    v += [(i * .7, j * .7, 0), (i * .7 + .7, j * .7, 0), (i * .7 + .7, j * .7 + .7, 0), (i * .7, j * .7 + .7, 0)]
                    f.append((n, n + 1, n + 2, n + 3))
        K.mesh("h", v, f, m, None, smooth=False)
    if frames:
        q = random.Random(seed)
        for i in range(5):
            x, w, h = -5.2 + 2.6 * i + q.uniform(-.2, .2), q.uniform(.55, .85), q.uniform(.6, .85)
            z = 2.25
            K.prim("cube", "h", go, None, loc=(x, y - .10, z), scale=(w + .10, .05, h + .10), bevel=.04, size=2)
            _ = [(q.uniform(.03, .5), q.uniform(.05, .4), q.uniform(.05, .5)) for _ in range(2)]
            c1, c2 = (((.03, .22, .22), (.30, .34, .10)), ((.42, .22, .04), (.12, .16, .08)), ((.02, .09, .20), (.05, .32, .30)), ((.10, .22, .05), (.45, .34, .10)), ((.36, .12, .03), (.03, .14, .17)))[(i + seed) % 5]      # old landscapes: sea, field, night, meadow, dusk
            K.prim("cube", "h", K.pbr("ptg%d%d" % (seed, i), c1, .7, col2=c2, cscale=1.5, bump=.4, bscale=14), None, loc=(x, y - .15, z), scale=(w, .02, h), size=2)
            if i % 2:                                                                    # portraits of violins nobody remembers
                E, _, _ = violin(None, False, False, .8)
                E.scale, E.location, E.rotation_euler = (.21, .21, .12), (x, y - .235, z - .16), (PI / 2, 0, 0)
            else:
                K.prim("uv_sphere", "h", K.pbr("psn", (1, .62, .15), .6), None, loc=(x + .2, y - .17, z + .15), scale=(.17, .01, .17))
    K.light("AREA", (-3.4, -3.4, 3.4), 150 * k, (1, .74, .46), 1.1, (0, 0, 1))
    K.light("AREA", (3.6, -2.0, 2.8), 90 * k, (.32, .55, 1), 1.4, (0, 0, 1))
    K.light("AREA", (0, 2.6, 4.4), 150 * k, (1, .50, .28), 1.2, (0, 0, 1))


def plinth(loc=(0, 0, 0), h=.72, glass=True):
    """A pedestal with a glass box. Returns (E, box)."""
    E = K.empty("pl", loc)
    mb, go = K.pbr("mrb", (.86, .84, .80), .18, coat=.7, col2=(.62, .62, .64), cscale=2.5), K.pbr("gol", (1, .66, .22), .22, 1.)
    K.prim("cube", "p", mb, E, loc=(0, 0, h / 2), scale=(.38, .34, h / 2), bevel=.02, size=2)
    K.prim("cube", "p", mb, E, loc=(0, 0, .06), scale=(.46, .42, .06), bevel=.02, size=2)
    K.prim("cube", "p", go, E, loc=(0, 0, h), scale=(.44, .40, .03), bevel=.012, size=2)
    B = K.empty("pb", (0, 0, h + .03), E)
    if glass:
        g = K.pbr("dgl", (.70, .90, 1), .02, coat=1., alpha=.10)
        for x, y, a, b in ((0, -.36, .40, .006), (0, .36, .40, .006), (-.40, 0, .006, .36), (.40, 0, .006, .36)):
            K.prim("cube", "p", g, B, loc=(x, y, .62), scale=(a, b, .62), size=2)
        for x in (-.40, .40):
            for y in (-.36, .36):
                K.prim("cube", "p", go, B, loc=(x, y, .62), scale=(.010, .010, .62), size=2)
        for y in (-.36, .36):
            K.prim("cube", "p", go, B, loc=(0, y, 1.24), scale=(.41, .012, .012), size=2)
        for x in (-.40, .40):
            K.prim("cube", "p", go, B, loc=(x, 0, 1.24), scale=(.012, .37, .012), size=2)
    return E, B


def lasers(L, col=(.05, 1, .45), es=6.):
    """Beams between pairs of points."""
    m = K.pbr("lsr%.1f" % col[0], col, .4, emit=col, es=es)
    out = []
    for a, b in L:
        a, b = Vector(a), Vector(b)
        d = b - a
        o = K.prim("cylinder", "ls", m, None, radius=.007, depth=d.length, vertices=10)
        o.location, o.rotation_mode, o.rotation_quaternion = (a + b) / 2, "QUATERNION", d.to_track_quat("Z", "Y")
        out.append(o)
    return out
