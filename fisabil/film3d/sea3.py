"""Animals and things for scenes 6 to 9: the snailfish, water hands, the foam cup, foam cells, a thick steel ball cut open."""
import math
import random

import bpy
import kit as K
import numpy as np
import sea
from mathutils import Vector, noise

PI = math.pi
lerp, seg, ease = K.lerp, K.seg, K.ease


def snailfish(name="snail"):
    """The deepest fish on film: a pink see-through tadpole with a baby face. Faces -x, about 2.3 long. Bend it with K.swim-like snail_move()."""
    R = K.empty(name)
    skin = K.pbr("sn_skin", (1., .46, .50), .22, coat=.9, sss=.5, bump=.05, bscale=9, col2=(1., .66, .66), cscale=2.2, alpha=.90)
    fin = K.pbr("sn_fin", (1., .55, .60), .3, alpha=.42, coat=.4, emit=(1, .4, .5), es=.06)
    rib = K.pbr("sn_rib", (1., .74, .74), .4, sss=.4)
    xs = [0, .03, .09, .2, .33, .46, .6, .78, 1.]
    H = [.02, .13, .225, .30, .31, .24, .145, .065, .012]
    W = [.02, .15, .245, .30, .27, .185, .10, .042, .008]
    rr = []
    for j in range(73):
        u = (j / 72) ** 1.25
        h, w = sea.curve(xs, H, u), sea.curve(xs, W, u)
        z0 = -.05 * math.sin(PI * min(1, u * 1.6)) + .06 * u
        rr.append([(-.62 + 2.0 * u, w * math.cos(2 * PI * i / 56), z0 + h * math.sin(2 * PI * i / 56)) for i in range(56)])
    sea.loft("sn_b", rr, skin, R)
    org = K.pbr("sn_org", (.85, .12, .16), .4, sss=.4)
    K.prim("uv_sphere", "sn_o", org, R, loc=(.02, 0, -.10), scale=(.17, .13, .11), segments=32, ring_count=20)
    bk, wh = K.pbr("sn_eye", (.004, .004, .008), .02, coat=1.), K.pbr("sn_gl", (1, 1, 1), .1, emit=(1, 1, 1), es=1.2)
    blush = K.pbr("sn_bl", (1., .10, .20), .4, alpha=.45, sss=.3)
    for s in (-1, 1):
        K.prim("uv_sphere", "sn_e", bk, R, loc=(-.455, s * .195, .085), scale=(.046, .038, .048), segments=32, ring_count=20)
        K.prim("uv_sphere", "sn_g", wh, R, loc=(-.485, s * .222, .108), scale=(.012,) * 3, segments=16, ring_count=10)
        K.prim("uv_sphere", "sn_c", blush, R, loc=(-.40, s * .236, -.035), scale=(.05, .016, .035), segments=24, ring_count=16)
        K.fan("sn_p%d" % s, [(-.16, s * .24, -.02), (-.10, s * .23, -.17)], [(.24, s * .62, .10), (.30, s * .66, -.18), (.12, s * .50, -.44)], 13, fin, rib, R, .03)
        K.fan("sn_q%d" % s, [(-.30, s * .13, -.26), (-.24, s * .12, -.27)], [(-.20, s * .26, -.52), (-.08, s * .26, -.52)], 6, fin, rib, R, .02)
    lip = K.pbr("sn_lip", (.72, .07, .12), .25, coat=.8, sss=.2)
    pts = []
    for k in range(9):                                        # the smile lies on the front of the head
        a = lerp(-1.0, 1.0, k / 8)
        pts.append((-.605 + .135 * a * a * 1.05, .225 * a, -.085 + .055 * a * a))
    K.tube("sn_m", pts, .014, lip, R, [.55, .9, 1, 1.1, 1.1, 1.1, 1, .9, .55])
    for k in range(2):                                        # nostrils
        K.prim("uv_sphere", "sn_n", lip, R, loc=(-.602, (-1, 1)[k] * .045, .045), scale=(.008, .010, .010), segments=12, ring_count=8)
    for up in (1, -1):                                        # one long fin above and one below, down to the tip of the tail
        n = 60
        v, f = [], []
        for j in range(n + 1):
            u = .24 + .76 * j / n
            x = -.62 + 2.0 * u
            h = sea.curve(xs, H, u)
            z0 = -.05 * math.sin(PI * min(1, u * 1.6)) + .06 * u
            e = .17 * math.sin(PI * min(1, (j / n) ** .6 * .93 + .04)) ** .7
            v += [(x, 0, z0 + up * h * .9), (x + .05, 0, z0 + up * (h + e))]
        f = [(2 * j, 2 * j + 1, 2 * j + 3, 2 * j + 2) for j in range(n)]
        K.mesh("sn_r", v, f, fin, R)
        for j in range(3, n, 3):
            K.tube("sn_rr", [v[2 * j], v[2 * j + 1]], .0035, rib, R)
    root = R
    fu = K.fuse(root)
    return root, fu


def snail_move(fu, t, sp=5., amp=.17, squash=0.):
    """Eel-like tail, fins breathe. squash 0..1 presses the whole soft body sideways."""
    o, r = fu
    w = r.copy()
    k = np.clip((r[:, 0] + .05) / 1.45, 0, 1) ** 1.35
    w[:, 1] += amp * k * np.sin(sp * t - r[:, 0] * 3.4) + .02 * np.sin(sp * t)
    p = np.clip((np.abs(r[:, 1]) - .27) / .35, 0, 1) * (r[:, 0] < .5)
    w[:, 2] += p * .14 * np.sin(sp * .8 * t - np.abs(r[:, 1]) * 5)
    w[:, 1] *= 1 - .45 * squash
    w[:, 2] *= 1 + .32 * squash
    w[:, 0] *= 1 + .10 * squash
    o.data.vertices.foreach_set("co", w.astype(np.float32).ravel())
    o.data.update()


def water_hand(name, side=1, mat=None):
    """A giant hand made of water (soft blobs melted together). The palm looks to +x * side. About 5 tall."""
    mb = bpy.data.metaballs.new(name)
    mb.resolution, mb.render_resolution, mb.threshold = .16, .10, .35
    o = K.link(bpy.data.objects.new(name, mb))
    mb.materials.append(mat or K.pbr(name + "m", (.01, .16, .42), .04, coat=1., alpha=.62, emit=(.02, .30, .75), es=.35, bump=.25, bscale=1.3))

    def ball(x, y, z, r):
        e = mb.elements.new()
        e.co, e.radius = (x * side, y, z), r
    for y in (-.8, -.25, .3, .8):                             # palm
        for z in (-1.1, -.5, .1, .6):
            ball(-.15, y * (1 - .08 * abs(z)), z, .85)
    for k, (y, L) in enumerate(((-1.42, 1.7), (-.52, 2.15), (.40, 2.05), (1.30, 1.45))):       # fingers curl over the ball
        for j in range(8):
            q = j / 7
            a = 1.25 * q
            ball(-.15 + L * .62 * (1 - math.cos(a)), y * (1 + .10 * q), .9 + L * .78 * math.sin(a), .47 - .10 * q)
    for j in range(7):                                        # thumb
        q = j / 6
        ball(.0 + .95 * q, -1.15 - .55 * math.sin(q * 2.2), -.7 + .85 * q, .60 - .12 * q)
    for j in range(6):                                        # wrist flows away into the sea
        ball(-.25 - .16 * j, 0, -1.7 - .75 * j, 1.05 + .10 * j)
    return o


def foam_cup(name="cup", s=1.):
    """White foam cup with a face drawn by Ziad. Height 1, origin at the bottom. shrink with cup_squeeze()."""
    R = K.empty(name)
    R.scale = (s,) * 3
    wh = K.pbr(name + "w", (.93, .93, .90), .75, bump=.22, bscale=16, kind="voronoi", sss=.15)
    n, v, f = 96, [], []
    prof = [(0, 0), (.27, 0), (.285, .015), (.40, .94), (.425, .955), (.43, .98), (.415, 1.), (.39, .985), (.375, .95), (.265, .05), (0, .05)]
    fine = []
    for (r0, z0), (r1, z1) in zip(prof, prof[1:]):
        m = 26 if abs(z1 - z0) > .5 else 2
        fine += [(lerp(r0, r1, k / m), lerp(z0, z1, k / m)) for k in range(m)]
    fine.append(prof[-1])
    for r, z in fine:
        v += [(max(r, .001) * math.cos(2 * PI * i / n), max(r, .001) * math.sin(2 * PI * i / n), z) for i in range(n)]
    f = [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for j in range(len(fine) - 1) for i in range(n)]
    o = K.mesh(name + "o", v, f, wh, R)
    ink = K.pbr(name + "i", (.02, .12, .75), .5)
    rd = K.pbr(name + "r", (.92, .05, .07), .5)

    def on(a, z, up=.004):
        r = lerp(.285, .40, z / .94) + up
        return (r * math.sin(a), -r * math.cos(a), z)
    for q in (-1, 1):
        K.tube(name + "e", [on(q * .33 + .13 * math.cos(b), .62 + .075 * math.sin(b)) for b in [k * PI / 6 for k in range(13)]], .010, ink, R)
        K.prim("uv_sphere", name + "p", ink, R, loc=on(q * .33, .60), scale=(.026, .016, .034), segments=20, ring_count=12)
    K.tube(name + "s", [on(a, .40 - .11 * math.cos(a / .50 * PI / 2)) for a in [-.5 + k / 8 for k in range(9)]], .012, rd, R)
    fu = K.fuse(R)
    return R, fu


def cup_squeeze(fu, k, seed=3.):
    """k 0..1: crumples the wall a little (the size is set on the root)."""
    o, r = fu
    if "d" not in o:
        d = np.array([noise.noise(Vector((p[0] * 5, p[1] * 5, p[2] * 4 + seed))) for p in r], np.float32)
        _CUP[o.name] = d
        o["d"] = 1
    d = _CUP[o.name]
    w = r.copy()
    q = 1 + (.20 * d) * k
    w[:, 0] *= q
    w[:, 1] *= q
    w[:, 2] *= 1 - .10 * k + .06 * k * d
    o.data.vertices.foreach_set("co", w.astype(np.float32).ravel())
    o.data.update()


_CUP = {}


def thick_ball(r1=1.3, r0=1.06, open_=2.1, mats=None):
    """The steel ball with a slice taken out, so the thickness of the wall can be seen. The slice opens towards -y."""
    R = K.empty("tball")
    out, inn, cut = mats or (K.pbr("tb_o", (1., .27, .004), .28, coat=.6), K.pbr("tb_i", (.80, .72, .55), .5), K.pbr("tb_c", (.62, .66, .70), .22, 1., bump=.05, bscale=60))
    na, nz = 100, 60
    A = [-PI / 2 + open_ / 2 + (2 * PI - open_) * i / na for i in range(na + 1)]
    for r, m, inv in ((r1, out, 0), (r0, inn, 1)):
        v = [(r * math.sin(PI * j / nz) * math.cos(a), r * math.sin(PI * j / nz) * math.sin(a), r * math.cos(PI * j / nz)) for j in range(nz + 1) for a in A]
        f = [(j * (na + 1) + i, (j + 1) * (na + 1) + i, (j + 1) * (na + 1) + i + 1, j * (na + 1) + i + 1) for j in range(nz) for i in range(na)]
        K.mesh("tb", v, [q[::-1] for q in f] if inv else f, m, R)
    for a in (A[0], A[-1]):
        v = [(r * math.sin(PI * j / nz) * math.cos(a), r * math.sin(PI * j / nz) * math.sin(a), r * math.cos(PI * j / nz)) for j in range(nz + 1) for r in (r0, r1)]
        K.mesh("tc", v, [(2 * j, 2 * j + 1, 2 * j + 3, 2 * j + 2) for j in range(nz)], cut, R, smooth=False)
    return R
