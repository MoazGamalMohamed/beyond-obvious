"""Big sea animals for film 1 (made from scratch): the sperm whale, the squid, sound rings."""
import math
import random

import bpy
import kit as K
import numpy as np
from mathutils import Vector, noise

PI = math.pi
lerp = K.lerp


def loft(name, rings, mat, parent=None, cap=True):
    """Skin over a list of rings (lists of points, same length)."""
    n = len(rings[0])
    v = [p for r in rings for p in r]
    f = [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for j in range(len(rings) - 1) for i in range(n)]
    if cap:
        f += [tuple(range(n))[::-1], tuple((len(rings) - 1) * n + i for i in range(n))]
    return K.mesh(name, v, f, mat, parent)


def curve(xs, ys, x):
    """Smooth interpolation through a table."""
    return float(np.interp(x, xs, ys)) if len(xs) < 3 else float(_pchip(xs, ys, x))


def _pchip(xs, ys, x):
    x = min(max(x, xs[0]), xs[-1])
    i = max(0, min(len(xs) - 2, int(np.searchsorted(xs, x) - 1)))
    d = [(ys[k + 1] - ys[k]) / (xs[k + 1] - xs[k]) for k in range(len(xs) - 1)]
    m = [d[0]] + [0 if d[k - 1] * d[k] <= 0 else 2 * d[k - 1] * d[k] / (d[k - 1] + d[k]) for k in range(1, len(d))] + [d[-1]]
    h = xs[i + 1] - xs[i]
    q = (x - xs[i]) / h
    return ((1 + 2 * q) * (1 - q) ** 2 * ys[i] + q * (1 - q) ** 2 * h * m[i] + q * q * (3 - 2 * q) * ys[i + 1] + q * q * (q - 1) * h * m[i + 1])


def whale(name="whale"):
    """Sperm whale, 16 units long (1 unit = 1 m), nose at y = -8, looking to -y. Returns a dict; bend it with swim_whale()."""
    R = K.empty(name)
    skin = K.pbr("w_skin", (.055, .075, .115), .38, bump=.55, bscale=1.6, col2=(.13, .17, .23), cscale=.55, coat=.35)
    pale = K.pbr("w_pale", (.55, .53, .50), .45, coat=.3, bump=.2, bscale=5, sss=.1)
    gum = K.pbr("w_gum", (.75, .30, .30), .4, coat=.5)
    ivory = K.pbr("w_tooth", (.95, .88, .70), .25, coat=.5)
    ys = [-8.0, -7.92, -7.6, -6.5, -4.5, -3.0, -1.0, 1.5, 4.0, 5.8, 7.0, 7.6]
    top = [.25, .85, 1.32, 1.55, 1.58, 1.45, 1.52, 1.42, .98, .62, .36, .20]
    bot = [-.25, -.62, -.86, -.92, -.90, -1.20, -1.52, -1.38, -.88, -.50, -.28, -.16]
    wid = [.22, .70, 1.02, 1.18, 1.16, 1.20, 1.42, 1.22, .74, .36, .17, .11]
    N, J = 120, 230
    rings = []
    for j in range(J + 1):
        u = j / J
        y = -8 + 15.6 * (u ** 1.15)
        t, b, w = (_pchip(ys, q, y) for q in (top, bot, wid))
        c, h = (t + b) / 2, (t - b) / 2
        box = .62 if y < -4.5 else lerp(.62, 1.0, K.ease((y + 4.5) / 2.5))             # the head is a box, the body is round
        r = []
        for i in range(N):
            a = 2 * PI * i / N
            ca, sa = math.cos(a), math.sin(a)
            x = w * math.copysign(abs(ca) ** box, ca)
            z = c + h * math.copysign(abs(sa) ** box, sa)
            if 3.0 < y < 6.8 and sa > .8:                                              # knuckles along the tail
                z += .16 * max(0, math.sin((y - 3.0) * 4.1)) ** 2 * (sa - .8) / .2 * (1 - (y - 3) / 5)
            if y > -3.6:                                                                # prune-like folds behind the head
                k = K.ease((y + 3.6) / 1.5) * (1 - K.ease((y - 3.5) / 2.5))
                x *= 1 + .022 * k * math.sin(z * 9 + 2.2 * noise.noise(Vector((y * .8, z, 0)))) * (abs(ca) > .25)
            r.append((x, y, z))
        rings.append(r)
    K.keep(loft("w_body", rings, skin, R), lambda c: True)
    # hump
    K.prim("uv_sphere", "w_hump", skin, R, loc=(0, 2.9, 1.18), scale=(.20, .85, .36), segments=48, ring_count=24)
    # lower jaw: long, thin, with teeth; it hinges at y = -3.4
    jaw = K.empty("w_jaw", (0, -3.5, -.86), R)
    jr = []
    for j in range(41):
        q = j / 40
        w, h = .58 * (1 - q) ** .7 + .13, .20 * (1 - q) + .10
        if q > .96:
            w, h = w * .75, h * .7
        jr.append([(w * math.cos(2 * PI * i / 32), -3.7 * q, -.10 * math.sin(q * PI) + h * math.sin(2 * PI * i / 32) - .06) for i in range(32)])
    loft("w_j", jr, pale, jaw)
    K.prim("cube", "w_gum", gum, jaw, loc=(0, -1.9, .07), scale=(.13, 1.62, .05), bevel=.05, size=2)
    for s in (-1, 1):
        for k in range(17):
            q = .16 + .80 * k / 16
            K.prim("cone", "w_t", ivory, jaw, loc=(s * (.36 * (1 - q) ** .7 + .10), -3.7 * q, .17), rot=(0, s * .18, 0), radius1=.055, radius2=.012, depth=.24, vertices=16)
    K.prim("cube", "w_pal", pale, R, loc=(0, -5.5, -.88), scale=(.36, 1.9, .06), bevel=.05, size=2)                 # white upper lip
    # flippers
    fl = []
    for s in (-1, 1):
        F = K.empty("w_fl.%d" % s, (s * 1.18, -2.4, -.78), R)
        n, m = 26, 20
        rr = []
        for j in range(n + 1):
            q = j / n
            c = .62 * math.sqrt(max(0, 1 - (q * 1.02 - .1) ** 2 / .86)) if q < 1 else .02
            rr.append([(s * 1.75 * q, .35 * q * q + c * math.cos(2 * PI * i / m), -.30 * q + (.13 * (1 - q) + .02) * math.sin(2 * PI * i / m)) for i in range(m)])
        loft("w_f", rr, skin, F)
        fl.append(F)
    # tail flukes, 4.4 wide
    T = K.empty("w_tail", (0, 7.45, .02), R)
    for s in (-1, 1):
        rr = []
        for j in range(37):
            q = j / 36
            c0 = -.55 + 1.05 * q ** 1.4                       # leading edge sweeps back
            c1 = .62 + .55 * q ** 1.6 - .28 * math.exp(-((q - .0) / .12) ** 2) + .02 * math.sin(q * 40)
            mid, hw = (c0 + c1) / 2, max(.015, (c1 - c0) / 2 * (1 - q ** 6))
            rr.append([(s * 2.25 * q, mid + hw * math.cos(2 * PI * i / 24), (.11 * (1 - q) + .02) * math.sin(2 * PI * i / 24)) for i in range(24)])
        loft("w_fk", rr, skin, T)
    # eyes: small, low, far back; lids can close
    eyes = []
    for s in (-1, 1):
        E = K.empty("w_eye.%d" % s, (s * 1.17, -3.35, -.62), R)
        E.rotation_euler = (0, 0, s * PI / 2)                 # the eye looks out along its own -y
        K.prim("uv_sphere", "w_lid", skin, E, loc=(0, .10, 0), scale=(.27, .16, .19), segments=48, ring_count=24)
        K.prim("uv_sphere", "w_e", K.pbr("w_eb", (.03, .015, .01), .03, coat=1.), E, loc=(0, .0, 0), scale=(.115, .09, .10), segments=48, ring_count=24)
        eyes.append(E)
    # old scars from squid suckers around the mouth
    rnd = random.Random(5)
    sc = K.pbr("w_scar", (.34, .38, .42), .5)
    for k in range(26):
        s = rnd.choice((-1, 1))
        y, z = rnd.uniform(-7.4, -4.4), rnd.uniform(-.55, .75)
        w = _pchip(ys, wid, y)
        r = rnd.uniform(.05, .12)
        K.prim("torus", "w_sc", sc, R, loc=(s * (w * (1 - .02 * z * z) + .002), y, z), rot=(0, PI / 2, 0), major_radius=r, minor_radius=.009, major_segments=28, minor_segments=8)
    return dict(root=R, jaw=jaw, fl=fl, tail=T, eyes=eyes)


def bendable(w):
    """Join the whale into one mesh that swim_whale() can bend (jaw open angle fixed at this moment)."""
    return K.fuse(w["root"])


def swim_whale(f, ph, amp=.55, turn=0.):
    """Tail beats up and down (whales), not sideways (fish). turn bends the whole body sideways."""
    o, r = f
    k = np.clip((r[:, 1] + 3.5) / 11.0, 0, 1) ** 2
    w = r.copy()
    w[:, 2] += amp * k * 2.0 * np.sin(ph - r[:, 1] * .22)
    w[:, 2] += .05 * np.sin(ph + 1.2) * np.clip((-3.5 - r[:, 1]) / 4.5, 0, 1)
    w[:, 0] += turn * (r[:, 1] / 8) ** 2
    s = np.abs(r[:, 0]) > 1.35
    fl = s & (r[:, 1] > -3.4) & (r[:, 1] < -1.0)
    w[fl, 2] += .28 * np.sin(ph * .5) * (np.abs(r[fl, 0]) - 1.35)
    o.data.vertices.foreach_set("co", w.astype(np.float32).ravel())
    o.data.update()


def big_eye(size=1.):
    """The whale's eye seen from very near, looking to +y (into the cabin): folds of skin, wet dark eye, golden ring. Returns (root, lids, ball)."""
    R = K.empty("beye")
    skin = K.pbr("be_s", (.05, .075, .12), .36, bump=.8, bscale=5, col2=(.12, .16, .23), cscale=1.4, coat=.5)
    n = 200

    def h(x, y):                                              # wall of skin with folds around the eye
        d = math.hypot(x / 1.45, y / 1.0)
        z = -.75 * max(0, 1 - d) ** .6 if d < 1 else 0
        z += .10 * math.sin(d * 13 + 1.6 * noise.noise(Vector((x * 1.4, y * 1.4, 0)))) * math.exp(-.7 * abs(d - 1.35)) * (d > .95)
        return z + .10 * noise.noise(Vector((x * .8, y * .8, 3))) - .035 * (x * x + y * y) * .4
    W = K.terrain("be_w", skin, (9, 9), n, h, R)
    W.rotation_euler = (-PI / 2, 0, 0)                        # its height points to +y
    ball = K.empty("be_ball", (0, -.62, 0), R)
    K.prim("uv_sphere", "be_b", K.pbr("be_wh", (.20, .12, .09), .06, coat=1.), ball, scale=(.92, .92, .92), segments=96, ring_count=64)
    iris = K.pbr("be_i", (.70, .28, .03), .12, coat=1., bump=.5, bscale=16, col2=(.20, .05, .01), cscale=7, emit=(1, .35, .05), es=.12)
    K.prim("uv_sphere", "be_ir", iris, ball, loc=(0, .18, 0), scale=(.72, .765, .72), segments=96, ring_count=48)
    K.prim("uv_sphere", "be_p", K.pbr("be_pu", (.002, .002, .004), .02, coat=1.), ball, loc=(0, .30, 0), scale=(.52, .665, .36), segments=64, ring_count=32)
    K.prim("uv_sphere", "be_co", K.pbr("be_c", (1, 1, 1), .0, coat=1., alpha=.06), ball, loc=(0, .10, 0), scale=(.80, .93, .80), segments=64, ring_count=32)
    lids = []
    for s in (-1, 1):
        L = K.empty("be_l.%d" % s, (0, -.62, 0), R)
        o = K.prim("uv_sphere", "be_lid", skin, L, scale=(1.42, 1.06, 1.06), segments=96, ring_count=64)
        K.keep(o, lambda c, s=s: c.z * s > .0 and c.y > -.35)
        rim = [(1.42 * math.cos(q * PI / 14) * 1.0, 1.06 * math.sin(q * PI / 14), 0) for q in range(15)]
        K.tube("be_rim", rim, .055, skin, L)
        lids.append(L)
    R.scale = (size,) * 3
    return R, lids, ball


def lids(e, open_):
    """open_ 0 = shut, 1 = wide."""
    e[1][1].rotation_euler = (.62 * open_, 0, 0)
    e[1][0].rotation_euler = (-.55 * open_, 0, 0)


def squid_pts(n=2600, seed=2):
    """Points on a squid about 6 units long, mantle tip at +x, arms to -x: for the picture made of echoes."""
    rnd = random.Random(seed)
    P = []
    for _ in range(int(n * .42)):                             # mantle
        u, a = rnd.random(), rnd.uniform(0, 2 * PI)
        r = .62 * math.sin(PI * min(1, .18 + .80 * (1 - u) ** .8) * .5) * (1 - u ** 5)
        P.append((3.0 * u, r * math.cos(a), r * math.sin(a)))
    for _ in range(int(n * .16)):                             # fins
        u, s = rnd.random(), rnd.choice((-1, 1))
        v = rnd.random() ** .6
        P.append((1.7 + 1.35 * u, s * (.18 + 1.05 * v * math.sin(PI * u)), .02 * math.sin(9 * u)))
    for _ in range(int(n * .10)):                             # head + eyes
        a, b = rnd.uniform(0, 2 * PI), rnd.uniform(-1, 1)
        q = math.sqrt(1 - b * b)
        P.append((-.30 + .36 * b, .40 * q * math.cos(a), .36 * q * math.sin(a)))
    for k in range(8):                                        # arms
        a = 2 * PI * k / 8 + .2
        ph = rnd.uniform(0, 6)
        for _ in range(int(n * .026)):
            q = rnd.random()
            r = .20 + .34 * q
            P.append((-.6 - 2.0 * q, r * math.cos(a) + .16 * math.sin(ph + q * 5), r * math.sin(a) + .16 * math.cos(ph + q * 4)))
    for s in (-1, 1):                                         # two long tentacles
        for _ in range(int(n * .055)):
            q = rnd.random()
            club = .13 * (q > .86)
            P.append((-.6 - 4.2 * q, s * (.15 + .5 * math.sin(q * 2.6)) + rnd.uniform(-club, club), .25 * math.sin(q * 5 + s) + rnd.uniform(-club, club)))
    return P


def ring_mat(name, col, es):
    m = K.pbr(name, col, .5, emit=col, es=es)
    return m


def squid(name="squid", col=(.85, .12, .05), col2=(1, .45, .20)):
    """A solid cartoon squid (about 6 units, tip +x). Returns (root, arm curves)."""
    R = K.empty(name)
    sk = K.pbr(name + "s", col, .25, coat=.9, col2=col2, cscale=2.2, sss=.25, bump=.1, bscale=6)
    rr = []
    for j in range(61):
        u = j / 60
        r = max(.01, .62 * math.sin(PI * min(1, .18 + .80 * (1 - u) ** .8) * .5) * (1 - u ** 5))
        rr.append([(3.0 * u - .1, r * math.cos(2 * PI * i / 48), r * math.sin(2 * PI * i / 48)) for i in range(48)])
    loft("sq_m", rr, sk, R)
    for s in (-1, 1):
        rr = []
        for j in range(31):
            u = j / 30
            w = 1.10 * math.sin(PI * u) + .02
            rr.append([(1.65 + 1.38 * u, s * (.10 + w * (.5 + .5 * math.cos(2 * PI * i / 20))), .045 * math.sin(2 * PI * i / 20)) for i in range(20)])
        loft("sq_f", rr, sk, R)
    K.prim("uv_sphere", "sq_h", sk, R, loc=(-.30, 0, 0), scale=(.44, .42, .38), segments=48, ring_count=32)
    wh, bk = K.pbr("sq_w", (.95, .92, .85), .1, coat=1.), K.pbr("sq_b", (.005, .005, .01), .05, coat=1.)
    for s in (-1, 1):
        K.prim("uv_sphere", "sq_e", wh, R, loc=(-.34, s * .34, .10), scale=(.21, .16, .21), segments=40, ring_count=24)
        K.prim("uv_sphere", "sq_p", bk, R, loc=(-.36, s * .465, .11), scale=(.10, .06, .12), segments=32, ring_count=20)
    arms = []
    rnd = random.Random(3)
    for k in range(10):
        a = 2 * PI * k / 8 + .2 if k < 8 else (0 if k == 8 else PI)
        L = 2.0 if k < 8 else 3.9
        o = K.tube("sq_a", [(-.5 - L * q / 7, (.20 + .05 * q) * math.cos(a), (.20 + .05 * q) * math.sin(a)) for q in range(8)], .085 if k < 8 else .05, sk, R,
                   (1.2, 1.1, 1, .85, .7, .5, .3, .1) if k < 8 else (1, .9, .8, .8, .8, .8, 1.7, .6))
        arms.append((o, a, L, rnd.uniform(0, 6)))
    return R, arms


def wave_squid(S, t, amp=1.):
    for o, a, L, ph in S[1]:
        for q, b in enumerate(o.data.splines[0].bezier_points):
            r = .20 + (.05 + .035 * math.sin(t * 2 + ph)) * q
            b.co = (-.5 - L * q / 7, r * math.cos(a) + amp * .035 * q * math.sin(t * 3 + ph - q * .8), r * math.sin(a) + amp * .035 * q * math.cos(t * 2.6 + ph - q * .7))
            b.handle_left_type = b.handle_right_type = "AUTO"
