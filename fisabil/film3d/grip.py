"""Hands that really hold things. live() calls run() after every picture: the hand goes to the thing and closes on it, wherever the thing moves.

A scene (or grips.json, "scene_file.shot") names its grips, each a dict:
  who "Z" or "B", side 1 (their left, +x) or -1; obj = name of the thing (the first one that starts so; "name#1" = the second);
  how: "rod" (axis + r: a handle), "edge" (nrm + inn: a sheet or a rim, inn points into it), "tray" (nrm up: it lies on the palm), "side" (nrm out of the face: a palm on a box or a ball);
  p = the point that is held, all in the thing's own space (world=True: in the world's); w = how wide the claw opens (default from r);
  t0, t1 = seconds in the shot when the hand closes and opens (missing = always); ease = how long the reach takes; off = the thing moves by this first (world).
"""
import json
import math
import os
import sys

try:
    import bpy
    import kit as K
    from mathutils import Matrix, Quaternion, Vector
except ImportError:
    pass
HERE = os.path.dirname(os.path.abspath(__file__))
TABLE = os.path.join(HERE, "grips.json")
FING = ("Index", "Middle", "Ring", "Pinky")
LOG = []
MEM = {}


def table(scene, shot):
    if not hasattr(table, "d"):
        table.d = json.load(open(TABLE, encoding="utf-8")) if os.path.exists(TABLE) else {}
    return table.d.get("%s.%s" % (scene, shot), [])


def thing(name):
    n, _, k = name.partition("#")
    L = sorted((o for o in bpy.data.objects if o.name == n or (o.name.startswith(n + ".") and o.name[len(n) + 1:].isdigit())), key=lambda o: o.name)
    return L[int(k or 0)]


def frame(o, g):
    """The grip in the world: point, main direction, second direction."""
    M = Matrix() if g.get("world") else o.matrix_world
    R = M.to_3x3().normalized()
    d = lambda k, v: (R @ Vector(g.get(k, v))).normalized()
    return M @ Vector(g.get("p", (0, 0, 0))), d("axis", (0, 0, 1)), d("nrm", (0, -1, 0)), d("inn", (0, 0, 1))


def basis(x, z):
    """Rotation with these x and z directions."""
    x, z = x.normalized(), z.normalized()
    y = z.cross(x).normalized()
    return Matrix((x, y, x.cross(y))).transposed()


def bend(r):
    """Finger joints around a rod of this radius."""
    a = [2 * math.atan(l / 2 / (r + .012)) for l in (.050, .054, .034, .033)]
    return [min(1.55, v) for v in ((a[0] + a[1]) / 2, (a[1] + a[2]) / 2, (a[2] + a[3]) / 2)]


def z_pose(g, P, A, N, I, sho, up, s, body):
    """Every natural way to hold it, and the easiest one for the wrist. Returns (rotation, wrist point)."""
    how, r, out = g.get("how", "rod"), g.get("r", .015), []
    n = 24
    for k in range(n):
        q = Quaternion((A if how == "rod" else N), 2 * math.pi * k / n)
        e = (A if how == "rod" else N).orthogonal().normalized()
        e.rotate(q)
        if how == "rod":                                       # palm looks along -e' ; fingers across the rod
            for f in (-1, 1):
                z = e
                x = (A * f).cross(z) * 1.
                out.append((basis(x, z), Vector((s * (.100 - (r + .012) * math.tan(bend(r)[0] / 2)), -.012, -(r + .021)))))
        elif how == "edge":
            z = N * (1 if k % 2 else -1)                       # the hand may come at a slant
            x = (I - z * I.dot(z)).normalized()
            x.rotate(Quaternion(N, (k // 2 - 5.5) / 5.5))
            out.append((basis(x, z), Vector((s * .110, -.045, -.046))))
        else:
            z = -N if how == "tray" else N                     # tray: the palm looks up; side: it looks into the face
            out.append((basis(e, z), Vector((s * .110, -.005, -.030))))
    best, bc = None, 1e9
    for R0, off in out:
        R = R0 @ Matrix.Diagonal((s, s, 1)) if s < 0 else R0   # the right hand's fingers look to -x
        W = P - R @ off
        f = (W - sho)
        d = f.length
        f = f.normalized()
        X, thumb, palm = R @ Vector((s, 0, 0)), R @ Vector((0, -1, 0)), R @ Vector((0, 0, -1))
        med = body @ Vector((-s, 0, 0))
        c = 2.2 * (1 - X.dot(f)) + .7 * (1 - thumb.dot((up + .5 * med).normalized())) + .5 * max(0, -palm.dot(med)) + 12 * max(0, d - .46) + g.get("bias", 0) * thumb.dot(up)
        if c < bc:
            best, bc = (R, W), c
    return best


def z_fingers(rig, sd, how, r, k):
    """k 0 = open and ready, 1 = closed on it."""
    P = rig.pose.bones
    c = {"rod": bend(r), "edge": (.20, .10, .06), "tray": (.03, .06, .04), "side": (.06, .10, .08)}[how]
    op = [v * .35 for v in c]
    for i, n in enumerate(FING):
        for q in (0, 1, 2):
            v = K.lerp(op[q], c[q] * (1 + .04 * i), k)
            b = P["FK-Finger_%s%d.%s" % (n, q + 1, sd)]
            b.rotation_euler.x = K.lerp(b.rotation_euler.x, v, min(1, k * 1.5 + .4))
    th = {"rod": (.55, .45, .55), "edge": (.25, .12, .05), "tray": (-.35, -.15, 0), "side": (-.25, 0, .05)}[how]
    if how == "rod":
        th = [v * (1.15 if r < .03 else max(.3, 1.15 - (r - .03) * 12)) for v in th]
    for q in (1, 2, 3):
        b = P["FK-Finger_Thumb%d.%s" % (q, sd)]
        b.rotation_euler.x = K.lerp(b.rotation_euler.x, th[q - 1], k)


def do_z(g, o, k, key):
    rig, s = rig_of(g), g.get("side", 1)
    sd = "L" if s > 0 else "R"
    P, A, N, I = frame(o, g)
    Wi = rig.matrix_world.inverted()
    Ri = Wi.to_3x3().normalized()
    P, A, N, I = Wi @ P, Ri @ A, Ri @ N, Ri @ I
    sho = rig.pose.bones["ORG-UpperArm." + sd].head.copy()
    Or = (Ri @ (o.matrix_world.to_3x3().normalized())) if not g.get("world") else Matrix.Identity(3)
    if key not in MEM:                                         # the hand and the thing are one: the choice is made once
        R, W = z_pose(g, P, A, N, I, sho, Vector((0, 0, 1)), s, Matrix.Identity(3))
        MEM[key] = (Or.inverted() @ R, Or.inverted() @ (W - P))
    R, W = Or @ MEM[key][0], P + Or @ MEM[key][1]
    b = rig.pose.bones["IK-MSTR-Wrist." + sd]
    M0, Ti = K.WREST[sd]
    now = (b.matrix @ (Ti @ M0).inverted())
    q = now.to_quaternion().slerp(R.to_quaternion(), k)
    loc = now.translation.lerp(W, k)
    b.matrix = Matrix.Translation(loc) @ q.to_matrix().to_4x4() @ Ti @ M0
    z_fingers(rig, sd, g.get("how", "rod"), g.get("r", .015), k ** 3)
    bpy.context.view_layer.update()
    LOG.append(("Z", s, round((W - sho).length, 3), .485))


def b_parts(g):
    """The hose, the hand and the two claws of one side, with their first shapes."""
    s = g.get("side", 1)
    A = thing(g.get("arm", "b_arm") + ".%d" % s) if g.get("arm") else bpy.data.objects["b_arm.%d" % s]
    H = next(c for c in A.children if c.name.startswith("b_hand"))
    hose = next(c for c in A.children if c.type == "CURVE")
    claws = [c for c in H.children if c.type == "CURVE"][:2]
    return s, A, H, hose, claws


def do_b(g, o, k, key):
    s, A, H, hose, claws = b_parts(g)
    P, X, N, I = frame(o, g)
    how, r = g.get("how", "rod"), g.get("r", .015)
    MA = A.matrix_world
    sc = MA.to_scale().x
    if (key, "b") not in MEM:
        pt = lambda c: [tuple(q.co) for q in c.data.splines[0].bezier_points]
        MEM[(key, "b")] = (H.matrix_basis.copy(), pt(hose), [pt(c) for c in claws])
        MEM.setdefault("hands", []).append((H, H.matrix_basis.copy()))
    H0, h0, c0 = MEM[(key, "b")]
    a = (P - MA.translation).normalized()                      # the way the arm comes
    if how == "rod":
        d = (a - X * a.dot(X)).normalized()
        pin = X.cross(d)
        w = g.get("w", 2 * r)
    elif how == "edge":
        d, pin, w = I, N, g.get("w", .01)
    elif how == "side":
        d = -N
        pin = d.cross(Vector((0, 0, 1)))
        pin = pin if pin.length > .1 else Vector((1, 0, 0))
        w = g.get("w", .10)
    else:                                                      # tray: the open claw carries it from below
        d = (a * .8 + Vector((0, 0, .6))).normalized()
        pin = d.cross(N)
        w = g.get("w", .10)
    pin.normalize()
    if pin.dot(MA.to_3x3() @ Vector((1, 0, 0))) < 0:
        pin = -pin
    R1 = basis(pin, -d)                                        # claws look along -z and open along x
    tip = {"rod": .098, "edge": .108, "side": .118, "tray": .085}[how]
    W1 = P - d * tip * sc
    M0 = MA @ H0
    q = M0.to_quaternion().slerp(R1.to_quaternion(), k)
    loc = M0.translation.lerp(W1, k)
    H.matrix_basis = MA.inverted() @ (Matrix.Translation(loc) @ q.to_matrix().to_4x4() @ Matrix.Scale(sc, 4))
    e = H.matrix_basis.translation + H.matrix_basis.to_3x3() @ Vector((0, 0, .012))
    L = max(.32, e.length * 1.02)
    m = e / 2 + (Vector((s * .75, .25, -1)) - e.normalized() * Vector((s * .75, .25, -1)).dot(e.normalized())).normalized() * math.sqrt(max(0, L * L - e.length_squared)) * .5
    pts = [Vector(h0[0]), m, e]
    for i, (b, p0) in enumerate(zip(hose.data.splines[0].bezier_points, h0)):
        p = Vector(p0).lerp(pts[i], 1. if k > 0 else 0.)
        if i == 1 and k < 1:
            p = Vector(p0).lerp(m, k)
        t = ((pts[min(i + 1, 2)] - pts[max(i - 1, 0)]) / 6)
        b.handle_left_type = b.handle_right_type = "FREE"
        b.co, b.handle_left, b.handle_right = p, p - t, p + t
    k3 = k ** 3
    for c, p0 in zip(claws, c0):
        u = 1 if p0[1][0] > 0 else -1
        half = w / 2 / sc + .010
        ang = math.asin(max(-.5, min(.95, (half - .02) / .10)))
        ang = K.lerp(max(ang, .1) + .35 * min(1, k * 2), ang, k3)
        c.matrix_basis = Matrix.Translation((u * .02, 0, -.02)) @ Matrix.Rotation(-u * ang, 4, "Y") @ Matrix.Translation((-u * .02, 0, .02))
    LOG.append(("B", s, round(e.length, 3), .6))


def shift(o, off):
    """Move it by off. reset() puts it back before the next picture, so that nothing is moved twice."""
    MEM.setdefault("back", []).append((o, o.location.copy()))
    o.location = o.location + Vector(off)
    bpy.context.view_layer.update()


def worn(rig):
    """What Ziad wears but the rig does not carry: the scarf at his feet's origin, the hat of the scene."""
    if (rig.name, "worn") not in MEM:
        L = [o for o in bpy.data.objects if o.name.startswith("zsc") and not o.parent and (o.location - rig.location).length < .05]
        for m in list(sys.modules.values()):
            h = getattr(m, "HATS", None)
            if isinstance(h, dict) and rig.name in h and isinstance(h[rig.name], tuple) and h[rig.name][0] not in L:
                L.append(h[rig.name][0])
        MEM[(rig.name, "worn")] = L
    return MEM[(rig.name, "worn")]


def root_of(o):
    while o.parent:
        o = o.parent
    return o


def rig_of(g):
    return sorted((q for q in bpy.data.objects if q.type == "ARMATURE" and q.name.startswith("RIG")), key=lambda q: q.name)[g.get("n", 0)]


def reset():
    """Before a picture is posed: the claws go home and what was moved goes back, for scenes that hang a thing on "wherever the claw is"."""
    try:
        for H, M in MEM.get("hands", ()):
            H.matrix_basis = M.copy()
        back = MEM.pop("back", ())
        for o, at in reversed(back):
            o.location = at
        if back:
            bpy.context.view_layer.update()
    except ReferenceError:                                     # the shot before this one: its people are gone
        MEM.clear()


def run(scene, shot, lt):
    G = table(scene, shot)
    if not G:
        return
    if MEM.get("shot") != (scene, shot, bpy.context.scene.name, len(bpy.data.objects)):
        MEM.clear()
        MEM["shot"] = (scene, shot, bpy.context.scene.name, len(bpy.data.objects))
    bpy.context.view_layer.update()
    del LOG[:]
    for i, g in enumerate(G):
        o = thing(g["obj"]) if not g.get("world") else None
        if o and g.get("off"):
            shift(o, g["off"])
        if o and "rot" in g:                                   # a held thing does not turn by itself (None = leave this axis)
            o.rotation_euler = [a if r is None else r for a, r in zip(o.rotation_euler, g["rot"])]
            bpy.context.view_layer.update()
        if g.get("body"):                                      # the character steps closer to it
            who = rig_of(g) if g["who"] == "Z" else root_of(b_parts(g)[1])
            for q in [who] + (worn(who) if g["who"] == "Z" else []):
                shift(q, g["body"])
        e, k = g.get("ease", .35), 1.
        if "t0" in g:
            k = K.ease(K.seg(lt, g["t0"] - e, g["t0"]))
        if "t1" in g:
            k *= 1 - K.ease(K.seg(lt, g["t1"], g["t1"] + e))
        if k <= 0 and g["who"] == "Z":
            continue
        (do_z if g["who"] == "Z" else do_b)(g, o, k, i)
    bpy.context.view_layer.update()
    if os.environ.get("GRIPLOG"):
        print("[grip]", shot, LOG, flush=True)
