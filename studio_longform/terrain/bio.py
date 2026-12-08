# -*- coding: utf-8 -*-
"""Blender: procedural 3D "inside the body" hero shots for the Beyond Obvious long-forms.

Run:  xvfb-run -a blender -b -noaudio -P bio.py
Env:  TERRAIN_DIR (folder with shot.json), TERRAIN_OUT (frames), TERRAIN_RES, TERRAIN_FRAMES (as flyover.py)
shot.json: {"kind": "bio", "bio": "dna" | "divide" | "neurons" | "blood", "seconds": 10, "fps": 30,
            "seed": 3, "samples": 24}
Everything here is built from code (no downloaded models), so the shots are ours to use.
"""
import os, json, math, random
import bpy, bmesh
from mathutils import Vector

D = os.environ["TERRAIN_DIR"]; OUT = os.environ.get("TERRAIN_OUT", os.path.join(D, "frames"))
cfg = json.load(open(os.path.join(D, "shot.json")))
RW, RH = map(int, os.environ.get("TERRAIN_RES", "1920x1080").split("x"))
KIND = cfg["bio"]; R = random.Random(cfg.get("seed", 3))
FPS = cfg.get("fps", 30); N = int(cfg.get("seconds", 10) * FPS)

bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene; sc.render.fps = FPS; sc.frame_start = 1; sc.frame_end = N


def mat(name, base, emit=None, strength=0.0, rough=0.4, alpha=1.0, trans=0.0, sss=0.0):
    m = bpy.data.materials.new(name); m.use_nodes = True
    b = m.node_tree.nodes.get("Principled BSDF")
    b.inputs["Base Color"].default_value = (*base, 1)
    b.inputs["Roughness"].default_value = rough
    if emit:
        b.inputs["Emission Color"].default_value = (*emit, 1); b.inputs["Emission Strength"].default_value = strength
    if trans:
        b.inputs["Transmission Weight"].default_value = trans
    if sss:
        b.inputs["Subsurface Weight"].default_value = sss
    if alpha < 1:
        b.inputs["Alpha"].default_value = alpha
        try:
            m.surface_render_method = "BLENDED"
        except Exception:
            pass
    return m


def world(col, strength=1.0):
    w = bpy.data.worlds.new("w"); sc.world = w; w.use_nodes = True
    bg = w.node_tree.nodes["Background"]; bg.inputs["Color"].default_value = (*col, 1)
    bg.inputs["Strength"].default_value = strength


def light(kind, loc, energy, col=(1, 1, 1), size=1.0, rot=(0, 0, 0)):
    l = bpy.data.lights.new("l", kind); l.energy = energy; l.color = col
    if hasattr(l, "size"):
        l.size = size
    o = bpy.data.objects.new("l", l); o.location = loc; o.rotation_euler = rot; sc.collection.objects.link(o)
    return o


def camera(lens=40, focus=None, fstop=2.8):
    cam = bpy.data.cameras.new("cam"); cam.lens = lens; cam.clip_start = 0.01; cam.clip_end = 500
    co = bpy.data.objects.new("cam", cam); sc.collection.objects.link(co); sc.camera = co
    if focus is not None:
        cam.dof.use_dof = True; cam.dof.focus_object = focus; cam.dof.aperture_fstop = fstop
    tgt = bpy.data.objects.new("tgt", None); sc.collection.objects.link(tgt)
    c = co.constraints.new("TRACK_TO"); c.target = tgt; c.track_axis = "TRACK_NEGATIVE_Z"; c.up_axis = "UP_Y"
    return co, tgt


def key(o, attr, frames_vals):
    for f, v in frames_vals:
        setattr(o, attr, v); o.keyframe_insert(attr, frame=f)


def sphere(loc, r, m, seg=24):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=r, location=loc, segments=seg, ring_count=seg // 2)
    o = bpy.context.active_object; o.data.materials.append(m); bpy.ops.object.shade_smooth(); return o


def tube(p0, p1, r, m):
    d = Vector(p1) - Vector(p0)
    bpy.ops.mesh.primitive_cylinder_add(radius=r, depth=d.length, location=(Vector(p0) + Vector(p1)) / 2, vertices=12)
    o = bpy.context.active_object; o.rotation_mode = "QUATERNION"; o.rotation_quaternion = d.to_track_quat("Z", "Y")
    o.data.materials.append(m); bpy.ops.object.shade_smooth(); return o


def motes(n, spread, m, r=0.02):
    """Floating specks in the background (depth cue)."""
    for _ in range(n):
        sphere((R.uniform(-spread, spread), R.uniform(-spread, spread), R.uniform(-spread, spread)), r * R.uniform(0.5, 1.6), m, seg=8)


# ---------------------------------------------------------------- shots
def shot_dna():
    world((0.004, 0.008, 0.025))
    root = bpy.data.objects.new("helix", None); sc.collection.objects.link(root)
    mA = mat("bbA", (0.05, 0.35, 1.0), emit=(0.05, 0.35, 1.0), strength=2.0, rough=0.2)
    mB = mat("bbB", (1.0, 0.55, 0.05), emit=(1.0, 0.45, 0.05), strength=2.0, rough=0.2)
    pairs = [mat("p%d" % i, c, emit=c, strength=0.6, rough=0.35) for i, c in
             enumerate([(0.2, 0.9, 0.7), (1.0, 0.35, 0.4), (0.6, 0.45, 1.0), (1.0, 0.85, 0.3)])]
    turns, per, rad, rise = 8, 10, 1.0, 0.34
    n = turns * per
    prev = None
    for i in range(n):
        a = 2 * math.pi * i / per; z = (i - n / 2) * rise
        pa = (rad * math.cos(a), rad * math.sin(a), z); pb = (rad * math.cos(a + 2.4), rad * math.sin(a + 2.4), z)
        for p, mm in ((pa, mA), (pb, mB)):
            o = sphere(p, 0.11, mm, seg=16); o.parent = root
        if prev:
            o = tube(prev[0], pa, 0.07, mA); o.parent = root
            o = tube(prev[1], pb, 0.07, mB); o.parent = root
        prev = (pa, pb)
        mid = ((pa[0] + pb[0]) / 2, (pa[1] + pb[1]) / 2, z)
        k = R.randrange(4)
        o = tube(pa, mid, 0.045, pairs[k]); o.parent = root
        o = tube(mid, pb, 0.045, pairs[(k + 2) % 4]); o.parent = root
    key(root, "rotation_euler", [(1, (0, 0, 0)), (N, (0, 0, math.radians(110)))])
    md = mat("mote", (0.4, 0.6, 1.0), emit=(0.4, 0.6, 1.0), strength=2.0); motes(120, 9, md)
    light("AREA", (4, -4, 5), 600, (0.7, 0.8, 1.0), size=4, rot=(math.radians(40), 0, math.radians(45)))
    light("AREA", (-5, 3, -2), 300, (1.0, 0.7, 0.4), size=4, rot=(math.radians(-60), 0, math.radians(-120)))
    co, tgt = camera(lens=50, focus=tgt_dummy((0, 0, 0)), fstop=1.2)
    key(co, "location", [(1, Vector((6.5, -3.0, -9.0))), (N, Vector((5.5, -3.5, 3.0)))])
    key(tgt, "location", [(1, Vector((0, 0, -6.0))), (N, Vector((0, 0, 3.5)))])
    co.data.dof.focus_object = tgt


def tgt_dummy(loc):
    e = bpy.data.objects.new("focus", None); e.location = loc; sc.collection.objects.link(e); return e


def shot_divide():
    world((0.01, 0.004, 0.012))
    mb = bpy.data.metaballs.new("cell"); mb.resolution = 0.06; mb.render_resolution = 0.03
    ob = bpy.data.objects.new("cell", mb); sc.collection.objects.link(ob)
    mc = bpy.data.materials.new("membrane"); mc.use_nodes = True; nt = mc.node_tree
    for nd in list(nt.nodes):
        if nd.type != "OUTPUT_MATERIAL":
            nt.nodes.remove(nd)
    lw = nt.nodes.new("ShaderNodeLayerWeight"); lw.inputs["Blend"].default_value = 0.35
    em = nt.nodes.new("ShaderNodeEmission"); em.inputs["Color"].default_value = (1.0, 0.45, 0.55, 1); em.inputs["Strength"].default_value = 3.0
    tr = nt.nodes.new("ShaderNodeBsdfTransparent")
    mx = nt.nodes.new("ShaderNodeMixShader")
    nt.links.new(lw.outputs["Facing"], mx.inputs["Fac"]); nt.links.new(tr.outputs[0], mx.inputs[1]); nt.links.new(em.outputs[0], mx.inputs[2])
    nt.links.new(mx.outputs[0], nt.nodes["Material Output"].inputs["Surface"])
    try:
        mc.surface_render_method = "BLENDED"
    except Exception:
        pass
    mb.materials.append(mc)
    e1 = mb.elements.new(); e1.radius = 1.6; e2 = mb.elements.new(); e2.radius = 1.6
    mn = mat("nucleus", (0.35, 0.15, 0.9), emit=(0.45, 0.2, 1.0), strength=1.6)
    n1 = sphere((0, 0, 0), 0.55, mn); n2 = sphere((0, 0, 0), 0.55, mn)
    for f in range(1, N + 1, 3):
        t = (f - 1) / (N - 1); s = 0.5 - 0.5 * math.cos(math.pi * min(1, max(0, (t - 0.15) / 0.75)))
        x = 0.05 + 1.55 * s
        e1.co = (-x, 0, 0); e2.co = (x, 0, 0)
        e1.keyframe_insert("co", frame=f); e2.keyframe_insert("co", frame=f)
        for nn, sgn in ((n1, -1), (n2, 1)):
            nn.location = (sgn * x * 1.05, 0, 0); nn.keyframe_insert("location", frame=f)
    md = mat("mote", (1.0, 0.6, 0.7), emit=(1.0, 0.5, 0.6), strength=1.5); motes(90, 8, md, r=0.03)
    light("AREA", (3, -4, 4), 700, (1.0, 0.85, 0.85), size=5, rot=(math.radians(45), 0, math.radians(35)))
    light("AREA", (-4, 4, -1), 400, (0.6, 0.7, 1.0), size=5, rot=(math.radians(-80), 0, math.radians(-135)))
    co, tgt = camera(lens=50, focus=tgt_dummy((0, 0, 0)), fstop=2.8)
    key(co, "location", [(1, Vector((1.0, -7.5, 2.2))), (N, Vector((-1.2, -6.8, 1.4)))])
    co.data.dof.focus_object = tgt


def shot_neurons():
    world((0.003, 0.004, 0.015))
    ms = mat("soma", (0.2, 0.45, 1.0), emit=(0.15, 0.45, 1.0), strength=2.2, rough=0.3)
    md = mat("dend", (0.15, 0.2, 0.6), emit=(0.35, 0.25, 0.95), strength=1.6, rough=0.4)
    mp = mat("spike", (1.0, 0.85, 0.4), emit=(1.0, 0.8, 0.35), strength=25.0)
    somas = [Vector((R.uniform(-7, 7), R.uniform(-7, 7), R.uniform(-3, 3))) for _ in range(34)]
    for p in somas:
        sphere(p, R.uniform(0.18, 0.3), ms, seg=16)
    curves = []
    for i, p in enumerate(somas):
        near = sorted(somas, key=lambda q: (q - p).length)[1:4]
        for q in near[:R.randint(2, 3)]:
            cu = bpy.data.curves.new("c", "CURVE"); cu.dimensions = "3D"; cu.bevel_depth = 0.013; cu.bevel_resolution = 2
            sp = cu.splines.new("BEZIER"); sp.bezier_points.add(1)
            mid = (p + q) / 2 + Vector((R.uniform(-1, 1), R.uniform(-1, 1), R.uniform(-1, 1)))
            for bp, pos in zip(sp.bezier_points, (p, q)):
                bp.co = pos; bp.handle_left_type = bp.handle_right_type = "AUTO"
            sp.bezier_points[0].handle_right_type = "FREE"; sp.bezier_points[0].handle_right = mid
            sp.bezier_points[1].handle_left_type = "FREE"; sp.bezier_points[1].handle_left = mid
            o = bpy.data.objects.new("d", cu); o.data.materials.append(md); sc.collection.objects.link(o)
            curves.append((p, mid, q))
    for (p, m, q) in R.sample(curves, min(40, len(curves))):        # spikes travelling along the dendrites
        s = sphere(p, 0.07, mp, seg=10)
        f0 = R.randint(1, max(2, N - 45)); dur = R.randint(25, 45)
        for k in range(0, dur + 1, 3):
            t = k / dur
            pos = (1 - t) ** 2 * p + 2 * (1 - t) * t * m + t ** 2 * q
            s.location = pos; s.keyframe_insert("location", frame=f0 + k)
        s.scale = (0, 0, 0); s.keyframe_insert("scale", frame=f0 - 1)
        s.scale = (1, 1, 1); s.keyframe_insert("scale", frame=f0)
        s.scale = (1, 1, 1); s.keyframe_insert("scale", frame=f0 + dur)
        s.scale = (0, 0, 0); s.keyframe_insert("scale", frame=f0 + dur + 1)
    co, tgt = camera(lens=32, focus=tgt_dummy((0, 0, 0)), fstop=2.2)
    key(co, "location", [(1, Vector((-3, -13, 2.5))), (N, Vector((3, -9.5, 0.5)))])
    key(tgt, "location", [(1, Vector((0, 0, 0))), (N, Vector((1.5, 0, 0)))])
    co.data.dof.focus_object = tgt


def rbc_mesh():
    """A red blood cell: the classic biconcave disc (Evans-Fung profile), as a surface of revolution."""
    bm = bmesh.new(); nr, na = 14, 28
    C0, C2, C4 = 0.207, 2.003, -1.123
    rings = []
    for side in (1, -1):
        ring_list = []
        for i in range(nr + 1):
            r = 0.999 * i / nr
            z = side * 0.5 * math.sqrt(max(0.0, 1 - r * r)) * (C0 + C2 * r * r + C4 * r ** 4)
            ring_list.append([bm.verts.new((r * math.cos(2 * math.pi * k / na), r * math.sin(2 * math.pi * k / na), z))
                              for k in range(na)])
        rings.append(ring_list)
    for ring_list in rings:
        for i in range(nr):
            for k in range(na):
                a, b = ring_list[i][k], ring_list[i][(k + 1) % na]
                c, d = ring_list[i + 1][(k + 1) % na], ring_list[i + 1][k]
                try:
                    bm.faces.new((a, b, c, d))
                except ValueError:
                    pass
    for k in range(na):                                            # close the rim
        a, b = rings[0][nr][k], rings[0][nr][(k + 1) % na]
        c, d = rings[1][nr][(k + 1) % na], rings[1][nr][k]
        bm.faces.new((a, b, c, d))
    bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-4)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    me = bpy.data.meshes.new("rbc"); bm.to_mesh(me); bm.free()
    for p in me.polygons:
        p.use_smooth = True
    return me


def shot_blood():
    world((0.03, 0.002, 0.003), 0.6)
    L = 60.0
    bpy.ops.mesh.primitive_cylinder_add(radius=3.2, depth=L, vertices=64, location=(0, 0, 0), rotation=(0, math.radians(90), 0))
    v = bpy.context.active_object; bpy.ops.object.shade_smooth()
    v.data.materials.append(mat("vessel", (0.22, 0.01, 0.015), rough=0.55, sss=0.5, emit=(0.30, 0.015, 0.02), strength=0.3))
    me = rbc_mesh(); mr = mat("rbc", (0.75, 0.04, 0.05), rough=0.3, sss=0.6, emit=(0.5, 0.02, 0.02), strength=0.08)
    me.materials.append(mr)
    for i in range(170):
        o = bpy.data.objects.new("c", me); sc.collection.objects.link(o)
        rr = 2.6 * math.sqrt(R.random()); a = R.uniform(0, 2 * math.pi)
        y, z = rr * math.cos(a), rr * math.sin(a)
        x0 = R.uniform(-L / 2, L / 2 - 6); speed = (1.0 - (rr / 3.2) ** 2) * 2.2 + 0.5    # faster in the middle
        o.scale = (0.45, 0.45, 0.45)
        r0 = (R.uniform(0, 6.3), R.uniform(0, 6.3), R.uniform(0, 6.3))
        T = (N - 1) / FPS
        o.location = (x0, y, z); o.keyframe_insert("location", frame=1)
        o.rotation_euler = r0; o.keyframe_insert("rotation_euler", frame=1)
        o.location = (x0 + speed * T, y, z); o.keyframe_insert("location", frame=N)
        o.rotation_euler = (r0[0] + 0.8 * T, r0[1] + 0.5 * T, r0[2]); o.keyframe_insert("rotation_euler", frame=N)
        if o.animation_data and o.animation_data.action:
            for fc in getattr(o.animation_data.action, "fcurves", []):
                for kp in fc.keyframe_points:
                    kp.interpolation = "LINEAR"
    light("POINT", (-6, 0, 0), 250, (1.0, 0.7, 0.6))
    light("POINT", (6, 0, 1.0), 450, (1.0, 0.8, 0.7))
    co, tgt = camera(lens=24, focus=tgt_dummy((4, 0, 0)), fstop=2.0)
    key(co, "location", [(1, Vector((-14, 0.6, 0.3))), (N, Vector((-6, -0.4, -0.3)))])
    key(tgt, "location", [(1, Vector((0, 0, 0))), (N, Vector((8, 0, 0)))])
    co.data.dof.focus_distance = 5.0; co.data.dof.focus_object = None


def shot_eye():
    """A human eye making saccades: fixations of ~0.2-0.5 s joined by ~60 ms jumps (motion blur on)."""
    world((0.006, 0.006, 0.010), 0.5)
    m = bpy.data.materials.new("eye"); m.use_nodes = True; nt = m.node_tree; nd = nt.nodes; ln = nt.links
    b = nd.get("Principled BSDF")

    def node(t, **kw):
        n = nd.new(t)
        for k, v in kw.items():
            setattr(n, k, v)
        return n

    def math_(op, a, bb=None):
        n = node("ShaderNodeMath", operation=op)
        for i, v in enumerate((a, bb)):
            if v is None:
                continue
            if isinstance(v, (int, float)):
                n.inputs[i].default_value = v
            else:
                ln.new(v, n.inputs[i])
        return n.outputs[0]

    tc = node("ShaderNodeTexCoord"); sp = node("ShaderNodeSeparateXYZ"); ln.new(tc.outputs["Object"], sp.inputs[0])
    x, y, z = sp.outputs[0], sp.outputs[1], sp.outputs[2]
    r = math_("SQRT", math_("ADD", math_("MULTIPLY", x, x), math_("MULTIPLY", z, z)))
    front = math_("LESS_THAN", y, 0.0)
    # radial iris fibres: fast variation around the pupil, slow along the radius
    ux = math_("DIVIDE", x, math_("MAXIMUM", r, 1e-4)); uz = math_("DIVIDE", z, math_("MAXIMUM", r, 1e-4))
    cv = node("ShaderNodeCombineXYZ")
    ln.new(math_("MULTIPLY", ux, 26.0), cv.inputs[0]); ln.new(math_("MULTIPLY", uz, 26.0), cv.inputs[1])
    ln.new(math_("MULTIPLY", r, 7.0), cv.inputs[2])
    nz = node("ShaderNodeTexNoise"); nz.inputs["Scale"].default_value = 1.0; nz.inputs["Detail"].default_value = 8.0
    nz.inputs["Roughness"].default_value = 0.65; ln.new(cv.outputs[0], nz.inputs["Vector"])
    ramp = node("ShaderNodeValToRGB"); ln.new(nz.outputs["Fac"], ramp.inputs[0])
    el = ramp.color_ramp.elements
    el[0].position = 0.35; el[0].color = (0.03, 0.10, 0.16, 1)
    el[1].position = 0.70; el[1].color = (0.30, 0.55, 0.62, 1)
    e2 = el.new(0.52); e2.color = (0.10, 0.28, 0.33, 1)
    # warm collarette near the pupil and a dark limbal ring at the edge
    coll = node("ShaderNodeMapRange"); ln.new(r, coll.inputs[0]); coll.inputs[1].default_value = 0.30; coll.inputs[2].default_value = 0.16
    mixc = node("ShaderNodeMix", data_type="RGBA"); ln.new(coll.outputs[0], mixc.inputs[0])
    ln.new(ramp.outputs[0], mixc.inputs[6]); mixc.inputs[7].default_value = (0.45, 0.30, 0.10, 1)
    limb = node("ShaderNodeMapRange"); ln.new(r, limb.inputs[0]); limb.inputs[1].default_value = 0.33; limb.inputs[2].default_value = 0.42
    mixl = node("ShaderNodeMix", data_type="RGBA"); ln.new(math_("MULTIPLY", limb.outputs[0], 0.85), mixl.inputs[0])
    ln.new(mixc.outputs[2], mixl.inputs[6]); mixl.inputs[7].default_value = (0.01, 0.02, 0.03, 1)
    # sclera: warm white with faint red veins toward the back
    vn = node("ShaderNodeTexNoise"); vn.inputs["Scale"].default_value = 9.0; vn.inputs["Detail"].default_value = 10.0
    vr = node("ShaderNodeValToRGB"); ln.new(vn.outputs["Fac"], vr.inputs[0])
    vr.color_ramp.elements[0].position = 0.50; vr.color_ramp.elements[0].color = (0.74, 0.70, 0.68, 1)
    vr.color_ramp.elements[1].position = 0.56; vr.color_ramp.elements[1].color = (0.60, 0.16, 0.14, 1)
    back = node("ShaderNodeMapRange"); ln.new(r, back.inputs[0]); back.inputs[1].default_value = 0.55; back.inputs[2].default_value = 1.0
    vein_w = math_("MAXIMUM", math_("MULTIPLY", back.outputs[0], 0.55), math_("SUBTRACT", 1.0, front))
    mixv = node("ShaderNodeMix", data_type="RGBA"); ln.new(math_("MULTIPLY", vein_w, 0.9), mixv.inputs[0])
    mixv.inputs[6].default_value = (0.78, 0.76, 0.74, 1); ln.new(vr.outputs[0], mixv.inputs[7])
    iris_m = node("ShaderNodeMapRange"); ln.new(r, iris_m.inputs[0]); iris_m.inputs[1].default_value = 0.425; iris_m.inputs[2].default_value = 0.405
    iris = math_("MULTIPLY", iris_m.outputs[0], front)
    pup_m = node("ShaderNodeMapRange"); ln.new(r, pup_m.inputs[0]); pup_m.inputs[1].default_value = 0.165; pup_m.inputs[2].default_value = 0.15
    pup = math_("MULTIPLY", pup_m.outputs[0], front)
    mi = node("ShaderNodeMix", data_type="RGBA"); ln.new(iris, mi.inputs[0]); ln.new(mixv.outputs[2], mi.inputs[6]); ln.new(mixl.outputs[2], mi.inputs[7])
    mp = node("ShaderNodeMix", data_type="RGBA"); ln.new(pup, mp.inputs[0]); ln.new(mi.outputs[2], mp.inputs[6]); mp.inputs[7].default_value = (0.004, 0.004, 0.005, 1)
    ln.new(mp.outputs[2], b.inputs["Base Color"])
    b.inputs["Roughness"].default_value = 0.35
    for k, v in (("Coat Weight", 1.0), ("Coat Roughness", 0.03), ("Subsurface Weight", 0.08)):
        try:
            b.inputs[k].default_value = v
        except Exception:
            pass
    bpy.ops.mesh.primitive_uv_sphere_add(radius=1.0, location=(0, 0, 0), segments=96, ring_count=48)
    eye = bpy.context.active_object; bpy.ops.object.shade_smooth(); eye.data.materials.append(m)
    eye.rotation_mode = "XYZ"
    # cornea: a clear, slightly bulging cap that catches the window reflection
    bpy.ops.mesh.primitive_uv_sphere_add(radius=0.62, location=(0, -0.48, 0), segments=64, ring_count=32)
    cor = bpy.context.active_object; bpy.ops.object.shade_smooth(); cor.parent = eye
    mc = bpy.data.materials.new("cornea"); mc.use_nodes = True; ct = mc.node_tree
    for n_ in list(ct.nodes):
        if n_.type != "OUTPUT_MATERIAL":
            ct.nodes.remove(n_)
    fr = ct.nodes.new("ShaderNodeFresnel"); fr.inputs["IOR"].default_value = 1.376
    gl = ct.nodes.new("ShaderNodeBsdfGlossy"); gl.inputs["Roughness"].default_value = 0.02
    tr = ct.nodes.new("ShaderNodeBsdfTransparent"); mx = ct.nodes.new("ShaderNodeMixShader")
    ct.links.new(fr.outputs[0], mx.inputs[0]); ct.links.new(tr.outputs[0], mx.inputs[1]); ct.links.new(gl.outputs[0], mx.inputs[2])
    ct.links.new(mx.outputs[0], ct.nodes["Material Output"].inputs["Surface"])
    try:
        mc.surface_render_method = "BLENDED"
    except Exception:
        pass
    cor.data.materials.append(mc)
    # fixations (yaw, pitch in degrees, hold in s) joined by quick jumps
    seq = [(0, 0, .45)]
    while len(seq) < 80:                            # ~3 fixations a second for the whole shot
        yaw, pitch = R.uniform(-22, 22), R.uniform(-9, 9)
        if abs(yaw - seq[-1][0]) < 8:
            yaw = -yaw if abs(yaw) > 8 else yaw + 14
        seq.append((yaw, pitch, R.uniform(0.2, 0.45)))
    f = 1
    for i, (yaw, pitch, hold) in enumerate(seq):
        rot = (math.radians(pitch), 0, math.radians(yaw))
        eye.rotation_euler = rot; eye.keyframe_insert("rotation_euler", frame=f)
        f2 = f + max(1, int(hold * FPS))
        eye.rotation_euler = rot; eye.keyframe_insert("rotation_euler", frame=f2)
        f = f2 + 2                                  # the jump itself: about 60 ms
        if f > N:
            break
    light("AREA", (-2.2, -4.0, 2.4), 900, (1.0, 0.96, 0.9), size=1.6, rot=(math.radians(62), 0, math.radians(-28)))
    light("AREA", (3.0, 2.5, 1.5), 500, (0.55, 0.7, 1.0), size=3, rot=(math.radians(-70), 0, math.radians(130)))
    light("POINT", (1.5, -3.0, -1.5), 60, (1.0, 0.8, 0.7))
    co, tgt = camera(lens=85, focus=tgt_dummy((0, -0.95, 0)), fstop=3.5)
    key(co, "location", [(1, Vector((0.45, -9.0, 0.3))), (N, Vector((0.15, -7.6, 0.12)))])
    key(tgt, "location", [(1, Vector((0, 0, 0))), (N, Vector((0, 0, 0)))])
    sc.render.use_motion_blur = True
    try:
        sc.render.motion_blur_shutter = 0.9
    except Exception:
        pass


def shot_retina():
    """Glide over the back of the eye, from the fovea to the optic disc (the blind spot)."""
    world((0.05, 0.008, 0.003), 0.4)
    S = 34.0
    bpy.ops.mesh.primitive_plane_add(size=S * 2, location=(0, 0, 0))
    pl = bpy.context.active_object
    m = bpy.data.materials.new("fundus"); m.use_nodes = True; nt = m.node_tree; nd = nt.nodes; ln = nt.links
    for n_ in list(nd):
        if n_.type != "OUTPUT_MATERIAL":
            nd.remove(n_)
    tc = nd.new("ShaderNodeTexCoord")
    nz = nd.new("ShaderNodeTexNoise"); nz.inputs["Scale"].default_value = 0.9; nz.inputs["Detail"].default_value = 9
    ln.new(tc.outputs["Object"], nz.inputs["Vector"])
    rp = nd.new("ShaderNodeValToRGB"); ln.new(nz.outputs["Fac"], rp.inputs[0])
    rp.color_ramp.elements[0].color = (0.40, 0.035, 0.008, 1); rp.color_ramp.elements[1].color = (0.80, 0.16, 0.025, 1)
    # darker fovea at the origin
    gd = nd.new("ShaderNodeTexGradient"); gd.gradient_type = "SPHERICAL"
    mp_ = nd.new("ShaderNodeMapping"); mp_.inputs["Scale"].default_value = (0.42, 0.42, 0.42)
    ln.new(tc.outputs["Object"], mp_.inputs["Vector"]); ln.new(mp_.outputs[0], gd.inputs["Vector"])
    mx = nd.new("ShaderNodeMix"); mx.data_type = "RGBA"; ln.new(gd.outputs["Fac"], mx.inputs[0])
    ln.new(rp.outputs[0], mx.inputs[6]); mx.inputs[7].default_value = (0.12, 0.02, 0.01, 1)
    mx.blend_type = "MULTIPLY"
    em = nd.new("ShaderNodeEmission"); ln.new(mx.outputs[2], em.inputs["Color"]); em.inputs["Strength"].default_value = 0.9
    bs = nd.new("ShaderNodeBsdfPrincipled"); ln.new(mx.outputs[2], bs.inputs["Base Color"]); bs.inputs["Roughness"].default_value = 0.45
    ad = nd.new("ShaderNodeAddShader"); ln.new(em.outputs[0], ad.inputs[0]); ln.new(bs.outputs[0], ad.inputs[1])
    ln.new(ad.outputs[0], nd["Material Output"].inputs["Surface"])
    pl.data.materials.append(m)
    # optic disc: pale, glowing, slightly domed with a cup
    DX, DY = 7.0, 0.6
    bpy.ops.mesh.primitive_uv_sphere_add(radius=1.0, location=(DX, DY, -0.2), segments=64, ring_count=32)
    disc = bpy.context.active_object; disc.scale = (1.5, 1.6, 0.4); bpy.ops.object.shade_smooth()
    disc.data.materials.append(mat("disc", (0.95, 0.62, 0.38), emit=(0.95, 0.60, 0.36), strength=0.75, rough=0.6))
    bpy.ops.mesh.primitive_uv_sphere_add(radius=0.45, location=(DX + 0.15, DY, 0.0), segments=48, ring_count=24)
    cup = bpy.context.active_object; cup.scale = (1.0, 1.1, 0.5); bpy.ops.object.shade_smooth()
    cup.data.materials.append(mat("cup", (1.0, 0.88, 0.68), emit=(1.0, 0.86, 0.66), strength=1.3, rough=0.6))
    # blood vessels: branching random walks out of the disc that arch around the fovea
    art = mat("artery", (0.70, 0.07, 0.03), emit=(0.55, 0.05, 0.02), strength=0.35, rough=0.65, sss=0.3)
    vei = mat("vein", (0.30, 0.015, 0.02), emit=(0.22, 0.01, 0.015), strength=0.25, rough=0.65, sss=0.3)

    def grow(p, ang, rad, mm, depth, turn):
        pts = [Vector((p[0], p[1], 0.02))]
        for step in range(56 if depth == 0 else 22):
            pos = pts[-1]
            to_f = Vector((-pos.x, -pos.y, 0))
            if to_f.length < 2.6:                       # vessels keep clear of the fovea
                away = math.atan2(-to_f.y, -to_f.x); ang += 0.4 * math.sin(away - ang)
            ang += turn + R.uniform(-0.16, 0.16)
            nxt = pos + Vector((math.cos(ang), math.sin(ang), 0)) * (0.12 if (pos - Vector((DX, DY, 0))).length < 1.7 else 0.3)
            if abs(nxt.x) > 16 or abs(nxt.y) > 16:
                break
            pts.append(Vector((nxt.x, nxt.y, 0.02)))
            if depth < 2 and (nxt - Vector((DX, DY, 0))).length > 2.2 and R.random() < 0.05:
                grow((nxt.x, nxt.y), ang + R.choice((-1, 1)) * R.uniform(0.5, 0.9), rad * 0.6, mm, depth + 1, turn * 0.5)
        cu = bpy.data.curves.new("v", "CURVE"); cu.dimensions = "3D"; cu.bevel_depth = rad; cu.bevel_resolution = 3
        spl = cu.splines.new("POLY"); spl.points.add(len(pts) - 1)
        for i, q in enumerate(pts):
            ex, ey = (q.x - DX) / 1.5, (q.y - DY) / 1.6
            zz = -0.2 + 0.4 * math.sqrt(max(0.0, 1 - ex * ex - ey * ey)) if ex * ex + ey * ey < 1 else 0.0
            spl.points[i].co = (q.x, q.y, max(0.0, zz) + rad * 0.3, 1); spl.points[i].radius = max(0.15, 1 - 0.85 * i / len(pts))
        o = bpy.data.objects.new("v", cu); o.data.materials.append(mm); sc.collection.objects.link(o)

    # superior and inferior arcades curve round toward the fovea; thinner nasal vessels head away
    for a0, turn in ((1.75, 0.045), (-1.75, -0.045), (2.4, 0.03), (-2.4, -0.03), (0.35, 0.0)):
        for mm, da, rr in ((art, 0.0, 0.06), (vei, 0.16, 0.078)):
            grow((DX + 0.12 * math.cos(a0 + da), DY + 0.12 * math.sin(a0 + da)), a0 + da, rr * (0.7 if abs(a0) < 1 else 1), mm, 0, turn)

    spot = light("SPOT", (0, 0, 0), 900, (1.0, 0.95, 0.85))
    spot.data.spot_size = math.radians(70); spot.data.spot_blend = 0.6
    co, tgt = camera(lens=32, focus=tgt_dummy((0, 0, 0)), fstop=2.4)
    spot.parent = co
    key(co, "location", [(1, Vector((-3.0, -2.6, 3.4))), (N, Vector((DX - 2.6, DY - 2.2, 2.6)))])
    key(tgt, "location", [(1, Vector((0.6, 0.3, 0))), (N, Vector((DX, DY, 0)))])
    co.data.dof.focus_object = tgt


def _grow(cu, f0, f1, attr="bevel_factor_end"):
    """Animate a bevelled curve drawing itself from f0 to f1."""
    setattr(cu, attr, 0.0); cu.keyframe_insert(attr, frame=max(1, f0))
    setattr(cu, attr, 1.0); cu.keyframe_insert(attr, frame=max(2, f1))


def _poly(pts, rad, m, name="c"):
    cu = bpy.data.curves.new(name, "CURVE"); cu.dimensions = "3D"; cu.bevel_depth = rad; cu.bevel_resolution = 3
    cu.use_fill_caps = True
    spl = cu.splines.new("POLY"); spl.points.add(len(pts) - 1)
    for i, q in enumerate(pts):
        spl.points[i].co = (q[0], q[1], q[2], 1)
    o = bpy.data.objects.new(name, cu); o.data.materials.append(m); sc.collection.objects.link(o)
    return o, cu


def shot_nucleus():
    """A potassium-40 nucleus (19 protons, 21 neutrons) in a haze of electrons. It decays: a flash, one neutron
    turns into a proton, an electron streaks away, and a gamma ray leaves in another direction."""
    world((0.004, 0.005, 0.012), 0.6)
    pm = mat("proton", (0.86, 0.22, 0.16), emit=(0.9, 0.22, 0.12), strength=0.25, rough=0.32)
    nm = mat("neutron", (0.60, 0.65, 0.74), emit=(0.45, 0.52, 0.64), strength=0.08, rough=0.32)
    pts = [Vector((R.uniform(-1.5, 1.5), R.uniform(-1.5, 1.5), R.uniform(-1.5, 1.5))) for _ in range(40)]
    for _ in range(220):                                  # relax into a tight ball of touching spheres
        for i in range(40):
            for j in range(i + 1, 40):
                d = pts[j] - pts[i]; L = d.length
                if L < 0.98:
                    push = d.normalized() * (0.98 - L) * 0.5 if L > 1e-6 else Vector((0.01, 0, 0))
                    pts[i] -= push; pts[j] += push
        for i in range(40):
            pts[i] *= 0.985
    kinds = ["p"] * 19 + ["n"] * 21; R.shuffle(kinds)
    hub = bpy.data.objects.new("hub", None); sc.collection.objects.link(hub)
    flip = min((i for i in range(40) if kinds[i] == "n"), key=lambda i: pts[i].y + 0.3 * math.hypot(pts[i].x, pts[i].z))  # front, near the middle
    fm = mat("flip", (0.60, 0.65, 0.74), emit=(0.45, 0.52, 0.64), strength=0.08, rough=0.32)
    E = int(N * 0.38)
    for i, q in enumerate(pts):
        o = sphere(tuple(q), 0.5, fm if i == flip else (pm if kinds[i] == "p" else nm), seg=32); o.parent = hub
    b = fm.node_tree.nodes.get("Principled BSDF")             # the neutron that becomes a proton
    for f, col, em, st in ((E - 2, (0.60, 0.65, 0.74), (0.45, 0.52, 0.64), 0.08), (E + 1, (1, 1, 1), (1, 0.95, 0.85), 12.0),
                           (E + 10, (0.86, 0.22, 0.16), (0.9, 0.22, 0.12), 0.25)):
        b.inputs["Base Color"].default_value = (*col, 1); b.inputs["Base Color"].keyframe_insert("default_value", frame=f)
        b.inputs["Emission Color"].default_value = (*em, 1); b.inputs["Emission Color"].keyframe_insert("default_value", frame=f)
        b.inputs["Emission Strength"].default_value = st; b.inputs["Emission Strength"].keyframe_insert("default_value", frame=f)
    key(hub, "rotation_euler", [(1, (0.0, 0.0, 0.0)), (N, (0.25, 0.1, 1.1))])
    haze = bpy.data.objects.new("haze", None); sc.collection.objects.link(haze)
    em_ = mat("haze", (0.3, 0.55, 1.0), emit=(0.30, 0.55, 1.0), strength=1.6)
    for _ in range(260):                                  # the electron cloud: a shimmer of specks, densest inside
        v = Vector((R.gauss(0, 1), R.gauss(0, 1), R.gauss(0, 1))).normalized() * R.uniform(3.2, 9.0) ** 1.0
        o = sphere(tuple(v), 0.018 * R.uniform(0.6, 1.6), em_, seg=6); o.parent = haze
    key(haze, "rotation_euler", [(1, (0.0, 0.0, 0.0)), (N, (-0.3, 0.2, -0.9))])
    fl = light("POINT", (0, 0, 0), 0.0, (1.0, 0.92, 0.80), size=0.5)
    key(fl.data, "energy", [(E - 1, 0.0), (E + 1, 6000.0), (E + 14, 300.0), (E + 40, 0.0)])
    light("AREA", (6, -6, 8), 900, (1.0, 0.95, 0.9), size=6, rot=(0.7, 0.0, 0.8))
    light("AREA", (-7, 4, -2), 300, (0.45, 0.6, 1.0), size=8, rot=(1.9, 0.0, -2.2))
    # the electron (beta particle): out along a jittery track, slowing down
    eb = mat("beta", (0.3, 0.6, 1.0), emit=(0.30, 0.62, 1.0), strength=5.0)
    trk = [Vector((0.0, 0.0, 0.0))]; d = Vector((0.90, 0.30, 0.30)).normalized()
    for k in range(60):
        d = (d + Vector((R.uniform(-0.25, 0.25), R.uniform(-0.1, 0.3), R.uniform(-0.25, 0.25)))).normalized()
        trk.append(trk[-1] + d * (0.20 - 0.0022 * k))
    o, cu = _poly([tuple(q) for q in trk], 0.035, eb, "beta"); _grow(cu, E + 1, E + 48)
    el = sphere((0, 0, 0), 0.10, eb, seg=16)
    key(el, "location", [(E, Vector((0, 0, 0)))] + [(E + 1 + int(47 * (k / 60) ** 0.7), trk[k]) for k in range(1, 61, 6)])
    key(el, "scale", [(E - 1, (0.001, 0.001, 0.001)), (E + 1, (1, 1, 1))])
    # the gamma ray: a violet wave train leaving the other way
    gm = mat("gamma", (0.7, 0.5, 1.0), emit=(0.66, 0.45, 1.0), strength=5.0)
    ax = Vector((-0.92, 0.10, -0.35)).normalized(); side = ax.cross(Vector((0, 0, 1))).normalized()
    wave = [tuple(ax * (0.6 + 0.06 * k) + side * 0.35 * math.sin(0.06 * k * 6)) for k in range(500)]
    o, cu = _poly(wave, 0.045, gm, "gamma"); _grow(cu, E + 4, E + 40); _grow(cu, E + 50, E + 95, "bevel_factor_start")
    co, tgt = camera(lens=50, focus=tgt_dummy((0, 0, 0)), fstop=3.2)
    key(co, "location", [(1, Vector((2.0, -13.0, 3.0))), (N, Vector((7.5, -10.5, 4.6)))])
    key(tgt, "location", [(1, Vector((0.4, 0, 0))), (N, Vector((1.2, 0, 0.2)))])
    co.data.dof.focus_object = tgt


def _sponge_mesh(x0, x1, y0, y1, z0, z1, vox, seed, tunnel):
    """Porous foam from a 3D noise field (geometry nodes: Volume Cube -> Volume to Mesh), with a clear tunnel
    for the camera carved along the y axis (tunnel(y) -> (x, z) centre)."""
    bpy.ops.mesh.primitive_plane_add(size=0.1); o = bpy.context.active_object
    ng = bpy.data.node_groups.new("sponge", "GeometryNodeTree")
    ng.interface.new_socket("Geometry", in_out="OUTPUT", socket_type="NodeSocketGeometry")
    ng.interface.new_socket("Geometry", in_out="INPUT", socket_type="NodeSocketGeometry")
    n, l = ng.nodes, ng.links
    out = n.new("NodeGroupOutput"); pos = n.new("GeometryNodeInputPosition")
    # big rounded holes (two voronoi scales -> Swiss-cheese cellulose look) + a little noise for irregular walls
    vb = n.new("ShaderNodeTexVoronoi"); vb.feature = "F1"; vb.inputs["Scale"].default_value = 0.55; vb.inputs["Randomness"].default_value = 1.0
    vs = n.new("ShaderNodeTexVoronoi"); vs.feature = "F1"; vs.inputs["Scale"].default_value = 1.35; vs.inputs["Randomness"].default_value = 1.0
    nz = n.new("ShaderNodeTexNoise"); nz.inputs["Scale"].default_value = 3.0; nz.inputs["Detail"].default_value = 3.0
    off = n.new("ShaderNodeVectorMath"); off.operation = "ADD"; off.inputs[1].default_value = (seed * 7.1, seed * 3.3, seed * 1.7)
    l.new(pos.outputs[0], off.inputs[0])
    for t in (vb, vs, nz):
        l.new(off.outputs[0], t.inputs["Vector"])
    a = n.new("ShaderNodeMath"); a.operation = "MULTIPLY"; a.inputs[1].default_value = 1.0 / 0.55
    l.new(vb.outputs["Distance"], a.inputs[0])                   # distance in world units (approx)
    b = n.new("ShaderNodeMath"); b.operation = "MULTIPLY"; b.inputs[1].default_value = 1.0 / 1.35
    l.new(vs.outputs["Distance"], b.inputs[0])
    mn = n.new("ShaderNodeMath"); mn.operation = "SMOOTH_MIN"; mn.inputs[2].default_value = 0.15
    l.new(a.outputs[0], mn.inputs[0]); l.new(b.outputs[0], mn.inputs[1])
    nn = n.new("ShaderNodeMath"); nn.operation = "MULTIPLY_ADD"; nn.inputs[1].default_value = 0.35; nn.inputs[2].default_value = -0.17
    l.new(nz.outputs["Fac"], nn.inputs[0])
    d = n.new("ShaderNodeMath"); d.operation = "ADD"; l.new(mn.outputs[0], d.inputs[0]); l.new(nn.outputs[0], d.inputs[1])
    # tunnel: distance from the camera line (x = tx(y), z = tz(y)); tunnel radius ~ tunnel["r"]
    sep = n.new("ShaderNodeSeparateXYZ"); l.new(pos.outputs[0], sep.inputs[0])
    sx = n.new("ShaderNodeMath"); sx.operation = "SINE"; mx = n.new("ShaderNodeMath"); mx.operation = "MULTIPLY"; mx.inputs[1].default_value = tunnel["fx"]
    l.new(sep.outputs["Y"], mx.inputs[0]); l.new(mx.outputs[0], sx.inputs[0])
    ax = n.new("ShaderNodeMath"); ax.operation = "MULTIPLY"; ax.inputs[1].default_value = tunnel["ax"]; l.new(sx.outputs[0], ax.inputs[0])
    dx = n.new("ShaderNodeMath"); dx.operation = "SUBTRACT"; l.new(sep.outputs["X"], dx.inputs[0]); l.new(ax.outputs[0], dx.inputs[1])
    sz = n.new("ShaderNodeMath"); sz.operation = "COSINE"; mz = n.new("ShaderNodeMath"); mz.operation = "MULTIPLY"; mz.inputs[1].default_value = tunnel["fz"]
    l.new(sep.outputs["Y"], mz.inputs[0]); l.new(mz.outputs[0], sz.inputs[0])
    az = n.new("ShaderNodeMath"); az.operation = "MULTIPLY"; az.inputs[1].default_value = tunnel["az"]; l.new(sz.outputs[0], az.inputs[0])
    dz = n.new("ShaderNodeMath"); dz.operation = "SUBTRACT"; l.new(sep.outputs["Z"], dz.inputs[0]); l.new(az.outputs[0], dz.inputs[1])
    cmb = n.new("ShaderNodeCombineXYZ"); l.new(dx.outputs[0], cmb.inputs["X"]); l.new(dz.outputs[0], cmb.inputs["Z"])
    ln = n.new("ShaderNodeVectorMath"); ln.operation = "LENGTH"; l.new(cmb.outputs[0], ln.inputs[0])
    mr = n.new("ShaderNodeMapRange"); mr.inputs["From Min"].default_value = tunnel["r"]; mr.inputs["From Max"].default_value = tunnel["r"] + 0.6
    mr.inputs["To Min"].default_value = 1.0; mr.inputs["To Max"].default_value = 0.0; mr.clamp = True
    l.new(ln.outputs["Value"], mr.inputs["Value"])
    ad = n.new("ShaderNodeMath"); ad.operation = "MULTIPLY_ADD"; ad.inputs[1].default_value = -1.2
    l.new(mr.outputs["Result"], ad.inputs[0]); l.new(d.outputs[0], ad.inputs[2])
    # holes around the voronoi points, solid foam between them: density = field - hole radius (minus the tunnel)
    den = n.new("ShaderNodeMath"); den.operation = "SUBTRACT"; den.inputs[1].default_value = float(cfg.get("hole", 0.55))
    l.new(ad.outputs[0], den.inputs[0])
    vc = n.new("GeometryNodeVolumeCube")
    l.new(den.outputs[0], vc.inputs["Density"])
    vc.inputs["Background"].default_value = -1.0
    vc.inputs["Min"].default_value = (x0, y0, z0); vc.inputs["Max"].default_value = (x1, y1, z1)
    vc.inputs["Resolution X"].default_value = int((x1 - x0) / vox); vc.inputs["Resolution Y"].default_value = int((y1 - y0) / vox)
    vc.inputs["Resolution Z"].default_value = int((z1 - z0) / vox)
    vm = n.new("GeometryNodeVolumeToMesh"); vm.inputs["Threshold"].default_value = 0.0
    l.new(vc.outputs[0], vm.inputs["Volume"])
    l.new(vm.outputs[0], out.inputs[0])
    md = o.modifiers.new("gn", "NODES"); md.node_group = ng
    bpy.context.view_layer.objects.active = o
    bpy.ops.object.modifier_apply(modifier=md.name)
    bpy.ops.object.shade_smooth()
    return o


def _bmat_sponge():
    """Kitchen-sponge yellow, soft, with darker grime blotches (noise) where food and water collect."""
    m = mat("sponge", (0.95, 0.68, 0.16), rough=0.42)
    t = m.node_tree; b = t.nodes.get("Principled BSDF")
    nz = t.nodes.new("ShaderNodeTexNoise"); nz.inputs["Scale"].default_value = 1.6; nz.inputs["Detail"].default_value = 4.0
    cr = t.nodes.new("ShaderNodeValToRGB"); e0, e1 = cr.color_ramp.elements
    e0.position, e0.color = 0.42, (1.0, 0.72, 0.12, 1)
    e1.position, e1.color = 0.72, (0.45, 0.30, 0.10, 1)
    t.links.new(nz.outputs["Fac"], cr.inputs["Fac"]); t.links.new(cr.outputs["Color"], b.inputs["Base Color"])
    return m


def shot_sponge():
    """Inside a used kitchen sponge: the camera drifts down a pore past walls crusted with colonies of
    short rod-shaped and paired bacteria (Acinetobacter / Moraxella-like), a few cells floating in the film."""
    world((0.010, 0.006, 0.003), 0.5)
    tun = {"fx": 0.23, "ax": 0.55, "fz": 0.19, "az": 0.35, "r": 0.75}
    tx = lambda y: tun["ax"] * math.sin(tun["fx"] * y)
    tz = lambda y: tun["az"] * math.cos(tun["fz"] * y)
    sp = _sponge_mesh(-3.2, 3.2, -11.0, 9.0, -2.6, 2.6, float(cfg.get("vox", 0.055)), cfg.get("seed", 3), tun)
    ms = _bmat_sponge()
    if len(sp.data.materials):                      # Volume to Mesh leaves an empty slot 0
        for i in range(len(sp.data.materials)):
            sp.data.materials[i] = ms
    else:
        sp.data.materials.append(ms)
    # bacteria colonies on the walls near the camera's path
    me = sp.data; me.calc_loop_triangles() if hasattr(me, "calc_loop_triangles") else None
    polys = [p for p in me.polygons if abs(p.center.x - tx(p.center.y)) < 2.2 and abs(p.center.z - tz(p.center.y)) < 1.8
             and -9.5 < p.center.y < 7.5]
    R.shuffle(polys)
    cols = [((0.20, 0.85, 0.62), (0.10, 0.75, 0.50)), ((0.45, 0.80, 0.25), (0.35, 0.70, 0.15)), ((0.25, 0.70, 0.95), (0.15, 0.55, 0.90))]
    mats = [mat("bac%d" % i, c, emit=e, strength=0.35, rough=0.35, sss=0.6) for i, (c, e) in enumerate(cols)]
    bpy.ops.mesh.primitive_uv_sphere_add(radius=1.0, segments=16, ring_count=8); proto = bpy.context.active_object
    bpy.ops.object.shade_smooth(); rod = proto.data; bpy.data.objects.remove(proto)
    rods = [rod.copy() for _ in mats]
    for r_, m_ in zip(rods, mats):
        r_.materials.append(m_)
    hub = bpy.data.objects.new("bac", None); sc.collection.objects.link(hub)
    ncol = int(cfg.get("colonies", 140))
    for p in polys[:ncol]:
        nrm = Vector(p.normal); c0 = Vector(p.center)
        t1 = nrm.orthogonal().normalized(); t2 = nrm.cross(t1)
        k = R.randrange(len(rods)); paired = (k == 1)
        for _ in range(R.randint(8, 26)):
            u, v = R.gauss(0, 0.13), R.gauss(0, 0.13)
            q = c0 + t1 * u + t2 * v + nrm * 0.03
            o = bpy.data.objects.new("b", rods[k]); sc.collection.objects.link(o); o.parent = hub
            ang = R.uniform(0, math.pi)
            ax_ = (t1 * math.cos(ang) + t2 * math.sin(ang)).normalized()
            o.rotation_mode = "QUATERNION"; o.rotation_quaternion = ax_.to_track_quat("Z", "Y")
            L = R.uniform(0.07, 0.11) if not paired else 0.05
            o.scale = (0.038, 0.038, L); o.location = q
            if paired:                                   # diplococci: a twin right beside it
                o2 = bpy.data.objects.new("b", rods[k]); sc.collection.objects.link(o2); o2.parent = hub
                o2.rotation_mode = "QUATERNION"; o2.rotation_quaternion = o.rotation_quaternion
                o2.scale = o.scale; o2.location = q + ax_ * 0.09
    # free cells drifting in the water film of the pore
    fm = mats[0]
    for i in range(60):
        y = R.uniform(-9, 7); a_ = R.uniform(0, 2 * math.pi); r_ = R.uniform(0.32, 0.7)
        x = tx(y) + r_ * math.cos(a_); z = tz(y) + r_ * math.sin(a_)
        o = bpy.data.objects.new("f", rods[0]); sc.collection.objects.link(o)
        o.scale = (0.026, 0.026, 0.06); o.rotation_euler = (R.uniform(0, 6), R.uniform(0, 6), R.uniform(0, 6))
        o.location = (x, y, z); o.keyframe_insert("location", frame=1); o.keyframe_insert("rotation_euler", frame=1)
        o.location = (x + R.uniform(-0.25, 0.25), y + R.uniform(-0.3, 0.3), z + R.uniform(-0.2, 0.2)); o.keyframe_insert("location", frame=N)
        o.rotation_euler = (o.rotation_euler[0] + R.uniform(-2, 2), o.rotation_euler[1] + R.uniform(-2, 2), o.rotation_euler[2]); o.keyframe_insert("rotation_euler", frame=N)
    # lights: a warm lamp travelling just ahead of the camera (endoscope look) + soft fills down the tunnel
    y0, y1 = -10.0, -1.2
    lamp = light("POINT", (tx(y0), y0 + 0.6, tz(y0) + 0.25), 60, (1.0, 0.86, 0.66), size=0.3)
    for f in range(1, N + 1, 15):
        y = y0 + (y1 - y0) * (f - 1) / max(N - 1, 1)
        lamp.location = (tx(y + 0.9), y + 0.9, tz(y + 0.9) + 0.25); lamp.keyframe_insert("location", frame=f)
    for yy in (-6.0, -2.0, 2.0, 6.0):
        light("POINT", (tx(yy), yy, tz(yy)), 22, (1.0, 0.75, 0.45), size=0.6)
    co, tgt = camera(lens=22, focus=tgt_dummy((0, 0, 0)), fstop=1.8)
    for f in range(1, N + 1, 10):
        y = y0 + (y1 - y0) * (f - 1) / max(N - 1, 1)
        co.location = (tx(y) - 0.12, y, tz(y) + 0.10); co.keyframe_insert("location", frame=f)
        tgt.location = (tx(y + 2.2) + 0.25 * math.sin(f * 0.02), y + 2.2, tz(y + 2.2) - 0.05); tgt.keyframe_insert("location", frame=f)
    co.data.dof.focus_object = tgt


def _bmat_silt():
    m = bpy.data.materials.new("silt"); m.use_nodes = True
    nt = m.node_tree; b = nt.nodes.get("Principled BSDF")
    b.inputs["Roughness"].default_value = 0.96
    tc = nt.nodes.new("ShaderNodeTexCoord")
    nz = nt.nodes.new("ShaderNodeTexNoise"); nz.inputs["Scale"].default_value = 1.6; nz.inputs["Detail"].default_value = 8
    nt.links.new(tc.outputs["Object"], nz.inputs["Vector"])
    cr = nt.nodes.new("ShaderNodeValToRGB")
    cr.color_ramp.elements[0].color = (0.060, 0.055, 0.042, 1); cr.color_ramp.elements[1].color = (0.17, 0.15, 0.11, 1)
    nt.links.new(nz.outputs["Fac"], cr.inputs["Fac"]); nt.links.new(cr.outputs["Color"], b.inputs["Base Color"])
    nb = nt.nodes.new("ShaderNodeTexNoise"); nb.inputs["Scale"].default_value = 60; nb.inputs["Detail"].default_value = 4
    nt.links.new(tc.outputs["Object"], nb.inputs["Vector"])
    bp = nt.nodes.new("ShaderNodeBump"); bp.inputs["Strength"].default_value = 0.7; bp.inputs["Distance"].default_value = 0.02
    nt.links.new(nb.outputs["Fac"], bp.inputs["Height"]); nt.links.new(bp.outputs["Normal"], b.inputs["Normal"])
    return m


def shot_seabed():
    """An internet cable lying on the deep-sea floor, lit by an ROV's lamps; the camera follows it along the
    silt. cfg "snap": true -> the camera comes up to a break: two cut ends, glass fibres splayed out and glowing.
    Units are metres (the cable is about 2 cm thick)."""
    from mathutils import noise
    world((0.0004, 0.0016, 0.0030), 1.0)
    snap = bool(cfg.get("snap", False))
    hx = lambda x, y: (0.18 * noise.noise(Vector((x * 0.25, y * 0.25, 0.3))) + 0.035 * math.sin(1.9 * y + 0.6 * x)
                       + 0.025 * noise.noise(Vector((x * 1.7, y * 1.7, 2.0))))
    path_x = lambda y: 0.35 * math.sin(0.23 * y) + 0.12 * math.sin(0.61 * y + 1.0)
    bpy.ops.mesh.primitive_grid_add(x_subdivisions=300, y_subdivisions=900, size=1.0)
    bed = bpy.context.active_object; bed.scale = (16.0, 52.0, 1.0); bed.location = (0, 14.0, 0)
    bpy.ops.object.transform_apply(location=True, scale=True)
    for v in bed.data.vertices:
        v.co.z = hx(v.co.x, v.co.y)
    bpy.ops.object.shade_smooth(); bed.data.materials.append(_bmat_silt())
    r = 0.011
    cab = mat("cable", (0.025, 0.025, 0.03), rough=0.45)
    gap = (0.6, 1.25) if snap else None
    def piece(y0, y1, end_shift=0.0):
        cu = bpy.data.curves.new("c", "CURVE"); cu.dimensions = "3D"; cu.bevel_depth = r; cu.bevel_resolution = 4
        sp_ = cu.splines.new("POLY"); ys = [y0 + (y1 - y0) * i / 160 for i in range(161)]
        sp_.points.add(len(ys) - 1)
        for i, y in enumerate(ys):
            x = path_x(y) + end_shift * max(0.0, (y - y0) / max(y1 - y0, 1e-6) - 0.8) * 0
            sp_.points[i].co = (x, y, hx(x, y) + r * 0.6, 1)
        o = bpy.data.objects.new("cable", cu); sc.collection.objects.link(o); o.data.materials.append(cab)
        return o
    if snap:
        piece(-12.0, gap[0]); piece(gap[1], 14.0)
        glow = mat("fibre", (0.5, 0.95, 1.0), emit=(0.35, 0.9, 1.0), strength=6.0, rough=0.2)
        for yend, sgn in ((gap[0], 1), (gap[1], -1)):
            xe = path_x(yend); ze = hx(xe, yend) + r * 0.6
            for k in range(14):
                d = Vector((R.uniform(-0.6, 0.6), sgn * 1.0, R.uniform(-0.2, 0.7))).normalized()
                L = R.uniform(0.03, 0.09)
                p0 = Vector((xe, yend, ze)); p1 = p0 + d * L
                tube(p0, p1, 0.0009, glow)
            light("POINT", (xe, yend + sgn * 0.03, ze + 0.02), 0.6, (0.4, 0.9, 1.0), size=0.02)
    else:
        piece(-12.0, 14.0)
    # pebbles and little mounds on the silt
    peb = mat("pebble", (0.11, 0.10, 0.09), rough=0.8)
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=2, radius=1.0); proto = bpy.context.active_object
    pm = proto.data; pm.materials.append(peb); bpy.data.objects.remove(proto)
    for i in range(int(cfg.get("pebbles", 260))):
        y = R.uniform(-9, 6); x = path_x(y) + R.uniform(-2.0, 2.0)
        if abs(x - path_x(y)) < 0.05: continue
        o = bpy.data.objects.new("p", pm); sc.collection.objects.link(o)
        s_ = R.uniform(0.006, 0.03); o.scale = (s_ * R.uniform(0.8, 1.6), s_ * R.uniform(0.8, 1.6), s_ * R.uniform(0.3, 0.6))
        o.rotation_euler = (0, 0, R.uniform(0, 6.3)); o.location = (x, y, hx(x, y))
    # marine snow drifting through the lamp light
    snow = mat("snow", (0.85, 0.88, 0.9), rough=0.6)
    bpy.ops.mesh.primitive_uv_sphere_add(radius=1.0, segments=8, ring_count=5); proto = bpy.context.active_object
    sm = proto.data; sm.materials.append(snow); bpy.data.objects.remove(proto)
    for i in range(int(cfg.get("snow", 500))):
        y = R.uniform(-8, 4); x = path_x(y) + R.uniform(-1.2, 1.2); z = R.uniform(0.05, 1.3)
        o = bpy.data.objects.new("s", sm); sc.collection.objects.link(o)
        s_ = R.uniform(0.0015, 0.0045); o.scale = (s_, s_, s_)
        o.location = (x, y, z); o.keyframe_insert("location", frame=1)
        o.location = (x + R.uniform(-0.08, 0.08), y + R.uniform(-0.08, 0.08), z - R.uniform(0.05, 0.2)); o.keyframe_insert("location", frame=N)
    # camera + the ROV's two lamps riding with it
    if snap:
        y0, y1 = -3.2, gap[0] - 0.75
    else:
        y0, y1 = -6.0, 2.0
    co, tgt = camera(lens=float(cfg.get("lens", 24)), focus=tgt_dummy((0, 0, 0)), fstop=float(cfg.get("fstop", 2.8)))
    lamps = []
    for dx in (-0.25, 0.25):
        l = bpy.data.lights.new("rov", "SPOT"); l.energy = float(cfg.get("lamp", 18)); l.color = (0.72, 0.90, 1.0)
        l.spot_size = math.radians(70); l.spot_blend = 0.6
        if hasattr(l, "shadow_soft_size"): l.shadow_soft_size = 0.08
        o = bpy.data.objects.new("rov", l); sc.collection.objects.link(o)
        tc = o.constraints.new("TRACK_TO"); tc.target = tgt; tc.track_axis = "TRACK_NEGATIVE_Z"; tc.up_axis = "UP_Y"
        lamps.append((o, dx))
    for f in range(1, N + 1, 6):
        k = ease_io((f - 1) / max(N - 1, 1)) if snap else (f - 1) / max(N - 1, 1)
        y = y0 + (y1 - y0) * k
        hcam = 0.50 - (0.15 * k if snap else 0.0)
        co.location = (path_x(y) - 0.28, y, hx(path_x(y), y) + hcam); co.keyframe_insert("location", frame=f)
        ty = y + (1.0 if not snap else 0.75 + 0.3 * (1 - k))
        tgt.location = (path_x(ty), ty, hx(path_x(ty), ty)); tgt.keyframe_insert("location", frame=f)
        for o, dx in lamps:
            o.location = (co.location.x + dx, y - 0.05, co.location.z + 0.12); o.keyframe_insert("location", frame=f)
    co.data.dof.focus_object = tgt


def ease_io(x):
    x = max(0.0, min(1.0, x)); return x * x * (3 - 2 * x)


{"dna": shot_dna, "divide": shot_divide, "neurons": shot_neurons, "blood": shot_blood,
 "eye": shot_eye, "retina": shot_retina, "nucleus": shot_nucleus, "sponge": shot_sponge,
 "seabed": shot_seabed}[KIND]()

# ---------------------------------------------------------------- render
eng = [e.identifier for e in bpy.types.RenderSettings.bl_rna.properties["engine"].enum_items]
sc.render.engine = "BLENDER_EEVEE" if "BLENDER_EEVEE" in eng else "BLENDER_EEVEE_NEXT"
try:
    sc.eevee.taa_render_samples = int(cfg.get("samples", 24))
except Exception:
    pass
sc.render.resolution_x, sc.render.resolution_y = RW, RH; sc.render.resolution_percentage = 100
vts = [v.identifier for v in sc.view_settings.bl_rna.properties["view_transform"].enum_items]
sc.view_settings.view_transform = cfg.get("view", "Standard") if cfg.get("view", "Standard") in vts else "Filmic"
looks = [v.identifier for v in sc.view_settings.bl_rna.properties["look"].enum_items]
for lk in ("AgX - Medium High Contrast", "Medium High Contrast", "None"):
    if lk in looks:
        sc.view_settings.look = lk; break
sc.view_settings.exposure = cfg.get("exposure", 0.0)
sc.render.image_settings.file_format = "PNG"
os.makedirs(OUT, exist_ok=True)
fr = os.environ.get("TERRAIN_FRAMES")
a, b = (map(int, fr.split(":")) if fr else (1, N))
for f in range(a, min(b, N) + 1):
    sc.frame_set(f)
    sc.render.filepath = os.path.join(OUT, "frame_%04d.png" % f)
    bpy.ops.render.render(write_still=True)
print("rendered frames", a, "to", min(b, N))
