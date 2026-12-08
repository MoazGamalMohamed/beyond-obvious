# -*- coding: utf-8 -*-
"""Blender: a cinematic fly-over of REAL terrain (public-domain elevation + orthoimagery).

Run:  xvfb-run -a blender -b -noaudio -P flyover.py
Env:
  TERRAIN_DIR   folder with dem.npy (float32 metres, north up) + img.jpg (orthoimage, same bbox) + shot.json
  TERRAIN_OUT   folder for PNG frames (frame_####.png)
  TERRAIN_RES   "1920x1080" (default)
  TERRAIN_FRAMES  "start:end" subset to render (default: all), so long shots split across jobs
shot.json:
  {"km": [width_km, height_km], "exag": 1.6, "fps": 30, "seconds": 10, "lens": 28,
   "path": [[x, y, z_km], ...]   # camera positions, x/y as fractions of the map (0..1, y=0 south), z in km above sea level
   "look": [[x, y, z_km], ...]   # look-at points, same count as path (or one point)
   "sun": [elev_deg, azimuth_deg], "haze": 0.02, "tint": [r, g, b] (optional grade for the image)}
"""
import os, json, math
import bpy, numpy as np
from mathutils import Vector

D = os.environ["TERRAIN_DIR"]; OUT = os.environ.get("TERRAIN_OUT", os.path.join(D, "frames"))
cfg = json.load(open(os.path.join(D, "shot.json")))
RW, RH = map(int, os.environ.get("TERRAIN_RES", "1920x1080").split("x"))
WKM, HKM = cfg["km"]; EX = cfg.get("exag", 1.5)

bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene

# ---------------------------------------------------------------- terrain mesh from the DEM
dem = np.load(os.path.join(D, "dem.npy")).astype(np.float32)
dem = np.where(np.isfinite(dem) & (dem > -500), dem, np.nanmedian(dem))
step = max(1, int(math.ceil(max(dem.shape) / 1100)))          # keep the grid under ~1.2 M vertices
dem = dem[::step, ::step]
ny, nx = dem.shape
xs = np.linspace(-WKM / 2, WKM / 2, nx, dtype=np.float32)
ys = np.linspace(HKM / 2, -HKM / 2, ny, dtype=np.float32)    # row 0 = north
X, Y = np.meshgrid(xs, ys)
Z = dem / 1000.0 * EX
verts = np.stack([X, Y, Z], -1).reshape(-1, 3)
ii = np.arange(ny * nx).reshape(ny, nx)
quads = np.stack([ii[:-1, :-1], ii[:-1, 1:], ii[1:, 1:], ii[1:, :-1]], -1).reshape(-1, 4)
me = bpy.data.meshes.new("terrain")
me.vertices.add(len(verts)); me.vertices.foreach_set("co", verts.ravel())
me.loops.add(quads.size); me.loops.foreach_set("vertex_index", quads.ravel())
me.polygons.add(len(quads)); me.polygons.foreach_set("loop_start", np.arange(0, quads.size, 4))
me.polygons.foreach_set("loop_total", np.full(len(quads), 4))
uv = me.uv_layers.new(name="UVMap")
u = (np.arange(nx) / (nx - 1)).astype(np.float32); v = (1 - np.arange(ny) / (ny - 1)).astype(np.float32)
U, V = np.meshgrid(u, v); uvv = np.stack([U, V], -1).reshape(-1, 2)
uv.data.foreach_set("uv", uvv[quads.ravel()].ravel())
me.update(); me.polygons.foreach_set("use_smooth", np.ones(len(quads), bool))
ob = bpy.data.objects.new("terrain", me); sc.collection.objects.link(ob)

mat = bpy.data.materials.new("ground"); mat.use_nodes = True
nt = mat.node_tree; bsdf = nt.nodes.get("Principled BSDF")
tex = nt.nodes.new("ShaderNodeTexImage"); tex.image = bpy.data.images.load(os.path.join(D, "img.jpg"))
tex.interpolation = "Cubic"
hsv = nt.nodes.new("ShaderNodeHueSaturation"); hsv.inputs["Saturation"].default_value = cfg.get("sat", 1.15)
hsv.inputs["Value"].default_value = cfg.get("val", 1.1)
bc = nt.nodes.new("ShaderNodeBrightContrast"); bc.inputs["Contrast"].default_value = cfg.get("contrast", 0.22)
nt.links.new(tex.outputs["Color"], hsv.inputs["Color"]); nt.links.new(hsv.outputs["Color"], bc.inputs["Color"])
nt.links.new(bc.outputs["Color"], bsdf.inputs["Base Color"])
bsdf.inputs["Roughness"].default_value = 0.92
ob.data.materials.append(mat)

# water plane (lakes read as water, not as flat dark texture)
if cfg.get("water_km") is not None:
    bpy.ops.mesh.primitive_plane_add(size=1, location=(0, 0, cfg["water_km"] * EX))
    wp = bpy.context.active_object; wp.scale = (WKM, HKM, 1)
    wm = bpy.data.materials.new("water"); wm.use_nodes = True
    wb = wm.node_tree.nodes.get("Principled BSDF")
    wb.inputs["Base Color"].default_value = (0.02, 0.05, 0.08, 1); wb.inputs["Roughness"].default_value = 0.08
    wp.data.materials.append(wm)

# ---------------------------------------------------------------- sky, sun, haze
world = bpy.data.worlds.new("sky"); sc.world = world; world.use_nodes = True
wn = world.node_tree
try:
    sky = wn.nodes.new("ShaderNodeTexSky")
    for t in ("MULTIPLE_SCATTERING", "NISHITA", "HOSEK_WILKIE"):
        try:
            sky.sky_type = t; break
        except Exception:
            pass
    el, az = cfg.get("sun", [18, 230])
    try:
        sky.sun_elevation = math.radians(el); sky.sun_rotation = math.radians(az)
    except Exception:
        pass
    wn.links.new(sky.outputs["Color"], wn.nodes["Background"].inputs["Color"])
    wn.nodes["Background"].inputs["Strength"].default_value = cfg.get("sky", 0.35)
except Exception:
    wn.nodes["Background"].inputs["Color"].default_value = (0.5, 0.65, 0.9, 1)
el, az = cfg.get("sun", [18, 230])
sun = bpy.data.lights.new("sun", "SUN"); sun.energy = cfg.get("sun_energy", 4.0); sun.angle = math.radians(1.5)
sun.color = (1.0, 0.93, 0.82)
so = bpy.data.objects.new("sun", sun); sc.collection.objects.link(so)
so.rotation_euler = (math.radians(90 - el), 0, math.radians(az + 90))
if cfg.get("haze", 0) > 0:                                     # aerial perspective: thin volume over the map
    vol = wn.nodes.new("ShaderNodeVolumePrincipled"); vol.inputs["Density"].default_value = cfg["haze"]
    vol.inputs["Color"].default_value = (0.75, 0.85, 1.0, 1)
    wn.links.new(vol.outputs["Volume"], wn.nodes["World Output"].inputs["Volume"])

# ---------------------------------------------------------------- camera path
cam = bpy.data.cameras.new("cam"); cam.lens = cfg.get("lens", 28); cam.clip_start = 0.01; cam.clip_end = 2000
co = bpy.data.objects.new("cam", cam); sc.collection.objects.link(co); sc.camera = co
tgt = bpy.data.objects.new("tgt", None); sc.collection.objects.link(tgt)
c = co.constraints.new("TRACK_TO"); c.target = tgt; c.track_axis = "TRACK_NEGATIVE_Z"; c.up_axis = "UP_Y"
fps = cfg.get("fps", 30); N = int(cfg.get("seconds", 10) * fps)
sc.render.fps = fps; sc.frame_start = 1; sc.frame_end = N
P = lambda p: Vector(((p[0] - 0.5) * WKM, (p[1] - 0.5) * HKM, p[2] * EX))
path = cfg["path"]; look = cfg.get("look") or [[0.5, 0.5, 2.0]]
if len(look) == 1:
    look = look * len(path)
for k, (p, l) in enumerate(zip(path, look)):
    f = 1 + round((N - 1) * k / max(1, len(path) - 1))
    co.location = P(p); co.keyframe_insert("location", frame=f)
    tgt.location = P(l); tgt.keyframe_insert("location", frame=f)
for o in (co, tgt):
    for fc in o.animation_data.action.fcurves if hasattr(o.animation_data.action, "fcurves") else []:
        for kp in fc.keyframe_points:
            kp.interpolation = "BEZIER"; kp.easing = "AUTO"

# ---------------------------------------------------------------- render settings
sc.render.engine = "BLENDER_EEVEE" if "BLENDER_EEVEE" in [e.identifier for e in bpy.types.RenderSettings.bl_rna.properties["engine"].enum_items] else "BLENDER_EEVEE_NEXT"
try:
    sc.eevee.taa_render_samples = int(cfg.get("samples", 16))
except Exception:
    pass
sc.render.resolution_x, sc.render.resolution_y = RW, RH; sc.render.resolution_percentage = 100
sc.view_settings.view_transform = "AgX" if "AgX" in [v.name for v in sc.view_settings.bl_rna.properties["view_transform"].enum_items] else "Filmic"
looks = [v.identifier for v in sc.view_settings.bl_rna.properties["look"].enum_items]
for lk in (cfg.get("look_name", "AgX - Medium High Contrast"), "Medium High Contrast", "None"):
    if lk in looks:
        sc.view_settings.look = lk; break
sc.view_settings.exposure = cfg.get("exposure", -0.3)
sc.render.image_settings.file_format = "PNG"
os.makedirs(OUT, exist_ok=True)
fr = os.environ.get("TERRAIN_FRAMES")
a, b = (map(int, fr.split(":")) if fr else (1, N))
for f in range(a, min(b, N) + 1):
    sc.frame_set(f)
    sc.render.filepath = os.path.join(OUT, "frame_%04d.png" % f)
    bpy.ops.render.render(write_still=True)
print("rendered frames", a, "to", min(b, N))
