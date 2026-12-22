"""Film 3 kit «القمر الذي يتسرب»: space suits, the plumber's van, the ice moon's ground, its fountains, Cassini, the sky with Saturn.

Everything here is new to film 3 except Saturn and the small ball of ice, which first appear at the end of film 2 (f214_moon.py)."""
import math
import random

import bpy
import cast as C
import f214_moon as M14
import kit as K
import numpy as np
import vents as V
from mathutils import Matrix, Vector

PI = math.pi
SNOW, TURQ, GOLD, VIOLET = (.74, .86, .98), (.05, .75, .95), (1, .66, .28), (.34, .16, .62)


# ---------------------------------------------------------------- the actors in space
def bowl(r=.36):
    """A goldfish-bowl helmet with a brass collar. Origin = middle of the bowl."""
    E = K.empty("bowl")
    g = bpy.data.materials.new("bowlg")
    g.use_nodes = True
    nt = g.node_tree
    nt.nodes.clear()
    N, L = nt.nodes.new, nt.links.new
    out, mx, tr, gl, fr = N("ShaderNodeOutputMaterial"), N("ShaderNodeMixShader"), N("ShaderNodeBsdfTransparent"), N("ShaderNodeBsdfGlossy"), N("ShaderNodeLayerWeight")
    gl.inputs["Roughness"].default_value, fr.inputs[0].default_value = .03, .22
    for a, b in ((fr.outputs[1], mx.inputs[0]), (tr.outputs[0], mx.inputs[1]), (gl.outputs[0], mx.inputs[2]), (mx.outputs[0], out.inputs[0])):
        L(a, b)
    o = K.prim("uv_sphere", "bg", g, E, scale=(r,) * 3, segments=80, ring_count=50)
    o.visible_shadow = False
    K.prim("torus", "bc", K.pbr("bcm", (.95, .48, .10), .38, .6, coat=.5), E, loc=(0, 0, -.80 * r), major_radius=.60 * r, minor_radius=.10 * r, major_segments=72)
    return E


def ziad(loc=(.42, 0, 0), rot=0., s=.31):
    """Ziad with a bowl over his head and an orange work suit. Returns rig; call wear(rig) after posing in every frame."""
    z = C.ziad(loc, rot)
    sm = K.pbr("z_suit", (1., .30, .03), .62, bump=.12, bscale=60, coat=.1)
    for o in bpy.data.objects:
        if o.type == "MESH" and any(k in o.name.lower() for k in ("shirt", "pant", "trouser", "jean")):
            for sl in o.material_slots:
                sl.material = sm
        if o.type == "MESH" and "snow_body" in o.name:          # sleeves and white gloves
            o.data.materials.append(sm)
            o.data.materials.append(K.pbr("z_glove", (.92, .92, .88), .5, coat=.3))
            n = len(o.data.materials)
            for p in o.data.polygons:
                x = abs(p.center.x)
                if x > .14 and p.center.z > .9:
                    p.material_index = n - 1 if x > .66 else n - 2
    bpy.context.view_layer.update()
    off = z.pose.bones["FK-Head"].matrix.inverted() @ Matrix.Translation((0, -.015, 1.725))
    B = bowl(s)
    z["_"] = 1
    HATS[z.name] = (B, off)
    return z


HATS = {}


def wear(z):
    B, off = HATS[z.name]
    bpy.context.view_layer.update()
    B.matrix_world = z.matrix_world @ z.pose.bones["FK-Head"].matrix @ off


def burghi():
    """Burghi needs no air: a plumber's cap turned sideways and a tool belt with a wrench."""
    b = C.robot()
    H, B = bpy.data.objects["b_head"], bpy.data.objects["b_body"]
    red, st, lt = K.pbr("cpr", (.80, .03, .03), .55, coat=.2), K.pbr("cps", (.55, .58, .62), .25, 1.), K.pbr("cpl", (.30, .12, .04), .6, bump=.2, bscale=30)
    cp = K.empty("cap", (0, .02, .40), H)
    cp.rotation_euler = (-.10, .12, .5)
    d = K.prim("uv_sphere", "c0", red, cp, scale=(.225, .225, .15), segments=64, ring_count=32)
    K.keep(d, lambda c: c.z > -.05)
    K.prim("cylinder", "c1", red, cp, loc=(0, -.20, .0), rot=(.14, 0, 0), radius=.16, depth=.016, vertices=64, bevel=.006).scale = (1, .85, 1)
    K.prim("torus", "belt2", lt, B, loc=(0, 0, .10), major_radius=.262, minor_radius=.03, major_segments=64).scale = (1, .88, 1)
    wrench(B, (.27, -.05, -.02), (0, .1, 0), .42)
    return b


def wrench(parent=None, loc=(0, 0, 0), rot=(0, 0, 0), s=1.):
    """Big pipe wrench, origin at the middle of the handle, jaw up."""
    W = K.empty("wrench", loc, parent)
    W.rotation_euler, W.scale = rot, (s,) * 3
    r, st = K.pbr("wrr", (.85, .04, .02), .35, coat=.7), K.pbr("wrs", (.6, .63, .67), .22, 1.)
    K.prim("cube", "w0", r, W, scale=(.035, .022, .30), bevel=.018, size=2)
    K.prim("cube", "w1", st, W, loc=(-.03, 0, .36), scale=(.05, .026, .10), bevel=.012, size=2)
    K.prim("cube", "w2", st, W, loc=(.04, 0, .47), scale=(.10, .026, .034), bevel=.012, size=2)
    K.prim("cube", "w3", st, W, loc=(.06, 0, .33), scale=(.07, .024, .026), bevel=.010, size=2)
    K.prim("cylinder", "w4", K.pbr("wrb", (.95, .60, .18), .2, 1.), W, loc=(0, 0, .29), rot=(PI / 2, 0, 0), radius=.032, depth=.07, vertices=32)
    return W


# ---------------------------------------------------------------- the van
def van(front=True):
    """The plumber's van, nose to -y, 3.6 long, 2 high, floor at z=0. Round, egg-yolk yellow and white, a rack of pipes, a tap on its nose.
    Returns dict(root, body, wheels, lamps, seats): seats = where the two heroes sit behind the glass."""
    R = K.empty("van")
    B = K.empty("van_b", (0, 0, 0), R)
    ye, wh = K.pbr("vy", (1., .38, .0), .30, coat=.8), K.pbr("vw", (.95, .93, .86), .25, coat=.9)
    cr, dk, br = K.pbr("vc", (.75, .78, .82), .12, 1.), K.pbr("vd", (.02, .022, .03), .5), K.pbr("vb", (.95, .60, .18), .18, 1.)
    gl = K.pbr("vg", (.02, .07, .12), .02, coat=1., alpha=.30)
    K.prim("cube", "v0", ye, B, loc=(0, 0, .72), scale=(.92, 1.80, .42), bevel=.30, size=2)
    top = K.prim("cube", "v1", wh, B, loc=(0, .10, 1.45), scale=(.88, 1.66, .52), bevel=.34, size=2)
    K.prim("cube", "v2", cr, B, loc=(0, 0, 1.08), scale=(.935, 1.81, .022), bevel=.02, size=2)
    K.prim("cube", "v3", dk, B, loc=(0, -1.52, 1.50), scale=(.70, .06, .27), bevel=.12, size=2)
    K.prim("cube", "v4", gl, B, loc=(0, -1.565, 1.50), scale=(.70, .05, .27), bevel=.12, size=2)
    for s in (-1, 1):
        for y in (-.85, .15, 1.1):
            K.prim("cube", "vs", K.pbr("vsg", (.03, .10, .16), .04, coat=1.), B, loc=(s * .865, y, 1.52), scale=(.03, .36, .22), bevel=.06, size=2)
        K.prim("cylinder", "vl", cr, B, loc=(s * .58, -1.80, .78), rot=(PI / 2, 0, 0), radius=.19, depth=.06, vertices=64, bevel=.02)
        K.prim("uv_sphere", "vq", K.pbr("vle", (1, .9, .6), .1, emit=(1, .85, .5), es=5.), B, loc=(s * .58, -1.82, .78), scale=(.155, .05, .155), segments=48, ring_count=24)
    LA = []
    for s in (-1, 1):
        l = K.light("SPOT", (s * .58, -1.95, .78), 260, (1, .86, .58), .06, (s * .7, -8, -.2), B, angle=42)
        LA.append(l)
    # the nose: a brass tap as a mascot
    K.prim("cylinder", "vt", br, B, loc=(0, -1.88, .86), rot=(PI / 2, 0, 0), radius=.05, depth=.22, vertices=40)
    K.tube("vt2", [(0, -1.94, .86), (0, -2.10, .87), (0, -2.13, .74)], .045, br, B)
    K.prim("cylinder", "vt3", br, B, loc=(0, -1.95, .96), radius=.022, depth=.16, vertices=24)
    K.prim("cube", "vt4", K.pbr("vtr", (.80, .03, .03), .3, coat=.8), B, loc=(0, -1.95, 1.05), scale=(.13, .025, .022), bevel=.018, size=2)
    K.prim("cube", "vbm", cr, B, loc=(0, -1.86, .40), scale=(.86, .06, .07), bevel=.05, size=2)
    K.prim("cube", "vbn", cr, B, loc=(0, 1.86, .40), scale=(.86, .06, .07), bevel=.05, size=2)
    WH = []
    for s in (-1, 1):
        for y in (-1.15, 1.15):
            W = K.empty("vwh", (s * .86, y, .36), R)
            K.prim("torus", "wt", K.pbr("vru", (.03, .03, .035), .8, bump=.5, bscale=20), W, rot=(0, PI / 2, 0), major_radius=.27, minor_radius=.11, major_segments=64)
            K.prim("cylinder", "wh", wh, W, rot=(0, PI / 2, 0), radius=.20, depth=.12, vertices=48, bevel=.03)
            K.prim("uv_sphere", "wc", cr, W, loc=(s * .06, 0, 0), scale=(.05, .09, .09), segments=32, ring_count=20)
            WH.append(W)
    # the roof rack: copper and turquoise pipes, a ladder, a plunger, the antenna that is all we see when the van sinks
    for y in (-.8, 1.0):
        K.tube("rk", [(-.78, y, 1.92), (-.70, y, 2.08), (.70, y, 2.08), (.78, y, 1.92)], .026, cr, B)
    cu, tq = K.pbr("vcu", (.90, .36, .16), .2, 1.), K.pbr("vtq", (.02, .50, .50), .3, coat=.8)
    for x, r, m, l in ((-.52, .075, cu, 2.6), (-.34, .06, tq, 2.9), (-.20, .05, cu, 2.4), (-.43, .055, cu, 2.7)):
        K.prim("cylinder", "rp", m, B, loc=(x, .1, 2.17 + (.12 if x == -.43 else 0)), rot=(PI / 2, 0, 0), radius=r, depth=l, vertices=40)
    for x in (.12, .52):
        K.prim("cube", "ld", br, B, loc=(x, .1, 2.12), scale=(.022, 1.25, .035), bevel=.01, size=2)
    for k in range(8):
        K.prim("cylinder", "lr", br, B, loc=(.32, -.95 + k * .30, 2.12), rot=(0, PI / 2, 0), radius=.018, depth=.40, vertices=16)
    A = K.empty("ant", (.72, 1.45, 1.94), B)
    K.tube("an", [(0, 0, 0), (0, .02, .55), (0, .10, 1.15)], .012, cr, A)
    K.prim("uv_sphere", "ab", K.pbr("abm", (.9, .03, .03), .25, coat=.8, emit=(1, .05, .02), es=1.2), A, loc=(0, .11, 1.18), scale=(.06,) * 3, segments=32, ring_count=20)
    # two small rockets at the back
    J = []
    for s in (-1, 1):
        K.prim("cone", "rj", cr, B, loc=(s * .5, 1.98, .72), rot=(PI / 2, 0, 0), radius1=.17, radius2=.09, depth=.30, vertices=48)
        f = K.prim("uv_sphere", "rf", K.pbr("rfm", (.3, .8, 1), .3, emit=(.25, .75, 1), es=9.), B, loc=(s * .5, 2.35, .72), scale=(.09, .34, .09), segments=32, ring_count=20)
        J.append(f)
    return dict(root=R, body=B, wheels=WH, lamps=LA, jets=J, ant=A, top=top)


def van_move(W, t, spin=0., thrust=1.):
    for w in W["wheels"]:
        w.rotation_euler = (-spin, 0, 0)
    for i, f in enumerate(W["jets"]):
        q = 1 + .22 * math.sin(t * 41 + i * 2) + .12 * math.sin(t * 67)
        f.scale = (.09 * thrust ** .5 + 1e-4, .34 * thrust * q + 1e-4, .09 * thrust ** .5 + 1e-4)
        f.location.y = 2.13 + .24 * thrust * q
    W["ant"].rotation_euler = (.10 * math.sin(t * 5.3), .08 * math.sin(t * 6.1), 0)


def cab():
    """Inside the van, seen from its nose (-y): dashboard, big wheel, seats, a wall of tools, a string of lamps. Heroes stand at y=.25, z=-.22."""
    E = K.empty("cab")
    ye, wh, dk = K.pbr("ky", (1., .38, .0), .35, coat=.7), K.pbr("kw", (.88, .80, .62), .5, coat=.3), K.pbr("kd", (.05, .05, .07), .6)
    br, tq, rd = K.pbr("kb", (.95, .60, .18), .2, 1.), K.pbr("kt", (.0, .34, .36), .5, coat=.3, bump=.1, bscale=30), K.pbr("kr", (.72, .03, .03), .4, coat=.6)
    K.prim("cube", "k0", tq, E, loc=(0, 1.75, 1.2), scale=(1.7, .05, 1.4), size=2)
    for x in (-1.62, 1.62):
        K.prim("cube", "k1", wh, E, loc=(x, .5, 1.2), scale=(.05, 1.3, 1.4), size=2)
        K.prim("cube", "k1w", K.pbr("kvi", (.02, .02, .07), .1, coat=1., emit=(.16, .07, .36), es=.7), E, loc=(x * .965, .15, 1.45), scale=(.03, .55, .36), bevel=.10, size=2)
        K.prim("cube", "k1f", br, E, loc=(x * .975, .15, 1.45), scale=(.03, .60, .41), bevel=.12, size=2)
    K.prim("cube", "k2", wh, E, loc=(0, .5, 2.45), scale=(1.7, 1.3, .05), size=2)
    K.prim("cube", "k3", kf_(), E, loc=(0, .5, -.25), scale=(1.7, 1.3, .05), size=2)
    # tools on the back wall
    for i, x in enumerate((-1.25, -.95, -.70)):
        wrench(E, (x, 1.62, 1.55 - .06 * i), (0, .12 * (i - 1), 0), .85 - .14 * i)
    cu = K.pbr("kc", (.90, .36, .16), .2, 1.)
    for z in (.55, .75, 2.12):
        K.tube("kp", [(-1.6, 1.62, z), (-.3, 1.62, z), (-.12, 1.62, z + .12), (.05, 1.62, z), (1.6, 1.62, z)], .035, cu, E)
    P = K.empty("plunger", (1.12, 1.55, 1.15), E)
    K.prim("cylinder", "pl0", K.pbr("kpw", (.72, .42, .18), .5, coat=.4), P, loc=(0, 0, .30), radius=.022, depth=.62, vertices=24)
    K.prim("uv_sphere", "pl1", rd, P, scale=(.15, .15, .11), segments=40, ring_count=24)
    for k in range(9):
        x = -1.45 + k * .362
        K.prim("uv_sphere", "kl", K.pbr("kle", (1, .7, .3), .2, emit=((1, .55, .15), (.1, .8, .9), (1, .15, .25))[k % 3], es=7.), E, loc=(x, 1.35, 2.30 - .10 * math.sin(PI * k / 8)), scale=(.045,) * 3, segments=24, ring_count=16)
    K.tube("klw", [(-1.6, 1.36, 2.36), (0, 1.36, 2.23), (1.6, 1.36, 2.36)], .008, dk, E)
    # dashboard
    K.prim("cube", "d0", ye, E, loc=(0, -.55, .58), scale=(1.62, .26, .36), bevel=.16, size=2)
    K.prim("cube", "d1", dk, E, loc=(0, -.62, .955), scale=(1.55, .20, .02), bevel=.02, size=2)
    r = random.Random(7)
    for i in range(7):
        x = -1.25 + i * .30
        if abs(x - .55) < .28:
            continue
        g = K.prim("cylinder", "dg", wh, E, loc=(x, -.80, .66), rot=(PI / 2, 0, 0), radius=.10, depth=.05, vertices=48, bevel=.012)
        K.prim("torus", "dr", br, E, loc=(x, -.83, .66), rot=(PI / 2, 0, 0), major_radius=.10, minor_radius=.014, major_segments=48)
        K.prim("cube", "dn", rd, K.empty("dn%d" % i, (x, -.835, .66), E), loc=(0, 0, .035), scale=(.007, .004, .040), size=2)
    ST = K.empty("steer", (.55, -.34, 1.02), E)
    ST.rotation_euler = (-.55, 0, 0)
    K.prim("torus", "s0", dk, ST, major_radius=.25, minor_radius=.024, major_segments=72)
    for a in (0, 2.09, 4.18):
        K.tube("s1", [(0, 0, 0), (.25 * math.cos(a + .5), .25 * math.sin(a + .5), 0)], .014, br, ST)
    K.prim("uv_sphere", "s2", rd, ST, scale=(.06, .06, .035), segments=32, ring_count=20)
    K.light("AREA", (0, -.1, 2.35), 26, (1, .78, .50), .9, (0, .4, .8), E)
    K.light("AREA", (0, -2.8, 2.3), 105, (.90, .93, 1), 1.3, (0, .2, 1.2), E)
    K.light("POINT", (-1.2, 1.2, 1.2), 14, (1, .55, .25), .2, None, E)
    K.light("POINT", (1.2, 1.2, 1.6), 14, (.25, .75, 1), .2, None, E)
    M14.matte()
    return dict(root=E, steer=ST, plunger=P)


def kf_():
    return K.pbr("kfl", (.10, .05, .03), .7, bump=.2, bscale=12)


def phone(parent=None, loc=(0, 0, 0)):
    """A fat red telephone. Returns root and the handset (own empty, origin at its middle)."""
    P = K.empty("phone", loc, parent)
    rd, br, wh = K.pbr("phr", (.80, .02, .02), .2, coat=1.), K.pbr("phb", (.95, .60, .18), .2, 1.), K.pbr("phw", (.95, .93, .86), .4)
    K.prim("cube", "p0", rd, P, loc=(0, 0, .07), scale=(.17, .13, .07), bevel=.05, size=2)
    K.prim("cylinder", "p1", wh, P, loc=(0, -.05, .135), rot=(.45, 0, 0), radius=.085, depth=.03, vertices=48, bevel=.008)
    for k in range(9):
        a = .5 + k * .6
        K.prim("cylinder", "p2", K.pbr("phk", (.05, .02, .02), .5), P, loc=(.055 * math.cos(a), -.056 + .050 * math.sin(a), .152 + .024 * math.sin(a)), rot=(.45, 0, 0), radius=.012, depth=.006, vertices=20)
    H = K.empty("hset", (0, .03, .20), P)
    K.tube("h0", [(-.15, 0, 0), (-.07, 0, .035), (.07, 0, .035), (.15, 0, 0)], .028, rd, H)
    for s in (-1, 1):
        K.prim("cylinder", "h1", rd, H, loc=(s * .15, 0, -.02), radius=.05, depth=.05, vertices=40, bevel=.014)
    return dict(root=P, set=H)


def frost(loc, r=.5, seed=1, col=(.80, .95, 1)):
    """A drop that froze on glass: a six-armed star in the x-z plane. Returns a mover f(k): k 0..1 grown."""
    E = K.empty("frost", loc)
    m = K.pbr("fr", col, .15, coat=1., emit=(.45, .80, 1), es=.55)
    q = random.Random(seed)
    K.prim("uv_sphere", "f0", m, E, scale=(.16 * r, .03, .16 * r), segments=32, ring_count=16)
    A = []
    for k in range(6):
        a = K.empty("fa%d" % k, (0, 0, 0), E)
        a.rotation_euler = (0, k * PI / 3 + q.uniform(-.06, .06), 0)
        L = r * q.uniform(.85, 1.1)
        K.tube("f1", [(0, 0, 0), (0, 0, L)], .026 * r, m, a, (1, .15))
        for j in range(1, 5):
            z, w = L * j / 5.2, L * .30 * (1 - j / 6)
            for s in (-1, 1):
                K.tube("f2", [(0, 0, z), (s * w, 0, z + w * .8)], .016 * r, m, a, (1, .2))
        A.append(a)

    def f(k):
        for i, a in enumerate(A):
            u = min(1, max(0, k * 1.5 - .08 * i))
            a.scale = (max(1e-3, u),) * 3
    f.root = E
    return f


# ---------------------------------------------------------------- places
def sky(sat=None, r=9., tilt=.42, n=420, violet=1.):
    """Stars, a violet veil and, at sat, the gold planet. Returns Saturn's empty."""
    K.world((.010, .008, .034), 1)
    M14.stars(n, 11)
    V.glow("sv", VIOLET, .30 * violet, (0, 56, 6), (60, 1, 22))
    V.glow("st", (.03, .30, .50), .22 * violet, (-22, 55, -4), (36, 1, 14))
    if sat is None:
        return None
    R = K.empty("saturn", sat)
    R.rotation_euler = (tilt, .22, 0)
    M14.saturn(R, r)
    K.light("SUN", (0, 0, 0), 3.6, (1, .95, .86), .02, (.55, 1., -.42))        # the real Sun: Saturn, ship and ground share it
    return R


def snow(seed=3., size=(60, 60), n=230, amp=1., flat=2.5, crack=None, wide=.9, deep=5.):
    """Powder: soft drifts, sparkle. crack = function x -> y of a tiger stripe that opens the ground (turquoise walls)."""
    m = K.pbr("sn", SNOW, .55, bump=.16, bscale=26, sss=.25, coat=.15)
    nt, b = m.node_tree, m.node_tree.nodes["Principled BSDF"]
    if crack:                                                # white on top, glowing turquoise down the walls
        N, L = nt.nodes.new, nt.links.new
        tc, sx, mr, cr = N("ShaderNodeTexCoord"), N("ShaderNodeSeparateXYZ"), N("ShaderNodeMapRange"), N("ShaderNodeValToRGB")
        L(tc.outputs["Object"], sx.inputs[0])
        L(sx.outputs[2], mr.inputs[0])
        mr.inputs[1].default_value, mr.inputs[2].default_value = -deep, -.15
        L(mr.outputs[0], cr.inputs[0])
        e = cr.color_ramp.elements
        e[0].color, e[1].color = (.01, .22, .42, 1), (*SNOW, 1)
        q = e.new(.72)
        q.color = (.08, .62, .80, 1)
        L(cr.outputs[0], b.inputs["Base Color"])
        inv = N("ShaderNodeMapRange")
        L(sx.outputs[2], inv.inputs[0])
        inv.inputs[1].default_value, inv.inputs[2].default_value, inv.inputs[3].default_value, inv.inputs[4].default_value = -deep, -.6, 1.3, 0.
        b.inputs["Emission Color"].default_value = (.03, .62, .90, 1)
        L(inv.outputs[0], b.inputs["Emission Strength"])

    def h(x, y):
        r = math.hypot(x, y)
        k = min(1, max(.10, (r - flat) / flat)) if flat else 1
        z = amp * k * (.75 * K.fbm(x * .11, y * .11, seed) + .10 * K.fbm(x * .5, y * .5, seed + 2, 4) + .012 * K.fbm(x * 3, y * 3, seed + 5, 3))
        if crack:
            d = abs(y - crack(x))
            w = wide * (1 + .25 * K.fbm(x * .8, y * .3, seed + 9, 3))
            if d < w * 1.9:
                u = min(1, max(0, (w * 1.9 - d) / (w * 1.1)))
                z += .28 * math.sin(PI * min(1, u * 1.5)) * (1 if u < .67 else 0) - deep * (u * u * (3 - 2 * u))
        return z
    return K.terrain("snow", m, size, n, h), h


def ice_blocks(n, box, seed=1, h=None, size=(.3, 1.1), avoid=2.2):
    """Slabs of clear blue ice that stick out of the powder."""
    m = K.pbr("ib", (.45, .80, .95), .08, coat=1., sss=.4, col2=(.75, .93, 1), cscale=1.4, bump=.25, bscale=3)
    r = random.Random(seed)
    O = []
    for i in range(n):
        for _ in range(30):
            x, y = r.uniform(*box[0]), r.uniform(*box[1])
            if math.hypot(x, y) > avoid:
                break
        s = r.uniform(*size)
        o = K.prim("ico_sphere", "ib", m, None, loc=(x, y, (h(x, y) if h else 0) + .2 * s), rot=(r.uniform(-.4, .4), r.uniform(-.4, .4), r.uniform(0, 6)), scale=(s * .5, s * .4, s * r.uniform(.9, 1.7)), subdivisions=1)
        o.data.polygons.foreach_set("use_smooth", [False] * len(o.data.polygons))
        md = o.modifiers.new("b", "BEVEL")
        md.width, md.segments = .03 * s, 2
        O.append(o)
    return O


class Jets:
    """Fountains out of a crack: thousands of grains as ONE mesh of small crystals (cheap), plus soft light columns."""

    def __init__(s, n, outlets, h=9., r0=.05, r1=1.3, size=.022, seed=1, es=1.5, col=(.75, .95, 1), glow_=.32):
        s.S, s.h, s.r0, s.r1 = outlets, h, r0, r1
        q = np.random.default_rng(seed)
        s.ph, s.k = q.random(n), q.uniform(.75, 1.25, n)
        s.i, a = q.integers(0, len(outlets), n), q.random(n) * 2 * PI
        d = np.sqrt(q.random(n))
        s.d, s.sz = np.stack([np.cos(a) * d, np.sin(a) * d], 1), size * q.uniform(.45, 1.6, n)
        c = np.array([(1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1.5), (0, 0, -1.5)], np.float32)
        t = [(0, 2, 4), (2, 1, 4), (1, 3, 4), (3, 0, 4), (2, 0, 5), (1, 2, 5), (3, 1, 5), (0, 3, 5)]
        s.c = c
        m = K.pbr("jt", col, .3, emit=col, es=es)
        s.o = K.mesh("jets", [(0, 0, 0)] * (6 * n), [tuple(6 * k + j for j in f) for k in range(n) for f in t], m, None, smooth=False)
        s.o.visible_shadow = False
        s.col = [V.glow("jg%d" % k, (.35, .80, 1), glow_, (p[0], p[1] + .05, p[2] + h * .46), (r1 * 1.0, 1, h * .60)) for k, p in enumerate(outlets)] if glow_ else []

    def move(s, t, power=1., speed=.55, lean=(0, 0)):
        u = (s.ph + t * speed * s.k * (.35 + .65 * power)) % 1.
        P = np.array(s.S, np.float32)[s.i]
        w = s.r0 + (s.r1 - s.r0) * u ** 1.25
        z = s.h * power * (u * 1.15 - .15 * u * u)
        p = np.stack([P[:, 0] + s.d[:, 0] * w + lean[0] * u * u, P[:, 1] + s.d[:, 1] * w + lean[1] * u * u, P[:, 2] + z], 1)
        sz = s.sz * np.minimum(1, 10 * u) * (1.1 - .75 * u) * (.35 + .65 * power)
        v = p[:, None, :] + s.c[None] * sz[:, None, None]
        s.o.data.vertices.foreach_set("co", v.astype(np.float32).ravel())
        s.o.data.update()
        for k, g in enumerate(s.col):
            g.scale = (s.r1 * (.75 + .25 * power), 1, s.h * .60 * power + 1e-3)
            g.location.z = s.S[k][2] + s.h * .46 * power


class Flakes:
    """Snow that hardly falls (one hundredth of our gravity)."""

    def __init__(s, n, box, seed=1, size=.012):
        q = np.random.default_rng(seed)
        s.lo, s.sp = np.array([b[0] for b in box], np.float32), np.array([b[1] - b[0] for b in box], np.float32)
        s.p, s.v = q.random((n, 3)), q.uniform(.6, 1.4, n)
        s.sz = size * q.uniform(.5, 1.6, n)
        s.c = np.array([(1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1)], np.float32)
        t = [(0, 2, 4), (2, 1, 4), (1, 3, 4), (3, 0, 4), (2, 0, 5), (1, 2, 5), (3, 1, 5), (0, 3, 5)]
        s.o = K.mesh("flakes", [(0, 0, 0)] * (6 * n), [tuple(6 * k + j for j in f) for k in range(n) for f in t], K.pbr("fl", (1, 1, 1), .3, emit=(.8, .93, 1), es=.9), None, smooth=False)
        s.o.visible_shadow = False

    def move(s, t, fall=.10, wind=(.05, 0)):
        p = s.p.copy()
        p[:, 2] = (p[:, 2] - t * fall * s.v / s.sp[2]) % 1
        p[:, 0] = (p[:, 0] + t * wind[0] * s.v / s.sp[0] + .01 * np.sin(t * 1.3 + s.p[:, 1] * 40)) % 1
        p[:, 1] = (p[:, 1] + t * wind[1] * s.v / s.sp[1]) % 1
        v = (s.lo + p * s.sp)[:, None, :] + s.c[None] * s.sz[:, None, None]
        s.o.data.vertices.foreach_set("co", v.astype(np.float32).ravel())
        s.o.data.update()


def puff(n=90, seed=1, size=.16):
    """A burst of powder. Returns a mover f(at, u, r): u 0..1."""
    m = K.pbr("pf", SNOW, .8, sss=.2)
    r = random.Random(seed)
    b = K.prim("ico_sphere", "pf", m, None, subdivisions=2)
    P = [(b if i == 0 else K.link(bpy.data.objects.new("pf", b.data)), r.uniform(0, 2 * PI), r.uniform(.3, 1), r.uniform(.2, 1), r.uniform(.4, 1.3)) for i in range(n)]

    def f(at, u, rad=2.):
        for o, a, d, h, k in P:
            q = 1 - (1 - u) ** 2
            o.location = (at[0] + math.cos(a) * d * rad * q, at[1] + math.sin(a) * d * rad * q, at[2] + h * rad * .55 * math.sin(PI * min(1, u * .8 + .02)))
            o.scale = (max(1e-4, size * k * math.sin(PI * min(1, max(0, u)))),) * 3
    return f


# ---------------------------------------------------------------- Cassini
def cassini(s=1.):
    """The ship with the big white dish, gold foil and a long thin arm for its magnetic compass. Dish looks up (+z)."""
    R = K.empty("cassini")
    fo = K.pbr("cg", (1., .46, .06), .34, .45, bump=.8, bscale=14, coat=.6)
    wh, dk, st = K.pbr("cw", (.93, .93, .90), .4, coat=.4), K.pbr("cd", (.03, .03, .04), .5), K.pbr("cs", (.6, .63, .67), .25, 1.)
    n, k = 72, 14
    v = [(1.0 * j / k * math.cos(2 * PI * i / n), 1.0 * j / k * math.sin(2 * PI * i / n), .95 + .34 * (j / k) ** 2) for j in range(k + 1) for i in range(n)]
    d = K.mesh("dish", v, [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for j in range(k) for i in range(n)], wh, R)
    md = d.modifiers.new("s", "SOLIDIFY")
    md.thickness = .03
    for a in (0, 2.1, 4.2):
        K.tube("cl", [(.55 * math.cos(a), .55 * math.sin(a), 1.05), (.06 * math.cos(a), .06 * math.sin(a), 1.62)], .014, st, R)
    K.prim("cylinder", "cf", wh, R, loc=(0, 0, 1.64), radius=.13, depth=.07, vertices=40, bevel=.02)
    K.prim("cylinder", "c0", dk, R, loc=(0, 0, .82), radius=.52, depth=.20, vertices=12, bevel=.03)
    K.prim("cylinder", "c1", fo, R, loc=(0, 0, .25), radius=.36, depth=1.0, vertices=14, bevel=.03)
    K.prim("cone", "c2", fo, R, loc=(0, 0, -.42), radius1=.42, radius2=.34, depth=.36, vertices=14)
    for x in (-.14, .14):
        K.prim("cone", "ce", st, R, loc=(x, 0, -.72), radius1=.13, radius2=.05, depth=.26, vertices=40)
    for a, z, q in ((.4, .45, .20), (1.6, .1, .24), (2.9, .5, .17), (4.0, .05, .22), (5.2, .35, .19)):
        K.prim("cube", "cb", fo if q > .19 else dk, R, loc=(.47 * math.cos(a), .47 * math.sin(a), z), rot=(0, 0, a), scale=(q * .7, q, q * 1.1), bevel=.02, size=2)
    A = K.empty("boom", (-.45, 0, .62), R)
    K.tube("bo", [(0, 0, 0), (-1.6, 0, .02), (-3.4, 0, .06)], .020, st, A)
    c = K.prim("cylinder", "mag", K.pbr("mgm", (.95, .25, .06), .3, coat=.6, emit=(1, .2, .02), es=.5), A, loc=(-3.4, 0, .06), rot=(0, PI / 2, 0), radius=.07, depth=.22, vertices=32, bevel=.02)
    R.scale = (s,) * 3
    return dict(root=R, boom=A, mag=c, dish=d)


def lights(k=1., tgt=(0, 0, 1), key=(-3.4, -4.2, 3.6)):
    """Sun on one side, Saturn's gold on the other, violet from behind."""
    K.light("AREA", key, 210 * k, (1, .95, .88), 1.3, tgt)
    K.light("AREA", (3.8, 1.6, 2.6), 170 * k, GOLD, 1.7, tgt)
    K.light("AREA", (-3.2, 3.2, 2.4), 170 * k, (.45, .30, 1), 1.6, tgt)
    M14.matte()
