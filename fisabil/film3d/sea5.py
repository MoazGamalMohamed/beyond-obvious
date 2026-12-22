"""Animals of the vents: the iron snail, the yeti crab, the Pompeii worm, giant tubeworms, the shrimp with eyes on its back."""
import math
import random

import bpy
import kit as K
import numpy as np
from mathutils import Matrix, Vector

PI = math.pi


def eyes(E, s, dx, y, z, mat=None):
    """A pair of cartoon eyes; returns their empties (scale z = blink)."""
    wh, bk = K.pbr("5w", (1, 1, 1), .08, coat=1., emit=(1, 1, 1), es=.12), K.pbr("5k", (.01, .01, .02), .04, coat=1.)
    out = []
    for q in (-1, 1):
        e = K.empty("ey", (q * dx, y, z), E)
        K.prim("uv_sphere", "ew", wh, e, scale=(s, s * .7, s * 1.12), segments=40, ring_count=28)
        p = K.empty("pu", (0, -s * .55, 0), e)
        K.prim("uv_sphere", "ep", bk, p, scale=(s * .46, s * .24, s * .54), segments=28, ring_count=20)
        K.prim("uv_sphere", "eg", wh, p, loc=(s * .14, -s * .2, s * .2), scale=(s * .12, s * .07, s * .12), segments=16, ring_count=10)
        out.append((e, p))
    return out


def look(E, x, z, s, blink=9., wide=0.):
    c = 1. if not 0 <= blink < .18 else max(.06, abs(1 - blink / .09))
    for e, p in E:
        e.scale = (1 + .12 * wide, 1, (1 + .2 * wide) * c)
        p.location = (x * s * .42, -s * .55 + .12 * s * abs(x), z * s * .42)


def snail(name="snail"):
    """The scaly-foot snail: black iron shell, a foot covered in overlapping iron plates. Faces -y, about 1.5 long, 1.3 tall."""
    R = K.empty(name)
    iron = K.pbr("n_i", (.05, .055, .065), .22, 1., bump=.25, bscale=9, col2=(.30, .20, .10), cscale=2.)
    scale_ = K.pbr("n_s", (.20, .21, .24), .20, 1., bump=.2, bscale=14, col2=(.50, .36, .18), cscale=3.)
    skin = K.pbr("n_k", (.72, .28, .20), .35, coat=.6, sss=.3)
    S = K.empty("shell", (0, .30, .62), R)
    n, m = 40, 210                                             # a coiled tube that grows: the shell
    v = []
    for j in range(m + 1):
        q = j / m
        a = q * 2 * PI * 2.6
        g = math.exp(1.75 * (q - 1))
        cr, tr = .46 * g, .40 * g
        cx, cz, cy = cr * math.cos(a - 1.2), cr * math.sin(a - 1.2), .42 * (1 - g)
        for i in range(n):
            b = 2 * PI * i / n
            rr = tr * (1 + .035 * math.sin(a * 26)) * (1 + .10 * math.exp(-60 * (1 - q)))
            u = rr * math.cos(b)
            v.append((cy + rr * math.sin(b) * 1.05, (cx + u * math.cos(a - 1.2)), cz + u * math.sin(a - 1.2)))
    f = [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for j in range(m) for i in range(n)]
    o = K.mesh("coil", v, f, iron, S)
    o.location = (-.10, 0, 0)
    F = K.empty("foot", (0, 0, 0), R)
    K.prim("uv_sphere", "ft", skin, F, loc=(0, .05, .17), scale=(.36, .72, .17), segments=64, ring_count=36)
    me = None
    plates = []
    for row in range(5):
        for k in range(30):
            a = 2 * PI * (k + .5 * (row % 2)) / 30
            r_ = 1 - .07 * row
            x, y = .39 * r_ * math.cos(a), .05 + .76 * r_ * math.sin(a)
            if me is None:
                q = K.prim("uv_sphere", "pl", scale_, F, segments=20, ring_count=12)
                me = q.data
            else:
                q = K.link(bpy.data.objects.new("pl", me), F)
            q.location = (x, y, .05 + .058 * row)
            q.scale = (.028, .080, .060)
            q.rotation_euler = (0, -.55 + .10 * row, math.atan2(.39 * math.sin(a), .76 * math.cos(a)))
            plates.append((q, row, a))
    H = K.empty("nhead", (0, -.62, .30), R)
    K.prim("uv_sphere", "hd", skin, H, loc=(0, -.02, .10), scale=(.20, .22, .20), segments=48, ring_count=32)
    hel = K.prim("uv_sphere", "hel", scale_, H, loc=(0, .0, .14), scale=(.225, .24, .215), segments=48, ring_count=32)
    K.keep(hel, lambda c: c.z > .15)
    for s in (-1, 1):
        K.tube("tn", [(s * .10, -.10, .02), (s * .20, -.26, .0), (s * .24, -.38, .06)], .030, skin, H, (1, .7, .3))
    E = eyes(H, .075, .085, -.19, .15)
    mo = K.prim("uv_sphere", "mo", K.pbr("n_m", (.10, .01, .01), .3, coat=.6), H, loc=(0, -.235, .02), scale=(.045, .02, .012), segments=20, ring_count=14)
    return dict(root=R, shell=S, foot=F, head=H, eyes=E, plates=plates, mouth=mo)


def snail_move(N, t, walk=0., look_=(0, 0), wide=0., blink=9., tuck=0., proud=0., talk=0.):
    q = math.sin(t * 3.2)
    N["shell"].rotation_euler = (.05 * q * walk - .10 * proud, .05 * math.sin(t * 1.6) * (.3 + walk), 0)
    N["shell"].location.z = .62 + .02 * q * walk + .05 * proud
    N["foot"].scale = (1 + .03 * q * walk, 1 - .05 * q * walk, 1 + .06 * q * walk)
    N["head"].location = (0, -.62 + .42 * tuck - .04 * proud, .30 + .13 * proud - .06 * tuck + .012 * math.sin(t * 2))
    N["head"].rotation_euler = (-.20 * proud, 0, .10 * math.sin(t * 1.3))
    N["mouth"].scale = (.045, .02, .010 + .035 * talk)
    for p, row, a in N["plates"]:
        p.rotation_euler.y = -.55 + .10 * row - .30 * proud * (row > 1) + .08 * math.sin(t * 5 + a * 3 - row) * walk
    look(N["eyes"], *look_, .075, blink, wide)


def yeti(name="yeti", seed=1, col=(.93, .90, .80)):
    """The yeti crab: pale shell, two long arms thick with silky hair. Faces -y, body at z .55, about 1.6 wide."""
    rnd = random.Random(seed)
    R = K.empty(name)
    B = K.empty("yb", (0, 0, .52), R)
    sh = K.pbr("y_s", col, .3, coat=.7, sss=.25, bump=.04, bscale=14)
    pk = K.pbr("y_p", (.96, .56, .40), .35, coat=.6, sss=.3)
    hair = K.pbr("y_h", (.98, .82, .42), .55, sss=.2, coat=.2)
    K.prim("uv_sphere", "yc", sh, B, scale=(.36, .30, .20), segments=64, ring_count=40)
    K.prim("uv_sphere", "ya", sh, B, loc=(0, .30, -.03), scale=(.24, .20, .12), segments=48, ring_count=30)
    for k in range(3):
        K.prim("torus", "yr", pk, B, loc=(0, .24 + .09 * k, -.02), rot=(PI / 2, 0, 0), major_radius=.20 - .04 * k, minor_radius=.012, major_segments=48).scale = (1, .55, 1)
    E = eyes(B, .070, .10, -.27, .08)
    K.tube("ym", [(-.06, -.300, -.04), (0, -.310, -.062), (.06, -.300, -.04)], .010, K.pbr("y_k", (.05, .02, .02), .4), B)
    legs = []
    for s in (-1, 1):
        for i in range(3):
            L = K.empty("yl", (s * .30, -.10 + .16 * i, -.06), B)
            K.tube("yq", [(0, 0, 0), (s * .24, .02 * i, .14), (s * .42, .04 * i, -.10), (s * .50, .05 * i, -.45)], .036, sh, L, (1.1, 1, .8, .3))
            legs.append((L, s, i))
    hv, hf = [], []                                             # one tuft = a curved spike; many copies share it
    for j in range(6):
        q = j / 5
        for k in range(5):
            a = 2 * PI * k / 5
            hv.append((.010 * (1 - q) * math.cos(a) + .035 * q * q, .010 * (1 - q) * math.sin(a), .17 * q))
    hf = [(j * 5 + k, j * 5 + (k + 1) % 5, (j + 1) * 5 + (k + 1) % 5, (j + 1) * 5 + k) for j in range(5) for k in range(5)]
    tuft = K.mesh("tf", hv, hf, hair, None).data
    bpy.data.objects.remove(bpy.data.objects["tf"])
    A = []
    for s in (-1, 1):
        U = K.empty("yu%d" % s, (s * .30, -.16, .04), B)
        up = [(0, 0, 0), (s * .16, -.10, .10), (s * .34, -.20, .10)]
        K.tube("yv", up, .058, sh, U, (.9, 1.1, 1))
        F = K.empty("yf%d" % s, (s * .34, -.20, .10), U)
        K.tube("yw", [(0, 0, 0), (s * .05, -.10, .20), (s * .02, -.16, .44)], .064, sh, F, (1, 1.2, 1.1))
        C_ = K.empty("yc%d" % s, (s * .02, -.17, .46), F)
        c1 = K.tube("y1", [(0, 0, 0), (-s * .08, -.02, .12), (-s * .02, -.03, .25)], .042, pk, C_, (1.3, 1.1, .3))
        c2 = K.tube("y2", [(0, 0, 0), (s * .09, -.02, .10), (s * .05, -.03, .23)], .036, pk, C_, (1.3, 1.1, .3))
        for par, p0, p1, n in ((U, Vector((s * .05, -.03, .05)), Vector((s * .34, -.20, .10)), 70), (F, Vector((0, 0, .02)), Vector((s * .03, -.15, .42)), 130)):
            ax = (p1 - p0).normalized()
            for k in range(n):
                q = rnd.random()
                a = rnd.uniform(0, 2 * PI)
                side = ax.orthogonal().normalized()
                d = (Matrix.Rotation(a, 3, ax) @ side + ax * .35).normalized()
                o = K.link(bpy.data.objects.new("tf", tuft), par)
                o.location = p0.lerp(p1, q) + d * .045
                o.rotation_mode = "QUATERNION"
                o.rotation_quaternion = d.to_track_quat("Z", "X")
                o.scale = (1.2, 1.2, rnd.uniform(.7, 1.35))
        A.append((U, F, C_, s))
    return dict(root=R, body=B, eyes=E, legs=legs, arms=A)


def yeti_dance(Y, t, beat=2., amp=1., ph=0., look_=(0, 0), wide=0., blink=9., up=0.):
    """Rhythmic waving, arms left and right in turn (that is how the real one farms)."""
    p = 2 * PI * beat * t / 2 + ph
    Y["body"].location = (.10 * amp * math.sin(p), 0, .52 + .05 * amp * abs(math.sin(p)))
    Y["body"].rotation_euler = (.05 * amp * math.sin(2 * p), .13 * amp * math.sin(p), .10 * amp * math.sin(p))
    for U, F, C_, s in Y["arms"]:
        U.rotation_euler = (-.55 * up - .22 * amp * math.sin(p + s * .8), -s * (.18 + .30 * amp * math.sin(p) * s + .35 * up), 0)
        F.rotation_euler = (.20 * amp * math.cos(p), .45 * amp * math.sin(p + .7), 0)
        C_.rotation_euler = (0, .35 * amp * math.sin(p + 1.4), 0)
    for L, s, i in Y["legs"]:
        L.rotation_euler = (0, .10 * amp * math.sin(p + i), .12 * amp * math.sin(p * 1. + i * 2))
    look(Y["eyes"], *look_, .070, blink, wide)


def pompeii(name="pomp"):
    """The Pompeii worm: a head crowned with crimson gills and a back like a woolly grey carpet. Lies along +y from the head at the origin."""
    R = K.empty(name)
    n, m = 32, 90
    skin = K.pbr("p_s", (.80, .30, .22), .35, coat=.6, sss=.35, bump=.12, bscale=10)
    wool = K.pbr("p_w", (.86, .84, .76), .8, sss=.15)
    gill = K.pbr("p_g", (.90, .02, .04), .3, coat=.5, emit=(.7, .0, .02), es=.18, sss=.3)
    v = []
    for j in range(m + 1):
        q = j / m
        r = .19 * min(1, .55 + q * 5) * (1 - .55 * q ** 3) * (1 + .05 * math.sin(q * 120))
        for i in range(n):
            a = 2 * PI * i / n
            v.append((r * math.cos(a), 2.2 * q, r * .85 * math.sin(a)))
    f = [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for j in range(m) for i in range(n)]
    K.mesh("pb", v, f, skin, R)
    K.prim("uv_sphere", "ph", skin, R, scale=(.17, .15, .16), segments=40, ring_count=28)
    rnd = random.Random(3)
    t0 = K.prim("cone", "wl", wool, None, radius1=.012, radius2=.001, depth=.17, vertices=5).data
    bpy.data.objects.remove(bpy.data.objects["wl"])
    for k in range(620):
        q, a = rnd.uniform(.05, .95), rnd.uniform(.25, PI - .25)
        r = .19 * (1 - .55 * q ** 3)
        d = Vector((math.cos(a), .5, math.sin(a))).normalized()
        o = K.link(bpy.data.objects.new("wl", t0), R)
        o.location = (r * math.cos(a) + d.x * .05, 2.2 * q + d.y * .05, r * .85 * math.sin(a) + d.z * .05)
        o.rotation_mode = "QUATERNION"
        o.rotation_quaternion = d.to_track_quat("Z", "X")
        o.scale = (1, 1, rnd.uniform(.7, 1.3))
    G = []
    for s in (-1, 1):
        for k in range(4):
            a = .35 + .36 * k
            g = K.empty("gl", (s * .08, .04, .10), R)
            b = Vector((s * math.sin(a) * .55, -.02 - .10 * k, .46 * math.cos(a) + .05))
            K.tube("gs", [(0, 0, 0), b * .5 + Vector((0, 0, .05)), b], .020, gill, g, (1, .8, .4))
            for i in range(9):
                p = b * (.25 + .085 * i)
                for w in (-1, 1):
                    K.tube("gb", [p, p + Vector((w * .05, -.05, .035)), p + Vector((w * .075, -.09, .02))], .0075, gill, g, (1, .8, .3))
            G.append((g, s, k))
    E = eyes(R, .062, .075, -.12, .05)
    mo = K.prim("uv_sphere", "mo", K.pbr("p_m", (.10, .01, .01), .3), R, loc=(0, -.150, -.055), scale=(.035, .012, .010), segments=20, ring_count=14)
    return dict(root=R, gills=G, eyes=E, mouth=mo)


def pomp_move(P, t, look_=(0, 0), wide=0., blink=9., talk=0., open_=1.):
    for g, s, k in P["gills"]:
        g.rotation_euler = (.10 * math.sin(t * 2.2 + k) - .5 * (1 - open_), s * (.12 * math.sin(t * 1.8 + k * .8) - .5 * (1 - open_)), 0)
        g.scale = (lerp1(.35, 1, open_),) * 3
    P["mouth"].scale = (.035, .012, .010 + .03 * talk)
    look(P["eyes"], *look_, .062, blink, wide)


def lerp1(a, b, u):
    return a + (b - a) * u


def tubeworms(n, box, seed=1, h=(1.2, 2.4), parent=None, r=.060):
    """A bed of giant tubeworms: white tubes, crimson plumes that vanish in a blink. [(plume, base height, phase, place)]"""
    rnd = random.Random(seed)
    R = K.empty("riftia", (0, 0, 0), parent)
    tm = K.pbr("r_t", (.90, .86, .76), .45, coat=.35, bump=.12, bscale=12, col2=(.70, .60, .46), cscale=1.4, sss=.15)
    red = K.pbr("r_p", (.86, .006, .015), .28, coat=.7, emit=(.8, .0, .01), es=.16, sss=.35, bump=.5, bscale=26)
    col = K.pbr("r_c", (.98, .93, .86), .3, coat=.6, sss=.3)
    v, f = [], []                                              # the plume: hundreds of fine red leaves on both sides of a pale core
    pr = random.Random(seed + 77)
    for j in range(34):
        q = j / 33
        ln = 2.0 * math.sin(PI * min(1, .16 + .80 * q)) ** .7 * (1 - .30 * q) + .12
        for i in range(22):
            a = 2 * PI * (i + .5 * (j % 2)) / 22 + pr.uniform(-.09, .09)
            ln_ = ln * (.55 + .45 * abs(math.cos(a))) * pr.uniform(.86, 1.08)
            ca, sa, w, b0 = math.cos(a), math.sin(a), .085, len(v)
            for g in range(5):                                  # one leaf: out, then up
                e_ = g / 4
                r_, z_ = .10 + ln_ * math.sin(e_ * 1.25) / .95, 5.6 * q + ln_ * .95 * e_ ** 1.9
                ww = w * (1 - .75 * e_)
                v += [(r_ * ca - ww * sa, r_ * sa + ww * ca, z_), (r_ * ca, r_ * sa, z_ + .06), (r_ * ca + ww * sa, r_ * sa - ww * ca, z_)]
            f += [(b0 + 3 * g + c, b0 + 3 * g + c + 1, b0 + 3 * g + c + 4, b0 + 3 * g + c + 3) for g in range(4) for c in range(2)]
    pm = K.mesh("pm", v, f, red, None)
    me = pm.data
    bpy.data.objects.remove(pm)
    out = []
    for i in range(n):
        x, y = rnd.uniform(*box[0]), rnd.uniform(*box[1])
        hh = rnd.uniform(*h)
        lx, ly = rnd.uniform(-.22, .22), rnd.uniform(-.16, .12)
        rr = r * rnd.uniform(.85, 1.2)
        top = Vector((x + lx * hh, y + ly * hh, hh))
        K.tube("tb", [(x, y, -.3), (x + lx * hh * .3 + rnd.uniform(-.08, .08), y + ly * hh * .3, hh * .45), top], rr, tm, R, (.8, .95, 1.12))
        K.prim("torus", "co", col, R, loc=top, major_radius=rr * 1.05, minor_radius=rr * .28, major_segments=32, minor_segments=12)
        e = K.empty("pe", top, R)
        e.rotation_euler = (-ly * 1.2 + rnd.uniform(-.1, .1), lx * 1.2 + rnd.uniform(-.1, .1), rnd.uniform(0, PI))
        o = K.link(bpy.data.objects.new("pm", me), e)
        s = rr * rnd.uniform(1.05, 1.35)
        o.scale = (s, s, s * rnd.uniform(1.0, 1.45))
        out.append((e, o, rnd.uniform(0, 7), Vector((x, y, 0)), o.scale.copy()))
    return R, out


def worm_sway(W, t, out=None, amp=.05):
    """out = function(place, phase) -> 0 hidden .. 1 fully out."""
    for e, o, ph, p, s in W:
        q = 1. if out is None else out(p, ph)
        o.scale = (s.x * (.55 + .45 * q), s.y * (.55 + .45 * q), max(1e-4, s.z * q))
        o.rotation_euler = (amp * math.sin(t * 1.5 + ph), amp * math.cos(t * 1.2 + ph), 0)
        o.hide_render = q < .02


def shrimp(name="shr", col=(.96, .80, .68)):
    """The vent shrimp: no eyes on its face, a glowing organ on its back. Faces -y, about 1 long."""
    R = K.empty(name)
    sh = K.pbr("s_s", col, .18, coat=.9, sss=.35, alpha=.92)
    pk = K.pbr("s_p", (.95, .36, .22), .3, coat=.6, sss=.3)
    org = K.pbr("s_o", (.95, .65, .95), .15, coat=1., emit=(1., .45, .75), es=1.6)
    K.prim("uv_sphere", "sc", sh, R, loc=(0, -.12, 0), scale=(.155, .30, .165), segments=56, ring_count=36)
    for k in range(6):
        q = k / 5
        K.prim("uv_sphere", "sg", sh, R, loc=(0, .14 + .13 * k, -.015 - .16 * q * q), scale=(.14 * (1 - .45 * q), .105, .145 * (1 - .45 * q)), rot=(-.5 * q, 0, 0), segments=40, ring_count=26)
    for a in (-.5, 0, .5):
        K.prim("uv_sphere", "sf", pk, R, loc=(.13 * math.sin(a), .93, -.23), rot=(-.4, 0, a), scale=(.045, .13, .014), segments=24, ring_count=14)
    for s in (-1, 1):                                           # the eye organ: two pink ribbons joined in a V on the back
        K.tube("so", [(s * .035, -.32, .130), (s * .065, -.15, .162), (s * .045, .06, .160)], .034, org, R, (.7, 1.2, .8))
        K.tube("an", [(s * .04, -.42, .03), (s * .14, -.72, .16), (s * .34, -.95, .12)], .008, pk, R, (1, .8, .3))
        K.tube("ab", [(s * .03, -.42, .0), (s * .10, -.62, -.02), (s * .16, -.80, -.12)], .007, pk, R, (1, .8, .3))
    legs = []
    for s in (-1, 1):
        for i in range(5):
            L = K.empty("sl", (s * .08, -.28 + .10 * i, -.11), R)
            K.tube("sq", [(0, 0, 0), (s * .09, -.03, -.07), (s * .06, -.05, -.19)], .012, pk, L, (1, .9, .4))
            legs.append((L, s, i))
        for i in range(4):
            L = K.empty("sl", (s * .05, .18 + .13 * i, -.13 - .03 * i), R)
            K.prim("uv_sphere", "sw", pk, L, loc=(0, .02, -.05), scale=(.018, .035, .06), segments=16, ring_count=10)
            legs.append((L, s, i + 5))
    K.tube("sm", [(-.035, -.410, -.035), (0, -.418, -.050), (.035, -.410, -.035)], .007, K.pbr("s_k", (.08, .01, .01), .3), R)
    return dict(root=R, legs=legs, organ=org)


def shrimp_move(Q, t, ph=0., sp=1.):
    for L, s, i in Q["legs"]:
        L.rotation_euler = (.45 * math.sin(t * 12 * sp + i * .9 + ph), 0, 0)
