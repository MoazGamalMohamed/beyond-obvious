"""Realistic-cartoon film kit (Blender 4.2, Cycles CPU): materials, lights, water fog, models.

Look: physically lit, soft shapes, shallow focus, coloured fog from the mist pass. Everything is free: models are
sculpted in sculpt.py or built here; the presenter is Blender Studio's "Snow" rig (CC-BY, credit required).
Downloaded .blend files are only ever appended as data; their embedded scripts stay disabled.
"""
import math
import os
import random

import bmesh
import bpy
import numpy as np
from mathutils import Matrix, Vector, noise
from mathutils.bvhtree import BVHTree

HERE = os.path.dirname(os.path.abspath(__file__))
SNOW = os.environ.get("SNOW_BLEND", "/tmp/lab/dl/snow3/snow_v03.blend")


# ---------- easing ----------
def seg(t, a, b):
    return min(1.0, max(0.0, (t - a) / (b - a))) if b > a else float(t >= a)


def ease(u):
    u = min(1.0, max(0.0, u))
    return u * u * (3 - 2 * u)


def lerp(a, b, u):
    if isinstance(a, (int, float)):
        return a + (b - a) * u
    return tuple(x + (y - x) * u for x, y in zip(a, b))


# ---------- scene ----------
def new_scene(res, samples):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    s = bpy.context.scene
    r = s.render
    r.engine = "CYCLES"
    if os.environ.get("FS_DEVICE") == "GPU":              # Colab / Kaggle graphics card
        pr = bpy.context.preferences.addons["cycles"].preferences
        for kind in ("OPTIX", "CUDA"):
            try:
                pr.compute_device_type = kind
                pr.get_devices()
                if any(d.type == kind for d in pr.devices):
                    break
            except Exception:
                pass
        for d in pr.devices:
            d.use = d.type != "CPU"
        c = s.cycles
        c.device = "GPU"
    if os.environ.get("FS_ENGINE") == "EEVEE":            # real-time engine: many times faster, tested against Cycles per shot
        r.engine = "BLENDER_EEVEE_NEXT"
        e = s.eevee
        e.taa_render_samples = max(16, samples)
        e.use_raytracing = True
        e.ray_tracing_method = "SCREEN"
        e.use_shadows = True
        e.use_gtao = True
    c = s.cycles
    c.samples, c.use_adaptive_sampling, c.adaptive_threshold = samples, True, 0.03
    c.use_denoising, c.denoiser = True, "OPENIMAGEDENOISE"
    c.denoising_prefilter, c.denoising_quality = "FAST", "BALANCED"    # 37 s -> 31 s a frame at 1080p, 46 dB to the slow setting
    if os.environ.get("FS_DEVICE") == "GPU":              # denoise on the card too: on a 2-core Colab CPU it took ~40 s of every 50 s frame
        c.denoising_use_gpu = True
        r.compositor_device = "GPU"
    c.max_bounces, c.diffuse_bounces, c.glossy_bounces, c.transmission_bounces, c.transparent_max_bounces = 4, 2, 2, 4, 12
    c.caustics_reflective = c.caustics_refractive = False
    c.sample_clamp_indirect = 4
    r.use_persistent_data = True
    r.resolution_x, r.resolution_y, r.resolution_percentage = res[0], res[1], 100
    r.image_settings.file_format = "PNG"
    r.image_settings.compression = 15
    s.view_settings.view_transform = "AgX"
    s.view_settings.look = "AgX - Medium High Contrast"
    w = bpy.data.worlds.new("W")
    s.world = w
    w.use_nodes = True
    cam = bpy.data.objects.new("CAM", bpy.data.cameras.new("CAM"))
    s.collection.objects.link(cam)
    s.camera = cam
    cam.data.clip_start, cam.data.clip_end = 0.02, 500
    return s


def world(col, strength=1.0):
    b = bpy.context.scene.world.node_tree.nodes["Background"]
    b.inputs[0].default_value = (*col, 1)
    b.inputs[1].default_value = strength


class Fog:
    """Distance fog + glow in the compositor (cheap underwater depth)."""

    def __init__(self, start, depth, col, glow=0.6, power=1.0):
        s = bpy.context.scene
        s.view_layers[0].use_pass_mist = True
        s.view_layers[0].use_pass_emit = True         # light shafts and lamps shine through the fog
        ms = s.world.mist_settings
        ms.start, ms.depth, ms.falloff = start, depth, "LINEAR"
        s.use_nodes = True
        nt = s.node_tree
        nt.nodes.clear()
        N = nt.nodes.new
        rl, comp = N("CompositorNodeRLayers"), N("CompositorNodeComposite")
        p, m = N("CompositorNodeMath"), N("CompositorNodeMixRGB")
        p.operation = "POWER"
        p.inputs[1].default_value = power
        g = N("CompositorNodeGlare")
        g.glare_type, g.quality, g.threshold, g.size = "BLOOM", "MEDIUM", 1.0, 7
        g.mix = glow - 1.0
        nt.links.new(rl.outputs["Mist"], p.inputs[0])
        nt.links.new(p.outputs[0], m.inputs[0])
        nt.links.new(rl.outputs["Image"], m.inputs[1])
        self.c = m.inputs[2]
        em, ad = N("CompositorNodeMixRGB"), N("CompositorNodeMixRGB")
        em.blend_type, ad.blend_type = "MULTIPLY", "ADD"
        em.inputs[0].default_value = ad.inputs[0].default_value = 1
        nt.links.new(rl.outputs["Emit"], em.inputs[1])
        nt.links.new(p.outputs[0], em.inputs[2])
        nt.links.new(m.outputs[0], ad.inputs[1])
        nt.links.new(em.outputs[0], ad.inputs[2])
        nt.links.new(ad.outputs[0], g.inputs[0])
        nt.links.new(g.outputs[0], comp.inputs[0])
        self.col(col)

    def range(self, start, depth):
        ms = bpy.context.scene.world.mist_settings
        ms.start, ms.depth = start, depth

    def col(self, c):
        self.c.default_value = (*c, 1)


def cam(loc, tgt, lens=35, focus=None, fstop=2.8, roll=0.0):
    c = bpy.context.scene.camera
    c.location = loc
    q = (Vector(tgt) - Vector(loc)).to_track_quat("-Z", "Y")
    c.rotation_euler = (q.to_matrix() @ Matrix.Rotation(roll, 3, "Z")).to_euler()
    c.data.lens = lens
    c.data.dof.use_dof = focus is not None
    if focus is not None:
        c.data.dof.focus_distance = focus if isinstance(focus, (int, float)) else (Vector(focus) - Vector(loc)).length
        c.data.dof.aperture_fstop = fstop


# ---------- materials ----------
def pbr(name, col, rough=.5, metal=0., emit=None, es=0., bump=0., bscale=8., col2=None, cscale=3., coat=0., alpha=1.,
        sss=0., kind="noise"):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    nt = m.node_tree
    b = nt.nodes["Principled BSDF"]
    I = b.inputs
    I["Base Color"].default_value = (*col, 1)
    I["Roughness"].default_value, I["Metallic"].default_value = rough, metal
    I["Coat Weight"].default_value, I["Alpha"].default_value = coat, alpha
    I["Subsurface Weight"].default_value = sss
    I["Subsurface Radius"].default_value = (.12, .05, .03)
    if emit:
        I["Emission Color"].default_value, I["Emission Strength"].default_value = (*emit, 1), es
    tc = nt.nodes.new("ShaderNodeTexCoord")
    if bump:
        if kind == "voronoi":
            n = nt.nodes.new("ShaderNodeTexVoronoi")
            n.feature = "SMOOTH_F1"
            out = n.outputs["Distance"]
        else:
            n = nt.nodes.new("ShaderNodeTexNoise")
            n.inputs["Detail"].default_value = 6
            out = n.outputs[0]
        n.inputs["Scale"].default_value = bscale
        bp = nt.nodes.new("ShaderNodeBump")
        bp.inputs["Strength"].default_value = bump
        bp.inputs["Distance"].default_value = .05
        nt.links.new(tc.outputs["Object"], n.inputs["Vector"])
        nt.links.new(out, bp.inputs["Height"])
        nt.links.new(bp.outputs[0], I["Normal"])
    if col2:
        n = nt.nodes.new("ShaderNodeTexNoise")
        n.inputs["Scale"].default_value, n.inputs["Detail"].default_value = cscale, 5
        r = nt.nodes.new("ShaderNodeValToRGB")
        r.color_ramp.elements[0].position, r.color_ramp.elements[1].position = .38, .62
        r.color_ramp.elements[0].color, r.color_ramp.elements[1].color = (*col, 1), (*col2, 1)
        nt.links.new(tc.outputs["Object"], n.inputs["Vector"])
        nt.links.new(n.outputs[0], r.inputs[0])
        nt.links.new(r.outputs[0], I["Base Color"])
    return m


def beam_mat(name, col, strength, power=2.2):
    """Light shaft: soft glow that fades along the object's local z and towards its silhouette."""
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    nt = m.node_tree
    nt.nodes.clear()
    N = nt.nodes.new
    out, mix, tr, em = N("ShaderNodeOutputMaterial"), N("ShaderNodeAddShader"), N("ShaderNodeBsdfTransparent"), N("ShaderNodeEmission")
    tc, sep, pw, lw, inv, mul, mul2 = (N("ShaderNodeTexCoord"), N("ShaderNodeSeparateXYZ"), N("ShaderNodeMath"), N("ShaderNodeLayerWeight"),
                                       N("ShaderNodeMath"), N("ShaderNodeMath"), N("ShaderNodeMath"))
    em.inputs[0].default_value = (*col, 1)
    pw.operation, pw.inputs[1].default_value = "POWER", power
    inv.operation, inv.inputs[0].default_value = "SUBTRACT", 1.0
    mul.operation = mul2.operation = "MULTIPLY"
    mul2.inputs[1].default_value = strength
    lw.inputs[0].default_value = .35
    L = nt.links.new
    L(tc.outputs["Generated"], sep.inputs[0])
    L(sep.outputs[2], pw.inputs[0])
    L(lw.outputs["Facing"], inv.inputs[1])
    soft = N("ShaderNodeMath")
    soft.operation, soft.inputs[1].default_value = "POWER", 2.0
    L(inv.outputs[0], soft.inputs[0])
    L(pw.outputs[0], mul.inputs[0])
    L(soft.outputs[0], mul.inputs[1])
    L(mul.outputs[0], mul2.inputs[0])
    L(mul2.outputs[0], em.inputs[1])
    L(tr.outputs[0], mix.inputs[0])
    L(em.outputs[0], mix.inputs[1])
    L(mix.outputs[0], out.inputs[0])
    m["s"] = strength
    m["n"] = mul2.name
    return m


def beam_power(m, k):
    m.node_tree.nodes[m["n"]].inputs[1].default_value = m["s"] * k


# ---------- geometry ----------
def link(o, parent=None):
    bpy.context.scene.collection.objects.link(o)
    o.parent = parent
    return o


def last(e):
    """The child that was made last (Blender lists children by name, not by age)."""
    o = max(e.children, key=lambda o: o.session_uid)
    if o != e.children[-1] and not getattr(last, 'seen', None):
        last.seen = 1
        print('[last]', e.name, o.name, 'was', e.children[-1].name)
    return o


def empty(name, loc=(0, 0, 0), parent=None):
    o = bpy.data.objects.new(name, None)
    o.location = loc
    return link(o, parent)


def mesh(name, v, f, mat, parent=None, smooth=True, loc=(0, 0, 0)):
    me = bpy.data.meshes.new(name)
    me.from_pydata([tuple(x) for x in v], [], [tuple(int(k) for k in x) for x in f])
    me.materials.append(mat)
    if smooth:
        me.polygons.foreach_set("use_smooth", [True] * len(me.polygons))
    o = bpy.data.objects.new(name, me)
    o.location = loc
    return link(o, parent)


def keep(o, fn):
    """Delete the faces whose local centre fails fn(co)."""
    import bmesh
    bm = bmesh.new()
    bm.from_mesh(o.data)
    bmesh.ops.delete(bm, geom=[f for f in bm.faces if not fn(f.calc_center_median())], context="FACES")
    bm.to_mesh(o.data)
    bm.free()
    return o


def asset(name, mat, parent=None):
    d = np.load(os.path.join(HERE, "assets", name + ".npz"))
    return mesh(name, d["v"], d["f"], mat, parent)


FAST = False        # films from 23 on set this: prim() no longer updates matrix_world of what was built before (call view_layer.update() before reading it)


def shape(kind, kw):
    """The mesh of one basic shape, the same as from bpy.ops.mesh.primitive_*_add, but without the scene update that every operator call costs (0.07 s with 1,000 objects); None = let the operator do it."""
    d = {"cylinder": dict(vertices=32, radius=1., depth=2.), "cone": dict(vertices=32, radius1=1., radius2=0., depth=2.), "uv_sphere": dict(segments=32, ring_count=16, radius=1.),
         "ico_sphere": dict(subdivisions=2, radius=1.), "cube": dict(size=2.), "torus": dict(major_radius=1., minor_radius=.25, major_segments=48, minor_segments=12)}.get(kind)
    if d is None or set(kw) - set(d):
        return None
    d.update(kw)
    me = bpy.data.meshes.new(kind)
    if kind == "torus":
        n, m = d["major_segments"], d["minor_segments"]
        a, b = np.meshgrid(2 * np.pi * np.arange(n) / n, 2 * np.pi * np.arange(m) / m, indexing="ij")
        r = d["major_radius"] + d["minor_radius"] * np.cos(b)
        i, k = np.meshgrid(np.arange(n), np.arange(m), indexing="ij")
        i1, k1 = (i + 1) % n, (k + 1) % m
        me.vertices.add(n * m)
        me.vertices.foreach_set("co", np.stack([r * np.cos(a), r * np.sin(a), d["minor_radius"] * np.sin(b)], -1).astype(np.float32).ravel())
        me.loops.add(4 * n * m)
        me.loops.foreach_set("vertex_index", np.stack([i * m + k, i1 * m + k, i1 * m + k1, i * m + k1], -1).astype(np.int32).ravel())
        me.polygons.add(n * m)
        me.polygons.foreach_set("loop_start", np.arange(0, 4 * n * m, 4, dtype=np.int32))
        me.update(calc_edges=True)
        return me
    bm = bmesh.new()
    bm.loops.layers.uv.new("UVMap")
    if kind == "cube":
        bmesh.ops.create_cube(bm, size=d["size"], calc_uvs=True)
    elif kind == "uv_sphere":
        bmesh.ops.create_uvsphere(bm, u_segments=d["segments"], v_segments=d["ring_count"], radius=d["radius"], calc_uvs=True)
    elif kind == "ico_sphere":
        bmesh.ops.create_icosphere(bm, subdivisions=d["subdivisions"], radius=d["radius"], calc_uvs=True)
    else:
        r1, r2 = (d["radius"],) * 2 if kind == "cylinder" else (d["radius1"], d["radius2"])
        bmesh.ops.create_cone(bm, cap_ends=True, cap_tris=False, segments=d["vertices"], radius1=r1, radius2=r2, depth=d["depth"], calc_uvs=True)
    bm.to_mesh(me)
    bm.free()
    return me


def prim(kind, name, mat, parent=None, loc=(0, 0, 0), rot=(0, 0, 0), scale=(1, 1, 1), bevel=0., **kw):
    me = shape(kind, kw) if FAST else None
    if me is None:
        getattr(bpy.ops.mesh, "primitive_%s_add" % kind)(**kw)
        o = bpy.context.object
    else:
        o = bpy.data.objects.new(name, me)
        bpy.context.scene.collection.objects.link(o)
    o.name, o.location, o.rotation_euler, o.scale, o.parent = name, loc, rot, scale, parent
    o.data.materials.append(mat)
    o.data.polygons.foreach_set("use_smooth", [True] * len(o.data.polygons))
    if bevel:
        b = o.modifiers.new("b", "BEVEL")
        b.width, b.segments, b.limit_method = bevel, 4, "ANGLE"
    if kind in ("cylinder", "cone", "cube"):
        w = o.modifiers.new("w", "WEIGHTED_NORMAL")
        w.keep_sharp = True
    return o


def tube(name, pts, r, mat, parent=None, taper=None):
    if taper is not None and len(taper) != len(pts):          # a short taper is stretched over all the points
        n = len(pts) - 1
        taper = [taper[int(q)] + (taper[min(len(taper) - 1, int(q) + 1)] - taper[int(q)]) * (q % 1) for q in (i * (len(taper) - 1) / n for i in range(n + 1))]
    cu = bpy.data.curves.new(name, "CURVE")
    cu.dimensions, cu.bevel_depth, cu.bevel_resolution, cu.resolution_u = "3D", r, 4, 12
    sp = cu.splines.new("BEZIER")
    sp.bezier_points.add(len(pts) - 1)
    for i, p in enumerate(pts):
        b = sp.bezier_points[i]
        b.co, b.handle_left_type, b.handle_right_type = p, "AUTO", "AUTO"
        b.radius = taper[i] if taper else 1
    cu.materials.append(mat)
    return link(bpy.data.objects.new(name, cu), parent)


def light(kind, loc, energy, col=(1, 1, 1), size=1., tgt=None, parent=None, angle=60, blend=.5):
    l = bpy.data.lights.new(kind, kind)
    l.energy, l.color = energy, col
    if kind == "AREA":
        l.size = size
    elif kind == "SPOT":
        l.spot_size, l.spot_blend, l.shadow_soft_size = math.radians(angle), blend, size
    elif kind == "POINT":
        l.shadow_soft_size = size
    else:
        l.angle = size
    o = link(bpy.data.objects.new(kind, l), parent)
    o.location = loc
    if kind == "AREA":
        o.visible_camera = False                 # its dark back must never stand in the picture
    if tgt is not None:
        o.rotation_euler = (Vector(tgt) - Vector(loc)).to_track_quat("-Z", "Y").to_euler()
    return o


def terrain(name, mat, size, n, fn, parent=None):
    xs = np.linspace(-size[0] / 2, size[0] / 2, n)
    ys = np.linspace(-size[1] / 2, size[1] / 2, n)
    v = [(x, y, fn(x, y)) for y in ys for x in xs]
    f = [(j * n + i, j * n + i + 1, (j + 1) * n + i + 1, (j + 1) * n + i) for j in range(n - 1) for i in range(n - 1)]
    return mesh(name, v, f, mat, parent)


def fbm(x, y, z=0., o=6):
    return noise.fractal(Vector((x, y, z)), 1.0, 2.0, o)


def ridge(x, y, z=0., o=6):
    return noise.ridged_multi_fractal(Vector((x, y, z)), 1.0, 2.1, o, 1.0, 2.0)


# ---------- models ----------
def submarine():
    """Yellow deep-diving submersible, nose towards -y, thick round window (radius .55) in the nose."""
    R = empty("sub")
    yel = pbr("sub_y", (1., .27, .004), .28, coat=.6, bump=.03, bscale=3)
    wht = pbr("sub_w", (.85, .85, .82), .35, coat=.4)
    stl = pbr("sub_s", (.5, .52, .55), .28, 1.)
    drk = pbr("sub_d", (.02, .025, .03), .45)
    glass = pbr("sub_g", (.02, .05, .07), .03, coat=1., alpha=.12)
    lamp = pbr("sub_l", (1, 1, 1), .3, emit=(1, .93, .75), es=5)
    warm = pbr("sub_i", (.35, .26, .2), .8, emit=(1, .5, .2), es=.12)
    hull = prim("uv_sphere", "hull", yel, R, scale=(1.05, 1.75, 1.08), segments=64, ring_count=40)
    cut = prim("cylinder", "cut", drk, R, loc=(0, -1.1, .12), rot=(math.pi / 2, 0, 0), radius=.6, depth=2.4, vertices=64)
    b = hull.modifiers.new("cut", "BOOLEAN")
    b.object, b.operation = cut, "DIFFERENCE"
    cut.hide_render = True
    keep(prim("uv_sphere", "inside", warm, R, loc=(0, -.6, .12), scale=(.592, .68, .592), segments=64, ring_count=48), lambda c: c.y > -.15).visible_shadow = False
    prim("torus", "ring", stl, R, loc=(0, -1.47, .12), rot=(math.pi / 2, 0, 0), major_radius=.62, minor_radius=.1, major_segments=64, minor_segments=20)
    for k in range(12):
        a = k * math.pi / 6
        prim("cylinder", "bolt", drk, R, loc=(.63 * math.cos(a), -1.565, .12 + .63 * math.sin(a)), rot=(math.pi / 2, 0, 0), radius=.03, depth=.04, vertices=6)
    prim("uv_sphere", "glass", glass, R, loc=(0, -1.36, .12), scale=(.57, .26, .57), segments=48, ring_count=24)
    prim("cube", "belt", wht, R, loc=(0, .72, -.05), scale=(1.09, .58, .1), bevel=.08, size=2)
    prim("cylinder", "tower", yel, R, loc=(0, .15, 1.12), radius=.42, depth=.5, vertices=48, bevel=.1)
    prim("cylinder", "hatch", stl, R, loc=(0, .15, 1.42), radius=.3, depth=.12, vertices=40, bevel=.03)
    tube("rail", [(-.34, -.35, 1.05), (-.34, -.3, 1.75), (.34, -.3, 1.75), (.34, -.35, 1.05)], .03, stl, R)
    for s in (-1, 1):
        prim("cylinder", "skid", stl, R, loc=(s * .75, 0, -1.25), rot=(math.pi / 2, 0, 0), radius=.09, depth=2.8, vertices=24, bevel=.05)
        for y in (-.8, .8):
            tube("leg", [(s * .75, y, -1.25), (s * .7, y, -.7)], .05, stl, R)
        d = empty("thr", (s * 1.25, .75, .05), R)
        prim("torus", "duct", wht, d, rot=(math.pi / 2, 0, 0), major_radius=.34, minor_radius=.075, major_segments=48)
        p = empty("prop.%s" % ("R" if s > 0 else "L"), (0, 0, 0), d)
        for k in range(4):
            prim("cube", "bl", stl, p, loc=(.16 * math.cos(k * math.pi / 2), 0, .16 * math.sin(k * math.pi / 2)),
                 rot=(.5, -k * math.pi / 2, 0), scale=(.15, .015, .05), size=2)
        prim("uv_sphere", "hub", drk, p, scale=(.07, .12, .07))
        prim("cylinder", "arm", stl, R, loc=(s * 1.02, .75, .05), rot=(0, math.pi / 2, 0), radius=.07, depth=.5)
        prim("cylinder", "lampb", drk, R, loc=(s * .55, -1.15, .98), rot=(math.pi / 2 - .15, 0, 0), radius=.17, depth=.32, vertices=32, bevel=.04)
        prim("cylinder", "lamp", lamp, R, loc=(s * .55, -1.32, .955), rot=(math.pi / 2 - .15, 0, 0), radius=.135, depth=.03, vertices=32)
    for rot, sc in (((0, 0, 0), (.04, .35, .75)), ((0, math.pi / 2, 0), (.04, .35, .75))):
        prim("cube", "fin", yel, R, loc=(0, 1.75, .05), rot=rot, scale=sc, bevel=.05, size=2)
    return R


def head_beams(sub, power=900, strength=.5, length=9., col=(1, .9, .7)):
    m = beam_mat("beam", col, strength, 3.2)
    out = [m]
    for s in (-1, 1):
        l = light("SPOT", (s * .55, -1.4, .95), power, col, .1, (s * .9, -8, -.4), sub, 38, .6)
        o = prim("cone", "cone", m, sub, radius1=2.3, radius2=.12, depth=length, vertices=48, end_fill_type="NOTHING")
        d = (Vector((s * .9, -8, -.4)) - l.location).normalized()
        o.rotation_euler = d.to_track_quat("-Z", "Y").to_euler()
        o.location = l.location + d * length / 2
        for a in ("visible_shadow", "visible_diffuse", "visible_glossy"):
            setattr(o, a, False)
        o.modifiers.clear()
        out.append(l)
    return out


def fan(name, base, tip, n, mat, rib, parent, wave=.05):
    """Ribbed fin between two poly-lines (base, tip lists of points)."""
    base, tip = [Vector(p) for p in base], [Vector(p) for p in tip]
    v, f, K = [], [], 6
    for i in range(n + 1):
        u = i / n * (len(base) - 1)
        k = min(int(u), len(base) - 2)
        a, b = base[k].lerp(base[k + 1], u - k), tip[k].lerp(tip[k + 1], u - k)
        b = a + (b - a) * (1 if i % 2 == 0 else .9)
        nrm = (b - a).cross(base[-1] - base[0]).normalized()
        for j in range(K + 1):
            v.append(a.lerp(b, j / K) + nrm * wave * math.sin(j / K * 2.4 + i * .9) * j / K)
        if i % 2 == 0:
            tube(name + "_r", [v[-K - 1], v[-K // 2 - 1], v[-1]], .018, rib, parent, (1, .7, .25))
    for i in range(n):
        for j in range(K):
            q = i * (K + 1) + j
            f.append((q, q + 1, q + K + 2, q + K + 1))
    return mesh(name, v, f, mat, parent)


def anglerfish():
    """Faces -x. Returns dict(root, jaw, lure, rod builder data, lights)."""
    R = empty("angler")
    skin = pbr("ang", (.045, .022, .03), .38, bump=.55, bscale=9, col2=(.13, .05, .045), cscale=2.4, coat=.35, kind="voronoi")
    gum = pbr("gum", (.28, .03, .04), .3, coat=.6, bump=.2, bscale=14)
    tooth = pbr("tooth", (.85, .82, .66), .18, coat=.8, sss=.2)
    finm = pbr("fin", (.09, .035, .05), .4, alpha=.8, coat=.3)
    body = asset("angler_body", skin, R)
    jp = empty("jawp", (.18, 0, -.05), R)
    jaw = asset("angler_jaw", skin, jp)
    jaw.location = (-.18, 0, .05)
    prim("uv_sphere", "tongue", gum, jp, loc=(-.62, 0, -.55), scale=(.6, .38, .12), segments=32, ring_count=16)
    prim("uv_sphere", "throat", pbr("thr", (.05, .004, .008), .6), R, loc=(-.05, 0, -.05), scale=(.3, .5, .42))
    dg = bpy.context.evaluated_depsgraph_get()
    bvh, jbvh = BVHTree.FromObject(body, dg), BVHTree.FromObject(jaw, dg)      # both in their own local space
    rnd = random.Random(4)

    def tooth_at(p, d, ln, parent):
        d = Vector(d).normalized()
        o = prim("cone", "t", tooth, parent, radius1=.05 + ln * .06, radius2=.004, depth=ln, vertices=12)
        o.modifiers.clear()
        o.rotation_euler = d.to_track_quat("Z", "Y").to_euler()
        o.location = Vector(p) + d * ln * .42
    for k in range(15):
        a = math.radians(-78 + 156 * k / 14)
        ln = rnd.uniform(.2, .46) * (1.15 if k % 2 else .7)
        x, y = -.45 - .955 * math.cos(a), .67 * math.sin(a)
        low = jbvh.ray_cast(Vector((x, y, .6)), Vector((0, 0, -1)))
        if low[0] is not None:
            tooth_at(low[0] + Vector((.18, 0, -.08)), (.16 * math.cos(a), -.18 * math.sin(a), 1), ln, jp)
        x2, y2 = -.42 - .86 * math.cos(a), .55 * math.sin(a)
        hit = bvh.ray_cast(Vector((x2, y2, -.05)), Vector((0, 0, 1)))
        if hit[0] is not None and hit[0].z < .42:
            tooth_at(hit[0] + Vector((0, 0, .03)), (.18 * math.cos(a), -.1 * math.sin(a), -1), ln * .85, R)
    eye = pbr("eye", (.55, .62, .5), .05, coat=1., emit=(.25, .5, .45), es=.12)
    pup = pbr("pup", (.002, .002, .004), .02, coat=1.)
    for s in (-1, 1):
        prim("uv_sphere", "eye", eye, R, loc=(-.9, s * .5, .66), scale=(.115,) * 3)
        d = Vector((-.8, s * .55, .05)).normalized()
        prim("uv_sphere", "pupil", pup, R, loc=Vector((-.9, s * .5, .66)) + d * .06, scale=(.07,) * 3)
        P = empty("pec.%d" % s, (.45, s * .74, -.05), R)
        fan("pecf", [(0, 0, .16), (0, 0, -.16)], [(.5, s * .32, .42), (.62, s * .4, -.3)], 10, finm, skin, P)
    fan("dors", [(.75, 0, .88), (1.35, 0, .42)], [(1.05, 0, 1.35), (1.85, 0, .85)], 10, finm, skin, R)
    fan("anal", [(.95, 0, -.5), (1.35, 0, -.2)], [(1.2, 0, -.95), (1.8, 0, -.6)], 8, finm, skin, R)
    T = empty("tail", (1.7, 0, .12), R)
    fan("tailf", [(0, 0, .15), (0, 0, -.15)], [(.75, 0, .72), (.95, 0, .0), (.75, 0, -.68)], 14, finm, skin, T)
    rod = tube("rod", [(-.62, 0, .98), (-.95, 0, 1.5), (-1.6, 0, 1.55), (-2.05, 0, 1.0)], .045, skin, R, (1.3, 1, .7, .5))
    L = empty("lurep", (-2.05, 0, .72), R)
    lm = lure_mat(.9)
    lu = asset("lure", lm, L)
    lu.scale = (.5,) * 3
    lt = light("POINT", (0, 0, 0), 60, (.25, .9, 1.), .16, None, L)
    lu.visible_shadow = False
    return dict(root=R, jaw=jp, lure=L, light=lt, lmat=lm, tail=T, rod=rod, body=body)


def lure_mat(es):
    m = pbr("lure", (.2, .75, .85), .25, emit=(.12, .85, 1.), es=es, coat=1.)
    nt = m.node_tree
    n, r, tc = nt.nodes.new("ShaderNodeTexNoise"), nt.nodes.new("ShaderNodeValToRGB"), nt.nodes.new("ShaderNodeTexCoord")
    n.inputs["Scale"].default_value = 3.5
    r.color_ramp.elements[0].color, r.color_ramp.elements[1].color = (.01, .25, .5, 1), (.55, 1, .95, 1)
    r.color_ramp.elements[0].position, r.color_ramp.elements[1].position = .35, .65
    nt.links.new(tc.outputs["Object"], n.inputs["Vector"])
    nt.links.new(n.outputs[0], r.inputs[0])
    nt.links.new(r.outputs[0], nt.nodes["Principled BSDF"].inputs["Emission Color"])
    return m


def small_fish(name="prey"):
    """Faces +x, length ~2. Swim by bending: fish_bend(o, phase, amp)."""
    R = empty(name)
    sil = pbr("sil", (.35, .5, .62), .22, .75, bump=.25, bscale=26, col2=(.7, .8, .85), cscale=5, kind="voronoi", coat=.5)
    finm = pbr("pfin", (.5, .6, .65), .3, alpha=.6)
    b = asset("prey", sil, R)
    ey, pu = pbr("pey", (.9, .9, .8), .05, coat=1.), pbr("ppu", (.004, .004, .008), .03, coat=1.)
    for s in (-1, 1):
        prim("uv_sphere", "e", ey, R, loc=(.76, s * .165, .09), scale=(.105, .07, .105))
        prim("uv_sphere", "p", pu, R, loc=(.775, s * .205, .09), scale=(.06, .042, .06))
        fan("pp", [(.3, s * .2, -.02), (.3, s * .2, -.16)], [(-.05, s * .42, -.05), (.0, s * .4, -.32)], 8, finm, sil, R)
    fan("pd", [(.35, 0, .33), (-.25, 0, .24)], [(.2, 0, .62), (-.45, 0, .42)], 10, finm, sil, R)
    fan("pt", [(-1.0, 0, .06), (-1.0, 0, -.04)], [(-1.5, 0, .45), (-1.32, 0, .0), (-1.5, 0, -.42)], 12, finm, sil, R)
    return R


def presenter():
    """Append the Snow rig (data only, scripts off) and return the armature, arms lowered."""
    with bpy.data.libraries.load(SNOW, link=False) as (a, b):
        b.collections = ["CH-snow"]
    bpy.context.scene.collection.children.link(b.collections[0])
    rig = next(o for o in b.collections[0].all_objects if o.type == "ARMATURE" and o.name.startswith("RIG"))
    for o in b.collections[0].all_objects:
        for md in o.modifiers:
            if md.type == "SUBSURF":
                md.render_levels = min(md.render_levels, 1)
    P = rig.pose.bones
    for sd, k in (("L", 1), ("R", -1)):         # arms hang down: move the wrist targets (the rig's arms are on IK)
        bpy.context.view_layer.update()
        b = P["IK-MSTR-Wrist." + sd]
        T = Matrix.Translation(b.head)
        WREST[sd] = (b.matrix.copy(), T.inverted())
        b.matrix = Matrix.Translation((.30 * k, -.16, .98)) @ Matrix.Rotation(1.3 * k, 4, "Y") @ T.inverted() @ b.matrix
    bpy.context.view_layer.update()
    return rig


WREST = {}
HANG = {"L": (.30, -.16, .98, 1.3, 0.), "R": (-.30, -.16, .98, 1.3, 0.)}


def arms(rig, L=None, R=None):
    """Move the hands. Each = (x, y, z, drop, turn) in the character's own space (it looks to -y, its left hand is +x):
    drop 1.3 = hand hangs down, 0 = level, -1.3 = fingers up; turn swings the hand forward. None = hanging."""
    for sd, k, v in (("L", 1, L), ("R", -1, R)):
        x, y, z, d, tz = v or HANG[sd]
        M0, Ti = WREST[sd]
        b = rig.pose.bones["IK-MSTR-Wrist." + sd]
        b.matrix = Matrix.Translation((x, y, z)) @ Matrix.Rotation(-tz * k, 4, "Z") @ Matrix.Rotation(d * k, 4, "Y") @ Ti @ M0
        bpy.context.view_layer.update()


def mixp(a, b, u):
    return tuple(lerp(p, q, u) for p, q in zip(a, b))


def face(rig, brows=0., lids=0., jaw=0., yaw=0., pitch=0., lean=0., blink=9., tilt=0.):
    """brows 0..1 up, lids -1 closed .. +1 wide, jaw 0..1 open; blink = time since the blink started."""
    if 0 <= blink < .22:
        lids = lerp(lids, -1., math.sin(blink / .22 * math.pi))
    P = rig.pose.bones

    def put(n, loc=None, rot=None):
        if n in P:
            if loc:
                P[n].location = loc
            if rot:
                P[n].rotation_mode = "XYZ"
                P[n].rotation_euler = rot
    for s in "LR":
        put("MSTR-Eyebrow." + s, (.02 * brows, 0, 0))
        put("MSTR-Eyelid_Upper." + s, (.03 * lids, 0, 0))
        put("MSTR-Eyelid_Lower." + s, (-.008 * max(0, lids), 0, 0))
    put("Jaw", rot=(.32 * jaw, 0, 0))
    put("FK-Head", rot=(pitch, yaw, tilt))
    put("FK-Neck", rot=(pitch * .4 + lean, yaw * .5, 0))


def fuse(root):
    """Join a model's meshes into one (for bending). Returns (object, rest coordinates)."""
    bpy.context.view_layer.update()
    dg = bpy.context.evaluated_depsgraph_get()
    v, f, mi, mats, n = [], [], [], [], 0
    for o in list(root.children_recursive):
        if o.type not in ("MESH", "CURVE"):
            continue
        me = bpy.data.meshes.new_from_object(o.evaluated_get(dg))
        M = root.matrix_world.inverted() @ o.matrix_world
        base = len(mats)
        mats += [m for m in me.materials]
        v += [M @ x.co for x in me.vertices]
        f += [tuple(k + n for k in p.vertices) for p in me.polygons]
        mi += [base + p.material_index for p in me.polygons]
        n = len(v)
    for o in list(root.children_recursive):
        bpy.data.objects.remove(o)
    me = bpy.data.meshes.new(root.name + "_f")
    me.from_pydata(v, [], f)
    for m in mats:
        me.materials.append(m)
    me.polygons.foreach_set("material_index", mi)
    me.polygons.foreach_set("use_smooth", [True] * len(f))
    o = link(bpy.data.objects.new(root.name + "_f", me), root)
    return o, np.array(v, np.float32)


def swim(fused, phase, amp=.16):
    o, r = fused
    k = np.clip((.5 - r[:, 0]) / 1.9, 0, 1) ** 1.6
    w = r.copy()
    w[:, 1] += amp * k * np.sin(phase + r[:, 0] * 2.6)
    o.data.vertices.foreach_set("co", w.ravel())
    o.data.update()
