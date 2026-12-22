"""The little knight of the deepest floor (an amphipod in aluminium), the arm of the submarine and other things for scenes 9 to 12."""
import math
import random

import bpy
import kit as K
import numpy as np
import sea
from mathutils import Matrix, Vector

PI = math.pi
lerp, seg, ease = K.lerp, K.seg, K.ease


def knight(name="kn"):
    """Hirondellea gigas as a cartoon knight: curved row of shiny plates, faces -x, about 2 long, stands on z = 0."""
    R = K.empty(name)
    al = K.pbr(name + "_al", (.86, .88, .92), .16, 1., coat=.6, bump=.03, bscale=26)
    al2 = K.pbr(name + "_a2", (1., .70, .62), .20, .85, coat=.6)
    rose = K.pbr(name + "_ro", (1., .42, .32), .3, coat=.7, sss=.3)
    wh, bk = K.pbr(name + "_wh", (.96, .97, 1), .08, coat=1.), K.pbr(name + "_bk", (.004, .004, .008), .03, coat=1.)
    B = K.empty(name + "_b", (0, 0, .62), R)
    n = 11
    segs = []
    for j in range(n):                                        # the plates: each a shell that overlaps the next
        q = j / (n - 1)
        a = lerp(-.55, 1.15, q)
        x, z = lerp(-.62, .72, q), .30 * math.cos((q - .42) * 2.3) - .16 * q * q - .10
        h = .34 * math.sin(PI * min(1, .30 + .62 * q)) ** .8 * (1 - .28 * q)
        w = h * .74
        E = K.empty("sg%d" % j, (x, 0, z), B)
        E.rotation_euler = (0, a * .62, 0)
        rr = []
        for k in range(9):
            u = k / 8
            r = 1 + .10 * math.sin(PI * u) + (.09 if k == 7 else 0) - (.10 if k == 8 else 0) - .12 * (1 - u)
            rr.append([((u - .5) * .235, w * r * math.cos(2 * PI * i / 40), h * r * math.sin(2 * PI * i / 40) * (1.12 if math.sin(2 * PI * i / 40) < 0 else 1)) for i in range(40)])
        sea.loft("pl", rr, al, E)
        K.prim("torus", "rim", al2, E, loc=(.095, 0, -.015), rot=(0, PI / 2, 0), major_radius=1, minor_radius=.028, major_segments=48, minor_segments=8).scale = (h * 1.10, w * 1.07, .6)
        segs.append((E, a * .62))
    H = K.empty(name + "_h", (-.80, 0, .16), B)
    K.prim("uv_sphere", "hd", al, H, scale=(.24, .22, .25), segments=48, ring_count=32)
    K.prim("uv_sphere", "vis", al2, H, loc=(-.03, 0, .10), rot=(0, -.25, 0), scale=(.245, .235, .17), segments=48, ring_count=32)
    K.prim("uv_sphere", "ck", rose, H, loc=(-.10, 0, -.09), scale=(.17, .16, .12), segments=32, ring_count=20)
    ey = []
    for s in (-1, 1):
        e = K.empty("ey%d" % s, (-.17, s * .115, .035), H)
        K.prim("uv_sphere", "ew", wh, e, scale=(.075, .075, .088), segments=32, ring_count=20)
        p = K.prim("uv_sphere", "ep", bk, e, loc=(-.052, s * .012, 0), scale=(.034, .042, .052), segments=24, ring_count=16)
        K.prim("uv_sphere", "eg", wh, e, loc=(-.082, s * .012 - .015, .022), scale=(.010,) * 3, segments=12, ring_count=8)
        ey.append((e, p, s))
    an = []
    for s in (-1, 1):
        for k, (L, up) in enumerate(((.95, .55), (.70, .12))):
            A = K.empty("an", (-.16, s * .07, .16 - .07 * k), H)
            K.tube("an", [(0, 0, 0), (-.30 * L, s * .10, up * .55), (-.70 * L, s * .20, up * .75), (-1.0 * L, s * .30, up * .45)], .020, rose, A, (1.3, .9, .55, .2))
            an.append((A, s, k))
    lg = []
    for s in (-1, 1):
        for k in range(7):
            q = k / 6
            x = lerp(-.52, .40, q)
            E = K.empty("lg", (x, s * .16, -.10), B)
            fw = lerp(-.12, .22, q)
            K.tube("lg", [(0, 0, 0), (fw * .5, s * .16, -.10), (fw * .8, s * .22, -.34), (fw * 1.6, s * .26, -.54)], .030, al2 if k > 1 else rose, E, (1.4, 1.1, .8, .35))
            if k < 2:                                         # gloves
                K.prim("uv_sphere", "gl", al, E, loc=(fw * .9 - .02, s * .22, -.36), scale=(.085, .06, .075), segments=24, ring_count=16)
                K.tube("cl", [(fw * .9 - .05, s * .22, -.40), (fw * .9 - .11, s * .20, -.45), (fw * .9 - .09, s * .18, -.51)], .018, al2, E, (1, .8, .3))
            lg.append((E, s, k))
    T = K.empty("tl", (.76, 0, -.18), B)
    for s in (-1, 1):
        for k in range(2):
            K.tube("tl", [(0, s * .05, 0), (.16, s * .10, -.06 - .08 * k), (.34, s * .15, -.03 - .15 * k)], .026, al2, T, (1.2, .8, .2))
    return dict(root=R, body=B, head=H, segs=segs, eyes=ey, ant=an, legs=lg, tail=T, al=al)


def knight_move(M, t, walk=0., brave=0., look=(0, 0), shake=0., wide=0., blink=9.):
    """walk = step size, brave 0..1 lifts the chest, shake turns the head left and right."""
    M["body"].location.z = .62 + .018 * math.sin(t * 5) + .10 * brave
    M["body"].rotation_euler = (0, .42 * brave, .02 * math.sin(t * 3))
    for j, (E, a) in enumerate(M["segs"]):
        E.rotation_euler = (0, a + .03 * math.sin(t * 5 - j * .6) - .06 * brave, 0)
    M["head"].rotation_euler = (0, -.25 * brave + .04 * math.sin(t * 3), .55 * shake * math.sin(t * 9))
    c = 1. if not 0 <= blink < .18 else max(.08, abs(1 - blink / .09))
    for e, p, s in M["eyes"]:
        e.scale = (1 + .1 * wide, 1 + .15 * wide, (1 + .25 * wide) * c)
        p.location = (-.052, s * .012 + .022 * look[0], .026 * look[1])
    for A, s, k in M["ant"]:
        A.rotation_euler = (.15 * math.sin(t * 4 + k * 2 + s), .16 * math.sin(t * 3.1 + k + s), 0)
    for E, s, k in M["legs"]:
        g = t * 9 + k * 1.1 + (0 if s > 0 else PI)
        E.rotation_euler = (0, walk * .45 * math.sin(g) + (.5 * brave if k < 2 else 0), walk * .12 * math.cos(g))
    M["tail"].rotation_euler = (0, .12 * math.sin(t * 5), 0)


def arm(name="arm", s=1.):
    """The arm of the submarine: four joints and a two-finger claw. Chain along +x; pose with arm_pose()."""
    R = K.empty(name)
    R.scale = (s,) * 3
    yel, stl, dk = K.pbr("ar_y", (1., .27, .004), .28, coat=.6), K.pbr("ar_s", (.60, .63, .67), .2, 1.), K.pbr("ar_d", (.02, .025, .03), .4, coat=.4)
    J, p = [], R
    for k, (L, r) in enumerate(((1.10, .105), (.95, .090), (.62, .075))):
        E = K.empty("j%d" % k, (0, 0, 0) if k == 0 else (J[-1][1], 0, 0), p)
        K.prim("cylinder", "jb", dk, E, rot=(PI / 2, 0, 0), radius=r * 1.45, depth=r * 2.7, vertices=48, bevel=.02)
        K.prim("cylinder", "jc", stl, E, rot=(PI / 2, 0, 0), radius=r * .7, depth=r * 3.0, vertices=32, bevel=.01)
        K.prim("cube", "jl", yel, E, loc=(L / 2, 0, 0), scale=(L / 2 - r * .9, r * .72, r * .85), bevel=.03, size=2)
        K.prim("cylinder", "jp", stl, E, loc=(L / 2, 0, r * 1.25), rot=(0, PI / 2, 0), radius=r * .28, depth=L * .72, vertices=20)
        J.append((E, L))
        p = E
    W = K.empty("wr", (J[-1][1], 0, 0), p)
    K.prim("cylinder", "wc", stl, W, loc=(.05, 0, 0), rot=(0, PI / 2, 0), radius=.10, depth=.16, vertices=40, bevel=.02)
    F = []
    for q in (-1, 1):
        f = K.empty("f%d" % q, (.13, 0, q * .055), W)
        K.tube("fg", [(0, 0, 0), (.13, 0, q * .13), (.30, 0, q * .12), (.44, 0, q * .015)], .036, yel, f, (1.2, 1.1, .9, .6))
        K.prim("uv_sphere", "ft", dk, f, loc=(.43, 0, q * .012), scale=(.05, .05, .035), segments=20, ring_count=14)
        F.append((f, q))
    return dict(root=R, j=[e for e, _ in J], wrist=W, fingers=F)


def arm_pose(M, a, roll=0., open_=.5):
    """a = angles of the three joints (about y), open_ 0 closed .. 1 wide."""
    for e, q in zip(M["j"], a):
        e.rotation_euler = (0, q, 0)
    M["wrist"].rotation_euler = (roll, 0, 0)
    for f, q in M["fingers"]:
        f.rotation_euler = (0, -q * .62 * open_, 0)


def tip(M, d=.36):
    bpy.context.view_layer.update()
    return M["wrist"].matrix_world @ Vector((d, 0, 0))


def ooze(col=(.62, .52, .36), col2=(.50, .40, .27), z=0., size=(70, 70), seed=4., flat=0., n=230, rise=.0):
    """The floor of the trench: pale soft mud with small mounds and tracks."""
    m = K.pbr("ooze", col, .95, bump=.45, bscale=9, col2=col2, cscale=.9)

    def h(x, y):
        r = math.hypot(x, y)
        k = min(1, max(0, (r - flat) / (flat + 1))) if flat else 1
        return z + k * (.22 * K.fbm(x * .22, y * .22, seed) + .05 * K.fbm(x * 1.1, y * 1.1, seed + 3)) + rise * max(0, r - 10) ** 1.3
    return K.terrain("ooze", m, size, n, h), h


def puffs(n, seed=1, col=(.80, .70, .52)):
    """Soft clouds of stirred mud: many see-through balls. Place them with puff_move()."""
    rnd = random.Random(seed)
    m = bpy.data.materials.new("puff%d" % seed)               # thick in the middle, nothing at the rim: no visible balls
    m.use_nodes = True
    nt = m.node_tree
    nt.nodes.clear()
    N = nt.nodes.new
    out, mix, tr, df, lw, inv, pw, mu = (N("ShaderNodeOutputMaterial"), N("ShaderNodeMixShader"), N("ShaderNodeBsdfTransparent"), N("ShaderNodeBsdfDiffuse"),
                                         N("ShaderNodeLayerWeight"), N("ShaderNodeMath"), N("ShaderNodeMath"), N("ShaderNodeMath"))
    df.inputs[0].default_value = (*col, 1)
    lw.inputs[0].default_value = .5
    inv.operation, inv.inputs[0].default_value = "SUBTRACT", 1.
    pw.operation, pw.inputs[1].default_value = "POWER", 2.6
    mu.operation, mu.inputs[1].default_value = "MULTIPLY", .30
    for a, b in ((lw.outputs["Facing"], inv.inputs[1]), (inv.outputs[0], pw.inputs[0]), (pw.outputs[0], mu.inputs[0]), (mu.outputs[0], mix.inputs[0]), (tr.outputs[0], mix.inputs[1]), (df.outputs[0], mix.inputs[2]), (mix.outputs[0], out.inputs[0])):
        nt.links.new(a, b)
    bpy.context.scene.cycles.transparent_max_bounces = 48
    ob = [K.prim("uv_sphere", "pf", m, None, segments=24, ring_count=16) for _ in range(n)]
    for o in ob:
        o.visible_shadow = False
    return [(ob[_], rnd.uniform(0, 2 * PI), rnd.uniform(.3, 1.), rnd.uniform(.2, .55), rnd.uniform(0, 1)) for _ in range(n)]


def puff_move(P, at, q, size=1., up=.5):
    """q = seconds since the mud was stirred (before that they are hidden)."""
    for o, a, v, r, w in P:
        o.hide_render = q <= 0
        k = 1 - math.exp(-1.8 * max(0, q))
        d = size * v * (.35 + 1.35 * k)
        o.location = (at[0] + d * math.cos(a + .2 * q), at[1] + d * math.sin(a + .2 * q), at[2] + size * up * k * w)
        s = size * r * (.25 + 1.0 * k)
        o.scale = (s, s, s * .7)


def tag_plane(name, png, w, h, parent=None, rough=.6):
    """A card with a picture on it (for hand-written words)."""
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    nt = m.node_tree
    im = nt.nodes.new("ShaderNodeTexImage")
    im.image = bpy.data.images.load(png)
    b = nt.nodes["Principled BSDF"]
    b.inputs["Roughness"].default_value = rough
    nt.links.new(im.outputs[0], b.inputs["Base Color"])
    o = K.mesh(name, [(-w, 0, -h), (w, 0, -h), (w, 0, h), (-w, 0, h)], [(0, 1, 2, 3)], m, parent, smooth=False)
    uv = o.data.uv_layers.new()
    for i, c in enumerate(((0, 0), (1, 0), (1, 1), (0, 1))):
        uv.data[i].uv = c
    return o
