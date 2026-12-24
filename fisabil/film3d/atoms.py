"""Proton and Electron, the pair of the channel's Shorts, as 3D characters for the film world (the flat ones live in fs_cartoon.py: same colours, same parts).
Units: the ball's radius is 1, the root is scaled. They face -y like Burghi, the origin is on the floor, a ball stands about 2.8 tall."""
import math

import bpy
import kit as K
from mathutils import Matrix, Vector

PI = math.pi
CZ = 1.81                                               # height of the ball's middle
SPEC = {"P": dict(col=(1., .46, .045), dark=(.80, .26, .015), eye=(.25, .15, .31), dx=.34), "E": dict(col=(.045, .66, .62), dark=(.01, .30, .32), eye=(.27, .16, .34), dx=.35)}
REST = ((-.98, -.12, -.78), (.98, -.12, -.78))           # hands: (x, y, z) from the ball's middle; first = -x


def half(name, mat, parent, up):
    """Half a ball (the upper or the lower half), smooth."""
    o = K.prim("uv_sphere", name, mat, parent, segments=48, ring_count=32)
    me = o.data
    import bmesh
    b = bmesh.new()
    b.from_mesh(me)
    bmesh.ops.delete(b, geom=[v for v in b.verts if (v.co.z < -.001 if up else v.co.z > .001)], context="VERTS")
    if not up:
        bmesh.ops.edgeloop_fill(b, edges=[e for e in b.edges if e.is_boundary])
    b.to_mesh(me)
    b.free()
    me.polygons.foreach_set("use_smooth", [True] * len(me.polygons))
    return o


def bolt(name, pts, mat, parent, th=.11):
    """A flat zigzag with thickness."""
    n = len(pts)
    v = [(x, -th, z) for x, z in pts] + [(x, th, z) for x, z in pts]
    f = [tuple(range(n)), tuple(range(2 * n - 1, n - 1, -1))] + [(i, n + i, n + (i + 1) % n, (i + 1) % n) for i in range(n)]
    o = K.mesh(name, v, f, mat, parent, False)
    m = o.modifiers.new("b", "BEVEL")
    m.width, m.segments = .045, 4
    return o


def atom(who, loc=(0, 0, 0), rz=0., R=.33):
    s = SPEC[who]
    root = K.empty(who + "_root", loc)
    root.rotation_euler, root.scale = (0, 0, rz), (R,) * 3
    body = K.pbr(who + "_body", s["col"], .28, coat=.7, sss=.12)
    ink = K.pbr(who + "_ink", (.012, .013, .024), .30, coat=.5)
    lidm = K.pbr(who + "_lm", tuple(c * .86 for c in s["col"]), .62, sss=.12)
    white = K.pbr(who + "_wh", (.93, .94, .96), .22, coat=.8)
    glove = K.pbr(who + "_gl", (.90, .90, .92), .55, sss=.1)
    red = K.pbr(who + "_rd", (.80, .05, .03), .35, coat=.4)
    B = K.empty(who + "_b", (0, 0, CZ), root)
    K.prim("uv_sphere", "ball", body, B, segments=96, ring_count=64)
    if who == "E":
        gold = K.pbr("E_gold", (1., .52, .04), .26, coat=.8)
        for p in ([(-.24, .80), (.05, 1.40), (-.04, 1.14), (.28, 1.56), (.20, .80)], [(-.56, .66), (-.70, 1.18), (-.52, 1.04), (-.46, 1.34), (-.22, .82)], [(.28, .82), (.46, 1.22), (.44, 1.02), (.74, 1.14), (.55, .66)]):
            bolt("hair", p, gold, B)
    else:
        cy = K.pbr("P_cy", (.02, .50, .52), .25, coat=.8)
        q = K.empty("P_belt", (0, 0, -.50), B)
        q.rotation_euler = (.10, -.12, 0)
        K.prim("torus", "belt", cy, q, major_radius=.985, minor_radius=.055, major_segments=128, minor_segments=20)
        o = K.empty("P_orb", (0, 0, 0), q)
        K.prim("uv_sphere", "dot", K.pbr("P_dot", (.10, .85, .80), .2, coat=1., emit=(.1, .9, .85), es=.6), o, loc=(0, -1.0, 0), scale=(.125,) * 3)
    ex, ey, ez = s["eye"]
    for k in (-1, 1):
        x, z = k * s["dx"], .20
        e = K.empty("%s_eye.%d" % (who, k), (x, -.90 * math.sqrt(1 - x * x - z * z), z), B)
        e.rotation_euler = (-.18, 0, k * .30)
        K.prim("uv_sphere", "ew", white, e, scale=(ex, ey, ez), segments=48, ring_count=32)
        p = K.empty("%s_pup.%d" % (who, k), (0, -ey * .86, 0), e)
        K.prim("uv_sphere", "pu", ink, p, scale=(.125, .04, .155), segments=32, ring_count=20)
        K.prim("uv_sphere", "hl", K.pbr("hl", (1, 1, 1), .2, emit=(1, 1, 1), es=1.), p, loc=(-.045, -.035, .06), scale=(.035, .012, .04), segments=16, ring_count=10)
        q = K.empty("%s_lids.%d" % (who, k), (0, 0, 0), e)          # the turn happens in the unit ball, the flattening after it: the lid stays on the eye at every angle
        q.scale = (ex * 1.08, ey * 1.34, ez * 1.07)
        half("%s_lidm.%d" % (who, k), lidm, K.empty("%s_lid.%d" % (who, k), (0, 0, 0), q), True)
        w = K.empty("%s_brow.%d" % (who, k), (0, -.10, ez + .13), e)
        K.tube("brow", [(-ex * .85, .04, -.02), (0, 0, .045), (ex * .85, .04, -.02)], .042, ink, w)
    M = K.empty(who + "_mouth", (0, -.915, -.34), B)
    M.rotation_euler = (.34, 0, 0)
    g = K.empty(who + "_grin", (0, 0, .06), M)
    dk = K.pbr(who + "_mo", (.10, .008, .012), .5)
    half("gr", dk, g, False)
    K.prim("uv_sphere", "to", K.pbr(who + "_to", (.80, .16, .12), .4, coat=.4), g, loc=(0, -.45, -.74), scale=(.55, .55, .26), segments=32, ring_count=20)
    K.prim("cube", "te", white, g, loc=(0, -.72, -.11), scale=(.72, .28, .10), bevel=.05, size=2)
    sm = K.empty(who + "_smile", (0, .012, 0), M)
    K.tube("sm", [(-.27, .05, .06), (-.10, -.015, -.035), (.10, -.015, -.035), (.27, .05, .06)], .034, ink, sm)
    for k in (-1, 1):
        for nm, n in (("arm", 3), ("leg", 3)):
            K.tube("%s_%s.%d" % (who, nm, k), [(0, 0, i * .1) for i in range(n)], .062 if nm == "arm" else .068, ink, B if nm == "arm" else root)
        h = K.empty("%s_hand.%d" % (who, k), (0, 0, 0), B)
        h.rotation_mode = "QUATERNION"
        K.prim("uv_sphere", "pm", glove, h, loc=(0, 0, .10), scale=(.19, .125, .19), segments=32, ring_count=20)
        K.prim("torus", "cu", glove, h, loc=(0, 0, -.045), major_radius=.085, minor_radius=.042, major_segments=32)
        for i in (-1, 0, 1):
            f = K.prim("uv_sphere", "fi", glove, h, loc=(i * .115, 0, .30 - .035 * abs(i)), scale=(.066, .066, .135), segments=24, ring_count=16)
            f.rotation_euler = (0, i * .28, 0)
        f = K.prim("uv_sphere", "th", glove, h, loc=(-k * .20, -.02, .10), scale=(.062, .062, .115), segments=24, ring_count=16)
        f.rotation_euler = (0, -k * .95, 0)
        a = K.empty("%s_foot.%d" % (who, k), (k * .45, 0, 0), root)
        K.prim("uv_sphere", "shoe", glove, a, loc=(0, -.10, .15), scale=(.205, .34, .165), segments=40, ring_count=24)
        K.prim("cylinder", "sole", red, a, loc=(0, -.10, .035), scale=(.215, .35, .035), radius=1., depth=2., vertices=48, bevel=.02)
    return root


def curve(o, pts):
    sp = o.data.splines[0]
    for b, p in zip(sp.bezier_points, pts):
        b.co = p


def pose(who, t, hands=REST, look=(0, 0), lid=0., brow=0., lift=0., grin=0., wide=0., hop=0., lean=0., turn=0., squash=0., feet=0., point=None):
    """hands: two (x, y, z); look -1..1; lid 0 open .. 1 shut; brow > 0 = worried; grin 0 (closed smile) .. 1 (laughing); hop in ball radii; feet = legs swing (rad)."""
    O = bpy.data.objects
    br = .018 * math.sin(t * 2.4 + (1.3 if who == "E" else 0)) + squash
    B = O[who + "_b"]
    B.location = (0, 0, CZ + hop + .5 * squash)
    B.rotation_euler = (0, lean, turn)
    B.scale = (1 - .5 * br, 1 - .5 * br, 1 + br)
    s = SPEC[who]
    ph = (t + (.9 if who == "E" else 0)) % 3.3
    bl = max(0., 1 - abs(ph - 2.9) / .09)
    for k in (-1, 1):
        O["%s_pup.%d" % (who, k)].location = (look[0] * .115, -s["eye"][1] * (.90 - .10 * abs(look[0]) - .08 * abs(look[1])), look[1] * .13)
        O["%s_pup.%d" % (who, k)].scale = (1 - .30 * wide,) * 3
        O["%s_eye.%d" % (who, k)].scale = (1 + .12 * wide, 1, 1 + .16 * wide)
        O["%s_lid.%d" % (who, k)].rotation_euler = (K.lerp(-1.35, 1.25, max(lid, bl)), 0, 0)
        O["%s_brow.%d" % (who, k)].rotation_euler = (0, -k * brow * -1, 0)
        O["%s_brow.%d" % (who, k)].location.z = s["eye"][2] + .13 + .14 * lift + .05 * wide
    g = O[who + "_grin"]
    g.scale = (.31, .13, max(.01, .38 * grin))
    for c in g.children:
        c.hide_render = grin < .06
    for c in O[who + "_smile"].children:
        c.hide_render = grin >= .06
    for i, k in enumerate((-1, 1)):
        a, h = Vector((k * .90, -.05, -.06)), Vector(hands[i])
        d = h - a
        side = Vector((k * .35, .12, -.30)) * max(.15, 1.15 - d.length)
        m = (a + h) / 2 + side
        curve(O["%s_arm.%d" % (who, k)], (a, m, h))
        q = (h - m).normalized() if point is None or point[i] is None else Vector(point[i]).normalized()
        up = Vector((0, -1, 0))
        x = up.cross(q)
        x = x.normalized() if x.length > .2 else Vector((1, 0, 0))
        y = q.cross(x)
        O["%s_hand.%d" % (who, k)].location = h
        O["%s_hand.%d" % (who, k)].rotation_quaternion = Matrix((x, y, q)).transposed().to_quaternion()
        f = Vector((k * .45, -.10 - .5 * math.sin(feet) * k, max(0, hop * .75 + .25 * max(0, math.cos(feet) * k) * (feet != 0))))
        O["%s_foot.%d" % (who, k)].location = (f.x, f.y + .10, f.z)
        O["%s_foot.%d" % (who, k)].rotation_euler = (.5 * min(1, hop), 0, 0)
        hp = Vector((k * .36, 0, CZ + hop - .80))
        curve(O["%s_leg.%d" % (who, k)], (hp, (hp + f) / 2 + Vector((k * .08, -.10, 0)), (f.x, f.y + .10, f.z + .20)))
    if who == "P":
        O["P_orb"].rotation_euler = (0, 0, t * 2.6)
