"""A paper theatre: cut-out shapes with thickness, fibre and real shadows. Everything stands in the x-z plane, y is the depth."""
import math
import random

import bpy
import kit as K
import numpy as np
from mathutils import Vector, noise

PI = math.pi


def stock(col):
    """One sheet colour. Fibres, no shine."""
    m = sum(col) / 3                                          # the film look softens colours: start from stronger ones
    col = tuple(min(1, max(.004, m + (c - m) * 1.38)) for c in col)
    n = "paper_%03d%03d%03d" % tuple(int(c * 255) for c in col)
    return bpy.data.materials.get(n) or K.pbr(n, col, .95, bump=.22, bscale=55, col2=tuple(min(1, c * 1.10 + .01) for c in col), cscale=9)


def sheet(name, pts, col, y=0., parent=None, th=.02, wob=.0):
    """Cut a polygon out of card. pts = [(x, z)], any simple outline."""
    from mathutils.geometry import tessellate_polygon
    P = [Vector((x, z, 0)) for x, z in pts]
    tri = tessellate_polygon([P])
    n = len(P)
    v = [(p.x, y - th / 2 + wob * noise.noise(p * 1.3), p.y) for p in P] + [(p.x, y + th / 2 + wob * noise.noise(p * 1.3), p.y) for p in P]
    f = [t for t in tri] + [tuple(i + n for i in t[::-1]) for t in tri] + [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)]
    o = K.mesh(name, v, f, stock(col), parent, smooth=False)
    import bmesh
    bm = bmesh.new()
    bm.from_mesh(o.data)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    bm.to_mesh(o.data)
    bm.free()
    return o


def ell(cx, cz, rx, rz, n=48, a0=0., a1=2 * PI):
    m = n if abs(a1 - a0 - 2 * PI) < 1e-6 else n + 1
    return [(cx + rx * math.cos(a0 + (a1 - a0) * i / n), cz + rz * math.sin(a0 + (a1 - a0) * i / n)) for i in range(m)]


def rrect(cx, cz, w, h, r, n=8):
    out = []
    for sx, sz, a in ((1, 1, 0), (-1, 1, PI / 2), (-1, -1, PI), (1, -1, 3 * PI / 2)):
        out += [(cx + sx * (w - r) + r * math.cos(a + PI / 2 * i / n), cz + sz * (h - r) + r * math.sin(a + PI / 2 * i / n)) for i in range(n + 1)]
    return out


def waves(x0, x1, z, amp, lam, depth, ph=0.):
    n = int((x1 - x0) / lam * 14)
    top = [(x0 + (x1 - x0) * i / n, z + amp * abs(math.sin(PI * ((x1 - x0) * i / n) / lam + ph)) ** .8) for i in range(n + 1)]
    return top + [(x1, z - depth), (x0, z - depth)]


def trieste(y=0., s=1., parent=None):
    """The 1960 bathyscaphe as a cut-out: a long float with a small ball under it. Length 4."""
    R = K.empty("tr", (0, 0, 0), parent)
    R.scale = (s,) * 3
    wh, bl, rd, gy = (.90, .86, .76), (.10, .22, .34), (.78, .13, .08), (.42, .45, .46)
    fl = [(-2.0, .06), (-1.86, .30), (-1.5, .42), (1.4, .42), (1.82, .30), (2.0, .04), (1.8, -.26), (1.4, -.36), (-1.5, -.36), (-1.86, -.22)]
    sheet("t1", fl, wh, y, R, .05)
    sheet("t2", [(-1.93, -.02), (1.96, -.02), (1.8, -.26), (1.4, -.36), (-1.5, -.36), (-1.86, -.22)], rd, y - .05, R, .03)
    for x in (-1.2, -.5, .3, 1.0):
        sheet("t3", rrect(x, .20, .028, .19, .02), bl, y - .04, R, .02)
    sheet("t4", [(-.30, .42), (-.24, .78), (.26, .78), (.32, .42)], wh, y + .04, R, .04)
    sheet("t5", rrect(0, .82, .36, .035, .02), bl, y + .02, R, .04)
    for x in (-.32, -.1, .12, .34):
        sheet("t6", rrect(x, .96, .010, .11, .005), gy, y + .03, R, .02)
    sheet("t7", rrect(.01, 1.07, .37, .012, .008), gy, y + .02, R, .02)
    for x in (-.24, .24):
        sheet("t8", [(x - .03, -.34), (x + .03, -.34), (x * .6 + .03, -.60), (x * .6 - .03, -.60)], gy, y + .02, R, .02)
    b = K.empty("ball", (0, 0, -.82), R)
    sheet("t9", ell(0, 0, .36, .36), gy, y, b, .06)
    sheet("ta", ell(0, 0, .31, .31), (.55, .57, .56), y - .05, b, .03)
    sheet("tb", ell(-.10, .02, .13, .13), bl, y - .08, b, .03)
    w = sheet("tc", ell(-.10, .02, .10, .10), (1., .78, .25), y - .10, b, .02)
    for sx in (-1, 1):
        sheet("td", [(sx * .85 - .05, -.34), (sx * .85 + .05, -.34), (sx * .85 + .04, -.52), (sx * .85 - .04, -.52)], gy, y, R, .03)
    return R, b


def man(y=0., s=1., coat=(.12, .22, .38), hat="cap", parent=None):
    """A paper sailor (nobody in particular): half figure, head and both arms move. Height about 1.6, origin at the waist."""
    R = K.empty("man", (0, 0, 0), parent)
    R.scale = (s,) * 3
    skin, ink = (.86, .60, .42), (.08, .06, .06)
    dk = tuple(c * .7 for c in coat)
    A = []
    for k in (1, -1):
        a = K.empty("ar%d" % k, (k * .34, 0, .50), R)
        sheet("m1", rrect(0, -.24, .085, .30, .07), dk, y - .06 if k < 0 else y + .06, a, .03)
        f = K.empty("fo%d" % k, (0, 0, -.46), a)
        sheet("m2", rrect(0, -.20, .075, .25, .06), coat, y - .10 if k < 0 else y + .02, f, .03)
        sheet("m3", ell(0, -.48, .085, .095, 28), skin, y - .13 if k < 0 else y - .01, f, .03)
        A.append((a, f))
    sheet("m4", [(-.40, 0), (-.42, .45), (-.33, .62), (-.12, .70), (.12, .70), (.33, .62), (.42, .45), (.40, 0)], coat, y, R, .05)
    sheet("m5", [(-.12, .70), (0, .40), (.12, .70)], (.93, .90, .82), y - .035, R, .02)
    for z in (.10, .24, .38):
        sheet("m6", ell(.0, z, .025, .025, 16), (.95, .70, .22), y - .04, R, .02)
    H = K.empty("hd", (0, 0, .74), R)
    sheet("h1", rrect(0, -.02, .07, .08, .03), tuple(c * .8 for c in skin), y + .0, H, .03)
    sheet("h2", ell(0, .24, .215, .25), skin, y - .05, H, .04)
    for k in (-1, 1):
        sheet("h3", ell(k * .22, .22, .045, .06, 20), skin, y - .02, H, .03)
    sheet("h4", ell(0, .205, .040, .055, 20), tuple(c * .85 for c in skin), y - .085, H, .02)
    E = []
    for k in (-1, 1):
        w = sheet("h5", ell(0, 0, .058, .062, 24), (.97, .95, .90), y - .085, H, .012)
        p = sheet("h6", ell(0, 0, .024, .030, 18), ink, y - .105, H, .010)
        for o in (w, p):
            o.location = (k * .088, 0, .285)
        b = sheet("h7", rrect(0, 0, .055, .012, .010), ink, y - .105, H, .010)
        b.location = (k * .088, 0, .385)
        E.append((w, p, b, k))
    m = sheet("h8", ell(0, 0, .055, .032, 20), (.40, .06, .05), y - .085, H, .012)
    m.location = (0, 0, .095)
    if hat == "cap":
        sheet("c1", [(-.25, .43), (-.29, .56), (-.18, .66), (.18, .66), (.29, .56), (.25, .43)], (.94, .92, .85), y - .09, H, .04)
        sheet("c2", rrect(0, .435, .235, .035, .02), ink, y - .125, H, .03)
        sheet("c3", ell(0, .52, .05, .05, 20), (.95, .70, .22), y - .125, H, .02)
    else:
        sheet("c4", [(-.225, .38), (-.225, .50), (-.13, .62), (.13, .62), (.225, .50), (.225, .38)], (.72, .13, .10), y - .09, H, .04)
        sheet("c5", rrect(0, .385, .245, .045, .03), (.90, .30, .16), y - .125, H, .03)
        sheet("c6", ell(0, .66, .06, .06, 20), (.90, .30, .16), y - .10, H, .03)
    return dict(root=R, head=H, arms=A, eyes=E, mouth=m)


def look(M, x=0., z=0., wide=0., mouth=.4, brow=0., blink=0.):
    """Eyes, brows, mouth of a paper man."""
    for w, p, b, k in M["eyes"]:
        s = 1 + .35 * wide
        w.scale = (s, 1, s * (1 - .92 * blink))
        p.scale = (1 - .25 * wide, 1, (1 - .25 * wide) * (1 - .92 * blink))
        p.location = (k * .088 + .026 * x, 0, .285 + .024 * z)
        b.location.z = .385 + .05 * wide
        b.rotation_euler = (0, k * .5 * brow, 0)
    M["mouth"].scale = (1 - .3 * wide * mouth, 1, .25 + 1.5 * mouth)


def burst(col, r0, r1, n, y=0., parent=None, seed=1):
    rnd = random.Random(seed)
    return sheet("bu", [((r1 * rnd.uniform(.8, 1.15) if i % 2 else r0 * rnd.uniform(.9, 1.1)) * math.cos(PI * i / n), (r1 * rnd.uniform(.8, 1.15) if i % 2 else r0) * math.sin(PI * i / n)) for i in range(2 * n)], col, y, parent, .03)


def bolt(pts, w, col, y=0., parent=None):
    """A jagged crack: a polyline with a pointed end."""
    L, R = [], []
    for i, (x, z) in enumerate(pts):
        a = pts[max(0, i - 1)]
        b = pts[min(len(pts) - 1, i + 1)]
        d = Vector((b[0] - a[0], b[1] - a[1])).normalized()
        q = w * (1 - i / (len(pts) - 1)) + .004
        L.append((x - d.y * q, z + d.x * q))
        R.append((x + d.y * q, z - d.x * q))
    return sheet("bo", L + R[::-1], col, y, parent, .02)


def stage(col=(.93, .80, .55), key=(-4, -6, 6), power=900):
    """Lamp light on a paper table."""
    K.world((.55, .50, .45), .28)
    K.Fog(200, 300, (0, 0, 0), .0)
    K.light("AREA", key, power, (1, .86, .66), 1.0, (0, 0, 0))
    K.light("AREA", (6, -7, -1), power * .22, (.45, .70, 1), 3, (0, 0, 0))
