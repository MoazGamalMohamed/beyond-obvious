"""Small animals of the deep for film 1 (made from scratch): shrimp, headless-chicken cucumber, comb jelly, siphonophore, hatchetfish, floor crowd."""
import math
import random

import bpy
import kit as K
import numpy as np
from mathutils import Vector, noise
from sea import loft

PI = math.pi
lerp = K.lerp


def pts(cu, ps):
    for bp, p in zip(cu.data.splines[0].bezier_points, ps):
        bp.co = p
        bp.handle_left_type = bp.handle_right_type = "AUTO"


# ---------- shrimp ----------
def shrimp(name="shr", col=(1., .12, .04)):
    """About 2 long, faces -x, big shiny eyes. Returns dict; pose with shrimp_move()."""
    R = K.empty(name)
    sh = K.pbr(name + "s", col, .2, coat=1., col2=(1, .38, .16), cscale=2.5, sss=.3, bump=.08, bscale=10, alpha=.93)
    lg = K.pbr(name + "l", (1, .30, .14), .25, coat=.8, alpha=.85)
    ps, rs = [], []
    for j in range(61):                                       # back curve: head level, tail curls down
        u = j / 60
        a = -.05 + 2.0 * max(0, u - .35) ** 1.25
        if j == 0:
            p = Vector((-.55, 0, .0))
        else:
            p = ps[-1] + Vector((math.cos(a), 0, -math.sin(a))) * (2.05 / 60)
        ps.append(p)
        rs.append(max(.012, .30 * math.sin(PI * min(1, .10 + .92 * u ** .75)) ** .75 * (1 - .35 * u)))
    seg_ = lambda u: 1 + .07 * abs(math.sin(PI * 7 * max(0, u - .38) / .62)) * (u > .38)
    rings = []
    for j, (p, r) in enumerate(zip(ps, rs)):
        u = j / 60
        d = (ps[min(60, j + 1)] - ps[max(0, j - 1)]).normalized()
        n = Vector((-d.z, 0, d.x))
        rings.append([p + n * (r * seg_(u) * math.sin(2 * PI * i / 40)) + Vector((0, r * .78 * seg_(u) * math.cos(2 * PI * i / 40), 0)) for i in range(40)])
    loft("sh_b", rings, sh, R)
    K.tube("sh_ro", [(-.50, 0, .10), (-.85, 0, .20), (-1.10, 0, .30)], .035, sh, R, (1, .6, .15))                 # beak
    bk = K.pbr(name + "e", (.01, .005, .02), .03, coat=1.)
    wh = K.pbr(name + "g", (1, 1, 1), .2, emit=(1, 1, 1), es=.7)
    for s in (-1, 1):
        K.tube("sh_st", [(-.48, s * .10, .10), (-.62, s * .24, .20)], .035, sh, R)
        K.prim("uv_sphere", "sh_e", bk, R, loc=(-.65, s * .27, .22), scale=(.115,) * 3, segments=40, ring_count=24)
        K.prim("uv_sphere", "sh_g", wh, R, loc=(-.735, s * .315, .27), scale=(.026,) * 3, segments=16, ring_count=10)
    tail = K.empty("sh_t", ps[-1], R)
    for k in range(5):
        o = K.prim("uv_sphere", "sh_f", sh, tail, loc=(.05, (k - 2) * .09, -.12), rot=((k - 2) * .30, .25, 0), scale=(.022, .07, .20), segments=24, ring_count=12)
    legs, ant = [], []
    for k in range(10):                                       # walking legs in front, paddles behind
        s = 1 if k % 2 else -1
        legs.append((K.tube("sh_l", [(0, 0, 0)] * 4, .022, lg, R, (1.2, 1, .7, .25)), k // 2, s))
    pad = []
    for k in range(10):
        i = 26 + (k // 2) * 6
        q = K.empty("sh_p", (ps[i].x, (1 if k % 2 else -1) * .10, ps[i].z - rs[i] * .8), R)
        K.prim("uv_sphere", "sh_pp", lg, q, loc=(0, 0, -.12), scale=(.028, .045, .14), segments=16, ring_count=10)
        pad.append((q, k // 2))
    for s in (-1, 1):
        for L, z in ((2.3, .12), (.9, .02)):
            ant.append((K.tube("sh_a", [(0, 0, 0)] * 6, .014, lg, R, (1.2, 1, .8, .6, .4, .1)), s, L, z))
    return dict(root=R, legs=legs, pad=pad, ant=ant, tail=tail)


def shrimp_move(S, t, wave=0.):
    """wave 0..1 = one front leg greets."""
    for o, k, s in S["legs"]:
        x = -.40 + .10 * k
        w = .06 * math.sin(t * 5 + k * 1.1 + s)
        g = wave if (k == 0 and s < 0) else 0
        a = [(x, s * .10, -.18), (x - .08 + w, s * .22, -.36), (x - .16 + w * 1.6, s * .26, -.55), (x - .28 + w * 2, s * .22, -.66)]
        b = [(x, s * .10, -.18), (x - .20, s * .34, -.10), (x - .30, s * .46, .14), (x - .30 + .16 * math.sin(t * 14), s * .48 + .05 * math.cos(t * 14), .36)]
        pts(o, [Vector(p).lerp(Vector(q), g) for p, q in zip(a, b)])
    for q, k in S["pad"]:
        q.rotation_euler = (0, .7 * math.sin(t * 11 - k * .9), 0)
    for o, s, L, z in S["ant"]:
        pts(o, [(-.62 - .10 * j / 5, s * (.06 + .05 * j) + (0 if j < 2 else .05 * math.sin(t * 2.3 + j)), z + .02 * j) if j < 2 else
                (-.72 + L * ((j - 1) / 4) ** 1.2 * (1 if L > 1 else -.9), s * (.16 + .55 * ((j - 1) / 4)) + .10 * math.sin(t * 2.1 + j + s), z + .30 * math.sin((j - 1) / 4 * 2.6) + .08 * math.sin(t * 1.7 + j)) for j in range(6)])
    S["tail"].rotation_euler = (0, .25 * math.sin(t * 3), 0)


# ---------- the headless chicken: a swimming sea cucumber (Enypniastes) ----------
def chicken_c(name="ch", col=(.95, .05, .14)):
    """See-through ruby body about 2 tall, webbed crown on top, webbed skirt at the back. Bend with chicken_swim()."""
    R = K.empty(name)
    m = K.pbr(name + "m", col, .08, coat=1., alpha=.42, emit=(1, .10, .20), es=.22, bump=.10, bscale=5)
    web = K.pbr(name + "w", (1., .16, .24), .1, coat=1., alpha=.40, emit=(1, .15, .25), es=.30)
    rib = K.pbr(name + "r", (1., .28, .34), .2, coat=1., emit=(1, .22, .30), es=.5)
    gut = K.pbr(name + "g", (.50, .16, .03), .3, coat=.6, emit=(1, .35, .06), es=.18, sss=.2)
    n, J = 56, 46
    rr = []
    for j in range(J + 1):
        u = j / J
        z = 1.05 - 2.1 * u
        r = max(.02, .74 * math.sin(PI * min(1, .13 + .84 * u ** .85)) ** .7) * (1.05 - .10 * u)
        rr.append([(r * (1 + .03 * math.sin(6 * 2 * PI * i / n)) * math.cos(2 * PI * i / n), r * .92 * math.sin(2 * PI * i / n), z) for i in range(n)])
    body = loft(name + "_b", rr, m, R)
    # the gut: a fat curled sausage you can see through the skin
    gp = []
    for k in range(26):
        q = k / 25
        gp.append((.30 * math.sin(q * 9), .22 * math.cos(q * 9), .75 - 1.35 * q))
    g = K.tube(name + "_g", gp, .115, gut, R, [.7 + .5 * abs(math.sin(k * .9)) for k in range(26)])
    crown = _web(name + "_c", 12, web, rib, R)
    skirt = _web(name + "_s", 10, web, rib, R)
    mouth = K.prim("torus", name + "_m", rib, R, loc=(0, 0, 1.05), major_radius=.16, minor_radius=.05, major_segments=32, minor_segments=12)
    tent = []
    for k in range(14):
        a = 2 * PI * k / 14
        tent.append((K.tube(name + "_t", [(0, 0, 0)] * 4, .022, rib, R, (1, .9, .8, 1.5)), a))
    base = np.empty(len(body.data.vertices) * 3, np.float32)
    body.data.vertices.foreach_get("co", base)
    return dict(root=R, body=body, rest=base.reshape(-1, 3), crown=crown, skirt=skirt, tent=tent, gut=g, mats=(m, web, rib, gut))


def _web(name, n, mat, rib, parent):
    R_, C_ = 14, n * 8
    f = [(j * (C_ + 1) + i, j * (C_ + 1) + i + 1, (j + 1) * (C_ + 1) + i + 1, (j + 1) * (C_ + 1) + i) for j in range(R_) for i in range(C_)]
    o = K.mesh(name, [(0, 0, 0)] * ((R_ + 1) * (C_ + 1)), f, mat, parent)
    ribs = [K.tube(name + "r", [(0, 0, 0)] * 5, .020, rib, parent, (1.3, 1.1, .9, .6, .2)) for _ in range(n + 1)]
    return o, ribs, n, R_, C_


def _web_pose(W, r0, z0, L, open_, a0, a1, t, ph, up):
    """A fan of webbing between angles a0..a1; open_ 0 = folded along the body axis, 1 = spread flat."""
    o, ribs, n, R_, C_ = W

    def P(q, u):                                              # q across the fan 0..1, u from root to edge 0..1
        a = lerp(a0, a1, q)
        th = lerp(.25, 1.55, open_) * (.55 + .45 * u)
        pt = abs(math.sin(PI * q * n)) if 0 < q < 1 else 0
        ln = L * u * (1 - .17 * pt * u)
        r = r0 + ln * math.sin(th)
        z = z0 + up * ln * math.cos(th) + .05 * u * math.sin(t * 5 + q * 17 + ph)
        return Vector((r * math.cos(a), .95 * r * math.sin(a), z))
    o.data.vertices.foreach_set("co", np.array([P(i / C_, j / R_) for j in range(R_ + 1) for i in range(C_ + 1)], np.float32).ravel())
    o.data.update()
    for k, c in enumerate(ribs):
        pts(c, [P(k / n, j / 4) for j in range(5)])


def chicken_swim(S, t, sp=3.0, plump=0.):
    """The dance: the crown opens and shuts like an umbrella."""
    b = .5 + .5 * math.sin(t * sp)
    w = S["rest"].copy()
    k = .5 + .5 * np.sin(t * sp + 1.2 + w[:, 2] * 1.5)
    w[:, :2] *= (1 + .07 * k)[:, None]
    w[:, 0] += .10 * math.sin(t * sp * .5) * (w[:, 2] ** 2)
    S["body"].data.vertices.foreach_set("co", w.astype(np.float32).ravel())
    S["body"].data.update()
    _web_pose(S["crown"], .34, .86, 1.05, .25 + .75 * b, -.6, PI + .6, t, 0, 1)
    _web_pose(S["skirt"], .55, -.62, .62, .35 + .5 * (1 - b), PI + .2, 2 * PI - .2, t, 2, -1)
    for c, a in S["tent"]:
        g = .16 + .05 * math.sin(t * 6 + a * 3)
        pts(c, [(.13 * math.cos(a), .13 * math.sin(a), 1.05), ((.13 + g) * math.cos(a), (.13 + g) * math.sin(a), 1.16), ((.18 + 1.6 * g) * math.cos(a), (.18 + 1.6 * g) * math.sin(a), 1.13),
                ((.18 + 1.9 * g) * math.cos(a), (.18 + 1.9 * g) * math.sin(a), 1.03)])


# ---------- glowing neighbours ----------
def comb_jelly(name, size=1., tint=(.35, .75, 1)):
    """Clear oval with eight rows of rainbow light running along it."""
    R = K.empty(name)
    m = K.pbr(name + "m", tint, .03, coat=1., alpha=.16, emit=tint, es=.10)
    K.prim("uv_sphere", "cj", m, R, scale=(.62, .62, 1.), segments=56, ring_count=36)
    K.prim("uv_sphere", "cj2", K.pbr(name + "i", (1, .45, .25), .2, alpha=.5, emit=(1, .4, .2), es=.5), R, loc=(0, 0, .1), scale=(.12, .12, .55), segments=24, ring_count=16)
    cells = []
    for k in range(8):
        a = 2 * PI * k / 8
        for j in range(17):
            q = -1.25 + 2.5 * j / 16
            mm = K.pbr("cjr", (0, 0, 0), .4, emit=(1, 0, 0), es=3)
            o = K.prim("cube", "cjc", mm, R, loc=(.635 * math.cos(q) * math.cos(a), .635 * math.cos(q) * math.sin(a), 1.02 * math.sin(q)), rot=(0, 0, a), scale=(.012, .055 * math.cos(q) + .012, .020), size=2)
            o.modifiers.clear()
            cells.append((mm.node_tree.nodes["Principled BSDF"].inputs["Emission Color"], j, k))
    R.scale = (size,) * 3
    return R, cells


def rainbow(cells, t):
    import colorsys
    for c, j, k in cells:
        h = (j / 17 - t * .55 + k * .03) % 1
        c.default_value = (*colorsys.hsv_to_rgb(h, .85, 1), 1)


def siphon(name, n=26, col=(.15, .55, 1), col2=(1, .30, .75), L=9.):
    """A long chain of glowing bells. Returns (root, [(bell, thread, k)])."""
    R = K.empty(name)
    m = K.pbr(name + "m", col, .1, coat=1., alpha=.55, emit=col, es=1.0)
    c2 = K.pbr(name + "c", col2, .2, emit=col2, es=3.)
    out = []
    for k in range(n):
        E = K.empty("sb", (0, 0, 0), R)
        s = lerp(.17, .09, k / n)
        K.prim("uv_sphere", "s1", m, E, loc=(0, 0, 0), scale=(s, s, s * 1.3), segments=24, ring_count=16)
        K.prim("uv_sphere", "s2", c2, E, loc=(0, 0, -s * .4), scale=(s * .4,) * 3, segments=16, ring_count=10)
        th = K.tube("s3", [(0, 0, -s), (.03, 0, -s - .35), (-.03, .03, -s - .75)], .010, m, E, (1, .8, .2))
        out.append((E, k))
    return R, out, L


def siphon_pose(S, t):
    R, bells, L = S
    n = len(bells)
    for E, k in bells:
        x = -L * k / n
        E.location = (x, .35 * math.sin(x * .9 + t * 1.2), .55 * math.sin(x * .6 - t * .9))
        E.rotation_euler = (.3 * math.sin(t + k), .3 * math.cos(t * .8 + k), 0)


def hatchet(name="hat", glow=(.25, .85, 1)):
    """Little silver axe-shaped fish with lamps along its belly; faces -x, 1.3 long."""
    R = K.empty(name)
    sil = K.pbr(name + "s", (.55, .68, .80), .16, .85, coat=.8, bump=.12, bscale=20)
    lamp = K.pbr(name + "l", glow, .3, emit=glow, es=5)
    rr = []
    for j in range(41):
        u = j / 40
        up = .30 * math.sin(PI * min(1, .02 + .98 * u ** .8)) ** .7 + .015
        dn = (.62 * math.sin(PI * min(1, .02 + 1.35 * u ** .9)) ** .8 if u < .70 else 0) + .035
        w = .13 * math.sin(PI * min(1, .1 + .9 * u)) ** .6 + .012
        rr.append([(-.6 + 1.15 * u, w * math.cos(2 * PI * i / 32), (up if math.sin(2 * PI * i / 32) > 0 else dn) * math.sin(2 * PI * i / 32)) for i in range(32)])
    loft("hf", rr, sil, R)
    wh, bk = K.pbr(name + "w", (.85, .95, .9), .05, coat=1.), K.pbr(name + "b", (.005, .005, .01), .03, coat=1.)
    for s in (-1, 1):
        K.prim("uv_sphere", "he", wh, R, loc=(-.40, s * .085, .13), scale=(.115, .06, .115), segments=32, ring_count=20)
        K.prim("uv_sphere", "hp", bk, R, loc=(-.41, s * .125, .145), scale=(.065, .035, .065), segments=24, ring_count=16)
        for k in range(8):
            u = .12 + .07 * k
            K.prim("uv_sphere", "hl", lamp, R, loc=(-.6 + 1.15 * u, s * .06, -.62 * math.sin(PI * min(1, .02 + 1.35 * u ** .9)) ** .8 + .03), scale=(.026, .02, .04), segments=12, ring_count=8)
    K.fan("ht", [(.52, 0, .05), (.52, 0, -.05)], [(.85, 0, .30), (.78, 0, 0), (.85, 0, -.30)], 10, K.pbr(name + "f", (.6, .75, .85), .3, alpha=.6), sil, R, .02)
    return R, lamp


# ---------- the crowd on the sea floor ----------
def cuke(name, col, col2):
    """Fat sea cucumber sitting up like a guest at a table; open mouth with feeding arms on top."""
    R = K.empty(name)
    m = K.pbr(name + "m", col, .3, coat=.8, col2=col2, cscale=3, bump=.25, bscale=7, sss=.2)
    ar = K.pbr(name + "a", col2, .3, coat=.6, sss=.2)
    rr = []
    for j in range(31):
        u = j / 30
        r = .30 * math.sin(PI * min(1, .16 + .72 * u)) ** .55 * (1 + .04 * math.sin(u * 34))
        rr.append([((r) * math.cos(2 * PI * i / 32), r * math.sin(2 * PI * i / 32), .95 * u) for i in range(32)])
    loft("ck", rr, m, R)
    K.prim("uv_sphere", "ckm", K.pbr(name + "k", (.10, .0, .02), .4), R, loc=(0, 0, .945), scale=(.15, .15, .03), segments=32, ring_count=12)
    wh, bk = K.pbr(name + "w", (.95, .95, .9), .05, coat=1.), K.pbr(name + "b", (.005, .005, .01), .03, coat=1.)
    for s in (-1, 1):
        K.prim("uv_sphere", "cke", wh, R, loc=(s * .11, -.235, .74), scale=(.085, .06, .095), segments=32, ring_count=20)
        K.prim("uv_sphere", "ckp", bk, R, loc=(s * .10, -.282, .775), scale=(.042, .025, .048), segments=24, ring_count=16)
    arms = [(K.tube("cka", [(0, 0, 0)] * 4, .035, ar, R, (1.1, 1, .9, 1.4)), 2 * PI * k / 9) for k in range(9)]
    return R, arms


def cuke_move(S, t, ph):
    for o, a in S[1]:
        g = .20 + .10 * math.sin(t * 5 + ph + a * 2)
        pts(o, [(.14 * math.cos(a), .14 * math.sin(a), .94), ((.16 + .5 * g) * math.cos(a), (.16 + .5 * g) * math.sin(a), 1.10), ((.18 + g) * math.cos(a), (.18 + g) * math.sin(a), 1.24),
                ((.16 + .9 * g) * math.cos(a), (.16 + .9 * g) * math.sin(a), 1.36)])


def sea_lily(name, col, n=12):
    R = K.empty(name)
    m = K.pbr(name + "m", col, .4, sss=.2, coat=.3)
    K.tube("ls", [(0, 0, 0), (.05, .02, .5), (-.02, 0, 1.0)], .03, m, R)
    arms = [(K.tube("la", [(0, 0, 0)] * 5, .030, m, R, (1.2, 1.1, 1, .7, .2)), 2 * PI * k / n) for k in range(n)]
    return R, arms


def lily_move(S, t, ph):
    for o, a in S[1]:
        g = .5 + .16 * math.sin(t * 2.2 + ph + a)
        pts(o, [(-.02 + g * q * math.cos(a) * (1 - .25 * q), g * q * math.sin(a) * (1 - .25 * q), 1.0 + .62 * math.sin(q * 1.9)) for q in (0, .3, .6, .85, 1.1)])


def brittle(name, col, col2):
    """Brittle star, five long arms, 1.6 across."""
    R = K.empty(name)
    m = K.pbr(name + "m", col, .4, col2=col2, cscale=9, bump=.3, bscale=18, coat=.4)
    K.prim("uv_sphere", "bs", m, R, loc=(0, 0, .09), scale=(.17, .17, .08), segments=40, ring_count=20)
    return R, [(K.tube("ba", [(0, 0, 0)] * 6, .045, m, R, (1.3, 1.1, .9, .7, .5, .15)), 2 * PI * k / 5 + .3) for k in range(5)]


def brittle_move(S, t, ph, up=0.):
    for o, a in S[1]:
        pts(o, [(q * .85 * math.cos(a + .30 * math.sin(t * 2 + ph + q * 3)), q * .85 * math.sin(a + .30 * math.sin(t * 2 + ph + q * 3)),
                 .09 + (.6 * up + .10) * q * q + .05 * math.sin(t * 3 + a + q * 4) * q) for q in (0, .2, .4, .6, .8, 1.)])
