"""Blender toolkit for the how-it's-built / puzzle line (runs inside Blender 4.2, Workbench engine).

Look: bright toon 3D. Workbench renders colour + depth fast on a CPU (~1 s a frame at 1080x1920);
post.py then adds the sky, see-through water, ink lines, captions and graphics from the depth pass.
Everything is built from primitives in code, so every episode is reproducible and free.
"""
import bpy, math, os, random
from mathutils import Vector, Matrix, Euler

# ---------- palette (bright, saturated; Workbench studio light darkens a little) ----------
PAL = {
    "sand": (1.00, 0.80, 0.42), "sand_d": (0.90, 0.66, 0.30), "clay": (0.78, 0.50, 0.30), "rockbed": (0.52, 0.50, 0.55),
    "rock": (0.66, 0.64, 0.66), "steel": (1.00, 0.42, 0.10), "steel_d": (0.85, 0.30, 0.06), "concrete": (0.86, 0.87, 0.90),
    "conc_d": (0.66, 0.67, 0.72), "wet": (0.62, 0.52, 0.40), "asphalt": (0.30, 0.31, 0.36), "white": (0.97, 0.97, 0.97),
    "red": (0.95, 0.18, 0.20), "yellow": (1.00, 0.82, 0.10), "green": (0.30, 0.80, 0.35), "weed": (0.20, 0.65, 0.35),
    "blue": (0.20, 0.50, 0.95), "navy": (0.12, 0.20, 0.45), "purple": (0.55, 0.30, 0.80), "pink": (1.0, 0.55, 0.70),
    "wood": (0.70, 0.45, 0.22), "wood_d": (0.50, 0.30, 0.14), "skin": (0.96, 0.76, 0.58), "skin2": (0.80, 0.56, 0.38),
    "ink": (0.06, 0.06, 0.09), "eye": (1, 1, 1), "black": (0.05, 0.05, 0.06), "glass": (0.55, 0.85, 0.80),
    "brick": (0.80, 0.42, 0.30), "stone": (0.84, 0.78, 0.66), "stone_d": (0.70, 0.64, 0.52), "camel": (0.86, 0.64, 0.38),
    "camel_d": (0.70, 0.48, 0.26), "tent": (0.93, 0.32, 0.25), "tent2": (0.98, 0.86, 0.60), "gold": (1.0, 0.75, 0.15),
    "orange": (1.0, 0.55, 0.12), "teal": (0.10, 0.70, 0.70), "blood": (0.85, 0.10, 0.15), "n2": (0.35, 0.65, 1.0),
    "grey": (0.60, 0.60, 0.64), "dark": (0.25, 0.26, 0.30), "cream": (1.0, 0.95, 0.82), "lime": (0.65, 0.92, 0.25),
}
_MATS = {}
SHIFT_Y = -0.07


def srgb_to_lin(c):
    return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4


def mat(name):
    """Material by palette name, or by an (r,g,b) tuple."""
    key = name if isinstance(name, str) else "c_%.3f_%.3f_%.3f" % tuple(name)
    m = _MATS.get(key)
    if m is None or m.name not in bpy.data.materials:
        rgb = PAL[name] if isinstance(name, str) else name
        m = bpy.data.materials.new(key)
        m.diffuse_color = (*[srgb_to_lin(c) for c in rgb], 1.0)   # palette is sRGB; Blender wants linear
        _MATS[key] = m
    return m


# ---------- scene ----------
def reset(res=(1080, 1920), out_depth=None, near_far=(0.0, 400.0)):
    for o in list(bpy.data.objects):
        bpy.data.objects.remove(o, do_unlink=True)
    for coll in (bpy.data.meshes, bpy.data.curves, bpy.data.cameras):
        for d in list(coll):
            if d.users == 0:
                coll.remove(d)
    _MATS.clear()
    for m in list(bpy.data.materials):
        if m.users == 0:
            bpy.data.materials.remove(m)
    scn = bpy.context.scene
    scn.render.engine = "BLENDER_WORKBENCH"
    scn.view_settings.view_transform = "Standard"
    scn.view_settings.look = "None"
    sh = scn.display.shading
    sh.light = "STUDIO"
    sh.studio_light = "paint.sl"
    sh.color_type = "MATERIAL"
    sh.show_shadows = os.environ.get("HP_SHADOWS", "1") == "1"
    sh.shadow_intensity = 0.28
    sh.show_cavity = False   # cavity made grainy specks on flat boxes (moaz Dec 19: "noise")
    sh.cavity_type = "WORLD"
    sh.cavity_ridge_factor = 0.6
    sh.cavity_valley_factor = 0.9
    sh.show_object_outline = True
    sh.object_outline_color = PAL["ink"]
    sh.show_specular_highlight = False
    sh.show_backface_culling = False
    scn.display.light_direction = (0.35, -0.45, 0.82)
    scn.display.shadow_shift = 0.05
    scn.display.shadow_focus = 0.2
    scn.display.render_aa = "16"
    scn.display.shadow_shift = 0.35        # no shadow acne (speckles) on grazing surfaces
    scn.display.shadow_focus = 0.6
    scn.render.resolution_x, scn.render.resolution_y = res
    scn.render.resolution_percentage = 100
    scn.render.film_transparent = True
    scn.render.image_settings.file_format = "PNG"
    scn.render.image_settings.color_mode = "RGBA"
    scn.view_layers[0].use_pass_z = True
    # depth pass -> 16-bit PNG, linear over near_far (3 mm steps over 200 m)
    scn.use_nodes = True
    nt = scn.node_tree
    nt.nodes.clear()
    rl = nt.nodes.new("CompositorNodeRLayers")
    comp = nt.nodes.new("CompositorNodeComposite")
    nt.links.new(rl.outputs["Image"], comp.inputs["Image"])
    mr = nt.nodes.new("CompositorNodeMapRange")
    mr.inputs[1].default_value, mr.inputs[2].default_value = near_far
    mr.inputs[3].default_value, mr.inputs[4].default_value = 0.0, 1.0
    mr.use_clamp = True
    fo = nt.nodes.new("CompositorNodeOutputFile")
    fo.format.file_format = "PNG"
    fo.format.color_depth = "16"
    fo.format.color_mode = "BW"
    fo.base_path = out_depth or "/tmp"
    fo.file_slots[0].path = "d_"
    nt.links.new(rl.outputs["Depth"], mr.inputs[0])
    nt.links.new(mr.outputs[0], fo.inputs[0])
    cam = bpy.data.objects.new("CAM", bpy.data.cameras.new("CAM"))
    scn.collection.objects.link(cam)
    scn.camera = cam
    cam.data.sensor_fit = "VERTICAL"
    cam.data.sensor_height = 24.0
    cam.data.clip_start, cam.data.clip_end = 0.05, 2000
    cam.data.shift_y = SHIFT_Y          # subjects sit above the caption band
    return scn


def link(o, parent=None):
    bpy.context.scene.collection.objects.link(o)
    if parent is not None:
        o.parent = parent
    return o


def empty(name="E", loc=(0, 0, 0), parent=None, rot=(0, 0, 0), scale=1.0):
    o = bpy.data.objects.new(name, None)
    o.location = loc
    o.rotation_euler = rot
    o.scale = (scale,) * 3 if not isinstance(scale, tuple) else scale
    return link(o, parent)


def _obj(name, mesh, m, loc, rot, parent, smooth=False):
    o = bpy.data.objects.new(name, mesh)
    mesh.materials.append(mat(m))
    o.location = loc
    o.rotation_euler = rot
    if smooth:
        for p in mesh.polygons:
            p.use_smooth = True
    return link(o, parent)


def _bm_mesh(name, fn, **kw):
    import bmesh
    bm = bmesh.new()
    fn(bm, **kw)
    me = bpy.data.meshes.new(name)
    bm.to_mesh(me)
    bm.free()
    return me


def box(name, loc, size, m, rot=(0, 0, 0), parent=None, bevel=0.0):
    import bmesh

    def mk(bm):
        bmesh.ops.create_cube(bm, size=1.0)
        bmesh.ops.scale(bm, vec=Vector(size), verts=bm.verts)
        if bevel > 0:
            bmesh.ops.bevel(bm, geom=list(bm.edges), offset=bevel, segments=2, affect="EDGES")
    return _obj(name, _bm_mesh(name, mk), m, loc, rot, parent)


def cyl(name, loc, r, h, m, rot=(0, 0, 0), parent=None, verts=20, r2=None, smooth=True):
    """Vertical cylinder (or cone if r2) centred on loc."""
    import bmesh

    def mk(bm):
        bmesh.ops.create_cone(bm, cap_ends=True, segments=verts, radius1=r, radius2=r if r2 is None else r2, depth=h)
    return _obj(name, _bm_mesh(name, mk), m, loc, rot, parent, smooth=smooth)


def sphere(name, loc, r, m, parent=None, scale=(1, 1, 1), seg=16, rings=10, rot=(0, 0, 0), smooth=True):
    import bmesh

    def mk(bm):
        bmesh.ops.create_uvsphere(bm, u_segments=seg, v_segments=rings, radius=r)
        bmesh.ops.scale(bm, vec=Vector(scale), verts=bm.verts)
    return _obj(name, _bm_mesh(name, mk), m, loc, rot, parent, smooth=smooth)


def rock(name, loc, r, m="rock", parent=None, seed=0):
    import bmesh
    rnd = random.Random(seed)

    def mk(bm):
        bmesh.ops.create_icosphere(bm, subdivisions=1, radius=r)
        for v in bm.verts:
            v.co *= 0.8 + 0.35 * rnd.random()
        bmesh.ops.scale(bm, vec=Vector((1, 1, 0.65)), verts=bm.verts)
    return _obj(name, _bm_mesh(name, mk), m, loc, (rnd.random(), rnd.random(), rnd.random() * 6), parent)


def torus(name, loc, R, r, m, parent=None, rot=(0, 0, 0), seg=24, rseg=10):
    me = bpy.data.meshes.new(name)
    verts, faces = [], []
    for i in range(seg):
        a = 2 * math.pi * i / seg
        for j in range(rseg):
            b = 2 * math.pi * j / rseg
            verts.append(((R + r * math.cos(b)) * math.cos(a), (R + r * math.cos(b)) * math.sin(a), r * math.sin(b)))
    for i in range(seg):
        for j in range(rseg):
            a0 = i * rseg + j
            a1 = ((i + 1) % seg) * rseg + j
            a2 = ((i + 1) % seg) * rseg + (j + 1) % rseg
            a3 = i * rseg + (j + 1) % rseg
            faces.append((a0, a1, a2, a3))
    me.from_pydata(verts, [], faces)
    return _obj(name, me, m, loc, rot, parent, smooth=True)


def poly_prism(name, pts2d, depth, m, loc=(0, 0, 0), rot=(0, 0, 0), parent=None):
    """Extrude a 2D outline (x,z points, counter-clockwise) along y by depth, centred."""
    n = len(pts2d)
    verts = [(x, -depth / 2, z) for x, z in pts2d] + [(x, depth / 2, z) for x, z in pts2d]
    faces = [tuple(range(n))[::-1], tuple(range(n, 2 * n))]
    for i in range(n):
        j = (i + 1) % n
        faces.append((i, j, n + j, n + i))
    me = bpy.data.meshes.new(name)
    me.from_pydata(verts, [], faces)
    me.validate()
    return _obj(name, me, m, loc, rot, parent)


def grid(name, sx, sy, nx, ny, m, loc=(0, 0, 0), zf=None, parent=None):
    """Subdivided plane; zf(x, y) -> height. Returns the object (vertices editable per frame)."""
    verts, faces = [], []
    for j in range(ny + 1):
        for i in range(nx + 1):
            x = -sx / 2 + sx * i / nx
            y = -sy / 2 + sy * j / ny
            verts.append((x, y, zf(x, y) if zf else 0.0))
    for j in range(ny):
        for i in range(nx):
            a = j * (nx + 1) + i
            faces.append((a, a + 1, a + nx + 2, a + nx + 1))
    me = bpy.data.meshes.new(name)
    me.from_pydata(verts, [], faces)
    return _obj(name, me, m, loc, (0, 0, 0), parent)


def shell(name, r0, r1, h, th, m, loc=(0, 0, 0), rot=(0, 0, 0), parent=None, a0=0.0, a1=2 * math.pi, cap=None,
          seg=28):
    """Hollow tube/cup wall: radius r0 at bottom -> r1 at top, wall thickness th, angles a0..a1 (cut-away when
    a partial arc). cap='top'|'bottom' closes one end (a cup). Cut faces are closed so it reads as solid."""
    full = abs(a1 - a0 - 2 * math.pi) < 1e-6
    n = seg if full else seg + 1
    verts, faces = [], []

    def ring(z, r):
        return [(r * math.cos(a0 + (a1 - a0) * i / seg), r * math.sin(a0 + (a1 - a0) * i / seg), z) for i in range(n)]
    rings = [ring(0, r0), ring(h, r1), ring(h, r1 - th), ring(0, r0 - th)]   # outer bottom, outer top, inner top, inner bottom
    for rg in rings:
        verts += rg
    def idx(rr, i):
        return rr * n + (i % n)
    for i in range(seg):
        for rr in range(4):
            rn = (rr + 1) % 4
            faces.append((idx(rr, i), idx(rr, i + 1), idx(rn, i + 1), idx(rn, i)))
    if not full:
        faces.append(tuple(idx(rr, 0) for rr in range(4))[::-1])
        faces.append(tuple(idx(rr, seg) for rr in range(4)))
    if cap:
        z = h if cap == "top" else 0.0
        rr = r1 if cap == "top" else r0
        c = len(verts)
        verts.append((0, 0, z))
        base = 1 if cap == "top" else 0
        for i in range(seg):
            faces.append((c, idx(base, i), idx(base, i + 1)))
    me = bpy.data.meshes.new(name)
    me.from_pydata(verts, [], faces)
    me.validate()
    return _obj(name, me, m, loc, rot, parent, smooth=False)


def hide(o, flag=True):
    o.hide_render = flag
    for c in o.children_recursive:
        c.hide_render = flag


# ---------- easing ----------
def clamp(x, a=0.0, b=1.0):
    return a if x < a else b if x > b else x


def ease(u):
    u = clamp(u)
    return u * u * (3 - 2 * u)


def ease_out(u):
    u = clamp(u)
    return 1 - (1 - u) ** 3


def ease_in(u):
    u = clamp(u)
    return u ** 3


def back_out(u, s=1.7):
    u = clamp(u) - 1
    return u * u * ((s + 1) * u + s) + 1


def bounce(u):
    u = clamp(u)
    if u < 1 / 2.75:
        return 7.5625 * u * u
    if u < 2 / 2.75:
        u -= 1.5 / 2.75
        return 7.5625 * u * u + .75
    if u < 2.5 / 2.75:
        u -= 2.25 / 2.75
        return 7.5625 * u * u + .9375
    u -= 2.625 / 2.75
    return 7.5625 * u * u + .984375


def seg(t, a, b):
    """0..1 progress of t across [a, b]."""
    return clamp((t - a) / (b - a)) if b > a else float(t >= a)


def mix(a, b, u):
    if isinstance(a, (tuple, list, Vector)):
        return Vector(a).lerp(Vector(b), u)
    return a + (b - a) * u


# ---------- camera ----------
def cam_look(loc, target, lens=32.0, roll=0.0):
    cam = bpy.context.scene.camera
    cam.location = Vector(loc)
    d = Vector(target) - Vector(loc)
    q = d.to_track_quat("-Z", "Y")
    cam.rotation_euler = q.to_euler()
    if roll:
        cam.rotation_euler.rotate(Euler((0, 0, 0)))
        cam.matrix_world = cam.matrix_world @ Matrix.Rotation(roll, 4, "Z")
    cam.data.lens = lens


def cam_orbit(target, dist, yaw, pitch, lens=32.0):
    """yaw/pitch in degrees; yaw 0 = camera on -y looking +y."""
    y, p = math.radians(yaw), math.radians(pitch)
    off = Vector((math.sin(y) * math.cos(p), -math.cos(y) * math.cos(p), math.sin(p))) * dist
    cam_look(Vector(target) + off, target, lens)


def cam_path(u, a, b, ease_fn=ease):
    """a, b = dict(target, dist, yaw, pitch, lens); smooth move."""
    e = ease_fn(u)
    t = mix(a["target"], b["target"], e)
    cam_orbit(t, mix(a["dist"], b["dist"], e), mix(a["yaw"], b["yaw"], e), mix(a["pitch"], b["pitch"], e),
              mix(a.get("lens", 32), b.get("lens", 32), e))


def cam_info(anchors=None):
    cam = bpy.context.scene.camera
    d = {"m": [list(r) for r in cam.matrix_world], "lens": cam.data.lens, "sh": cam.data.sensor_height,
         "shift_y": cam.data.shift_y}
    if anchors:
        d["anchors"] = {k: list(v.matrix_world.translation if hasattr(v, "matrix_world") else v)
                        for k, v in anchors.items()}
    return d


# ---------- characters ----------
def cyl_between(name, p0, p1, r, m, parent=None, r2=None, verts=14):
    p0, p1 = Vector(p0), Vector(p1)
    d = p1 - p0
    o = cyl(name, (p0 + p1) / 2, r, d.length, m, parent=parent, r2=r2, verts=verts)
    o.rotation_euler = d.to_track_quat("Z", "Y").to_euler()
    return o


class Bean:
    """Cute bean person: egg body, big round head, big eyes with brows, small arms; optional hat/beard.
    Faces -y. Pose with .pose(t, ...) every frame."""

    def __init__(self, name, loc=(0, 0, 0), body="blue", skin="skin", h=1.0, hat=None, beard=False, parent=None,
                 rot=0.0, dress=False, hair=None, belt=None):
        self.h = h
        self.root = empty(name, loc, parent, rot=(0, 0, rot))
        self.hip = empty(name + "_hip", (0, 0, 0), self.root)
        if dress:
            cyl(name + "_body", (0, 0, 0.55 * h), 0.55 * h, 1.1 * h, body, parent=self.hip, r2=0.30 * h, verts=24)
        else:
            sphere(name + "_body", (0, 0, 0.62 * h), 0.5 * h, body, parent=self.hip, scale=(0.95, 0.82, 1.25), seg=24, rings=14)
        if belt:
            torus(name + "_belt", (0, 0, 0.55 * h), 0.46 * h, 0.05 * h, belt, parent=self.hip, rot=(0, 0, 0))
        for sd in (-1, 1):
            sphere(name + "_foot%d" % sd, (0.2 * h * sd, -0.08 * h, 0.05 * h), 0.13 * h, "dark", parent=self.root,
                   scale=(1, 1.4, 0.55))
        self.head = empty(name + "_head", (0, 0, 1.55 * h), self.hip)
        sphere(name + "_skull", (0, 0, 0), 0.42 * h, skin, parent=self.head, seg=24, rings=14)
        self.eyes, self.brows, self.pupils = [], [], []
        for sd in (-1, 1):
            e = sphere(name + "_eye%d" % sd, (0.15 * h * sd, -0.35 * h, 0.06 * h), 0.12 * h, "eye", parent=self.head,
                       scale=(1, 0.55, 1.2))
            pp = sphere(name + "_pup%d" % sd, (0.15 * h * sd, -0.42 * h, 0.05 * h), 0.06 * h, "black", parent=self.head,
                        scale=(1, 0.5, 1.2))
            b = box(name + "_brow%d" % sd, (0.15 * h * sd, -0.37 * h, 0.24 * h), (0.17 * h, 0.06 * h, 0.045 * h), "ink",
                    parent=self.head)
            self.eyes.append(e); self.pupils.append(pp); self.brows.append(b)
        self.mouth = box(name + "_mouth", (0, -0.40 * h, -0.17 * h), (0.15 * h, 0.05 * h, 0.035 * h), "ink",
                         parent=self.head)
        if beard:
            sphere(name + "_beard", (0, -0.24 * h, -0.30 * h), 0.27 * h, "white", parent=self.head, scale=(1.15, 0.75, 1.15))
            self.mouth.location = (0, -0.47 * h, -0.20 * h)
        if hair:
            sphere(name + "_hair", (0, 0.07 * h, 0.12 * h), 0.43 * h, hair, parent=self.head, scale=(1.02, 1.0, 0.85))
        if hat == "turban":
            torus(name + "_turban", (0, 0.02 * h, 0.27 * h), 0.31 * h, 0.13 * h, "white", parent=self.head)
            sphere(name + "_turbtop", (0, 0.02 * h, 0.33 * h), 0.30 * h, "white", parent=self.head, scale=(1, 1, 0.6))
        elif hat == "keffiyeh":
            sphere(name + "_kef", (0, 0.05 * h, 0.08 * h), 0.46 * h, "white", parent=self.head, scale=(1.0, 1.0, 1.05))
            box(name + "_kefb", (0, 0.25 * h, -0.35 * h), (0.85 * h, 0.4 * h, 0.6 * h), "white", parent=self.head)
            torus(name + "_agal", (0, 0.04 * h, 0.33 * h), 0.30 * h, 0.045 * h, "black", parent=self.head)
        elif hat == "helmet":
            sphere(name + "_helm", (0, 0, 0.18 * h), 0.45 * h, "yellow", parent=self.head, scale=(1, 1, 0.72))
            cyl(name + "_brim", (0, 0, 0.12 * h), 0.52 * h, 0.04 * h, "yellow", parent=self.head)
        elif hat == "bonnet":
            sphere(name + "_bon", (0, 0.08 * h, 0.12 * h), 0.46 * h, "purple", parent=self.head, scale=(1, 1, 0.9))
        elif hat == "tophat":
            cyl(name + "_top", (0, 0, 0.6 * h), 0.25 * h, 0.5 * h, "black", parent=self.head)
            cyl(name + "_brim", (0, 0, 0.36 * h), 0.42 * h, 0.04 * h, "black", parent=self.head)
        elif hat == "cap":
            sphere(name + "_cap", (0, 0, 0.16 * h), 0.43 * h, hat_col if False else "navy", parent=self.head, scale=(1, 1, 0.7))
        self.arms = []
        for sd in (-1, 1):
            sh = empty(name + "_sh%d" % sd, (0.44 * h * sd, 0, 0.98 * h), self.hip)
            sphere(name + "_arm%d" % sd, (0, 0, -0.26 * h), 0.12 * h, body, parent=sh, scale=(1, 1, 2.4))
            sphere(name + "_hand%d" % sd, (0, 0, -0.56 * h), 0.11 * h, skin, parent=sh)
            sh.rotation_euler = (0, 0.25 * sd, 0)
            self.arms.append(sh)
        self.base_eye_z = [e.scale.z for e in self.eyes]

    def pose(self, t, hop=0.0, lean=0.0, turn=None, arms=(0.25, 0.25), arms_fwd=(0.0, 0.0), brow=0.0, blink=True,
             mouth=0.0, look=(0.0, 0.0), squash=0.0, sway=0.0, talk=0.0):
        """hop: bounce height (walk/joy); brow: -1 worried/angry .. +1 surprised; mouth 0..1 open;
        arms: side raise (rad) right/left; arms_fwd: forward swing; talk: mouth flapping amount."""
        h = self.h
        b = abs(math.sin(t * 2 * math.pi * 2.2)) * hop * h
        self.hip.location = (0, 0, b)
        self.hip.rotation_euler = (lean, 0, sway * math.sin(t * 6))
        if turn is not None:
            self.root.rotation_euler.z = turn
        sq = 1 + squash
        self.hip.scale = (1 / math.sqrt(sq), 1 / math.sqrt(sq), sq)
        for k, (sh, sd) in enumerate(zip(self.arms, (-1, 1))):
            sh.rotation_euler = (arms_fwd[k], arms[k] * sd, 0)
        for k, br in enumerate(self.brows):
            sd = (-1, 1)[k]
            br.location.z = (0.24 + 0.07 * brow) * h
            br.rotation_euler = (0, (0.45 * brow * sd) if brow < 0 else (-0.2 * brow * sd), 0)
        bl = 1.0
        if blink:
            ph = (t * 0.37 + (sum(map(ord, self.root.name)) % 7) * 0.13) % 1.0
            bl = 0.12 if ph < 0.03 else 1.0
        for e, p, z0 in zip(self.eyes, self.pupils, self.base_eye_z):
            e.scale.z = z0 * bl
            p.scale.z = 1.2 * bl
        for k, p in enumerate(self.pupils):
            sd = (-1, 1)[k]
            p.location.x = (0.15 * sd + 0.04 * look[0]) * h
            p.location.z = (0.05 + 0.04 * look[1]) * h
        m = max(mouth, talk * abs(math.sin(t * 17)))
        self.mouth.scale = (1 - 0.3 * m, 1, 1 + 4.0 * m)


class Camel:
    """Low-poly cartoon camel facing -y (rot turns it). .walk(t, speed) swings legs; .sit(u) kneels."""

    def __init__(self, name, loc=(0, 0, 0), rot=0.0, parent=None, col="camel", s=1.0, saddle=None):
        self.s = s
        self.root = empty(name, loc, parent, rot=(0, 0, rot), scale=s)
        self.body = empty(name + "_bd", (0, 0, 0), self.root)
        sphere(name + "_torso", (0, 0, 1.95), 1.0, col, parent=self.body, scale=(0.55, 1.05, 0.55), seg=20, rings=12)
        sphere(name + "_hump", (0, 0.12, 2.48), 0.5, col, parent=self.body, scale=(0.9, 1.15, 0.85), seg=18, rings=10)
        if saddle:
            box(name + "_sad", (0, 0.12, 2.86), (1.0, 1.0, 0.14), saddle, parent=self.body, bevel=0.04)
        self.neck = empty(name + "_nk", (0, -0.85, 2.05), self.body)
        cyl_between(name + "_neck", (0, 0, 0), (0, -0.75, 0.95), 0.27, col, parent=self.neck, r2=0.2)
        self.head = empty(name + "_hd", (0, -0.85, 1.05), self.neck)
        sphere(name + "_skull", (0, -0.12, 0), 0.3, col, parent=self.head, scale=(0.95, 1.5, 0.9))
        sphere(name + "_snout", (0, -0.48, -0.08), 0.19, "camel_d", parent=self.head, scale=(0.95, 1.0, 0.8))
        self.eyes, self.pupils = [], []
        for sd in (-1, 1):
            self.eyes.append(sphere(name + "_eye%d" % sd, (0.19 * sd, -0.22, 0.10), 0.085, "eye", parent=self.head))
            self.pupils.append(sphere(name + "_pup%d" % sd, (0.23 * sd, -0.27, 0.10), 0.045, "black", parent=self.head))
            sphere(name + "_ear%d" % sd, (0.18 * sd, 0.12, 0.2), 0.08, "camel_d", parent=self.head, scale=(0.6, 1, 1.6))
        self.legs = []
        for k, (x, y) in enumerate(((-0.3, -0.65), (0.3, -0.65), (-0.3, 0.62), (0.3, 0.62))):
            hp = empty(name + "_leg%d" % k, (x, y, 1.62), self.body)
            cyl(name + "_thigh%d" % k, (0, 0, -0.42), 0.21, 0.9, col, parent=hp, r2=0.15)
            cyl(name + "_shin%d" % k, (0, 0, -1.12), 0.13, 0.62, "camel_d", parent=hp)
            sphere(name + "_hoof%d" % k, (0, -0.04, -1.47), 0.15, "camel_d", parent=hp, scale=(1, 1.3, 0.5))
            self.legs.append(hp)
        self.tail = cyl(name + "_tail", (0, 1.05, 1.9), 0.05, 0.6, "camel_d", parent=self.body, rot=(0.5, 0, 0))

    def walk(self, t, speed=1.0, head=0.0):
        ph = t * 2 * math.pi * 1.4 * speed
        mv = 1.0 if speed > 0 else 0.0
        for k, hp in enumerate(self.legs):
            off = (0, math.pi, math.pi, 0)[k]
            hp.rotation_euler = (0.38 * mv * math.sin(ph + off), 0, 0)
        self.body.location.z = 0.05 * abs(math.sin(ph)) * mv
        self.neck.rotation_euler = (0.10 * math.sin(ph) * mv + head, 0, 0)
        self.tail.rotation_euler = (0.5 + 0.2 * math.sin(ph * 0.5 + t), 0, 0.2 * math.sin(ph + t * 2))

    def sit(self, u):
        for k, hp in enumerate(self.legs):
            hp.rotation_euler = ((-1.3 if k < 2 else 1.3) * u, 0, 0)
        self.body.location.z = -1.1 * u


def join(objs, name=None):
    """Merge mesh objects into one (the first). Workbench draws an outline round every object, so pieces that
    tile one solid (a slab with a pit cut out) must be one object or their seams show as thin lines."""
    objs = [o for o in objs if o is not None]
    if len(objs) < 2:
        return objs[0] if objs else None
    with bpy.context.temp_override(active_object=objs[0], selected_editable_objects=objs):
        bpy.ops.object.join()
    if name:
        objs[0].name = name
    return objs[0]
