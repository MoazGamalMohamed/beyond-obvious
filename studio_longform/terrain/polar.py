# -*- coding: utf-8 -*-
"""Blender: Antarctica with and without its ice, from real NOAA elevation data (public domain).

Run:  xvfb-run -a blender -b -noaudio -P polar.py
Env:  TERRAIN_DIR (bed.npy, surf.npy, shot.json), TERRAIN_OUT, TERRAIN_RES, TERRAIN_FRAMES (as flyover.py)

Inputs (written by fetch_terrain.py for a "kind": "polar" shot):
  bed.npy   bedrock elevation, metres (NOAA ETOPO1 Bedrock), Antarctic Polar Stereographic grid, row 0 = north edge
  surf.npy  ice-surface elevation, metres (NOAA ETOPO1 Ice Surface), same grid
shot.json:
  {"kind": "polar", "bbox_m": [x0, y0, x1, y1] (EPSG:3031 metres), "px": [w, h], "exag": 30,
   "seconds": 10, "fps": 30, "lens": 35, "samples": 24,
   "path": [[x, y, z_km], ...], "look": [[x, y, z_km], ...]   # x/y = fractions of the map (y=0 south edge),
                                                               # z = scene km (NOT exaggerated)
   "melt": [f0, f1]      # fraction of the shot over which the ice drains away (omit = ice stays; "ice": false = no ice)
   "sea": [m0, m1, f0, f1]  # optional: sea level (metres) animated from m0 to m1 between fractions f0..f1
   "sun": [elev_deg, azimuth_deg], "exposure": -0.2, "sea_plane": true, "haze": 0.0}

The ice is a second surface (ice top) that sinks to just below the bedrock as "melt" runs: the thinnest ice
(over mountains) goes first, so peaks break through before the basins empty, as they would if the ice thinned.
Sea level stays at today's 0 m unless "sea" is given. Isostatic rebound is NOT modelled (the narration says so).
"""
import os, json, math
import bpy, numpy as np

D = os.environ["TERRAIN_DIR"]; OUT = os.environ.get("TERRAIN_OUT", os.path.join(D, "frames"))
cfg = json.load(open(os.path.join(D, "shot.json")))
RW, RH = map(int, os.environ.get("TERRAIN_RES", "1920x1080").split("x"))
x0, y0, x1, y1 = cfg["bbox_m"]
U = cfg.get("unit_km", 100.0)                                 # scene unit = 100 km (keeps EEVEE shadows precise)
WKM, HKM = (x1 - x0) / 1000.0 / U, (y1 - y0) / 1000.0 / U
EX = cfg.get("exag", 30.0) / U
fps = cfg.get("fps", 30); N = int(cfg.get("seconds", 10) * fps)

bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
sc.render.fps = fps; sc.frame_start = 1; sc.frame_end = N


def clean(a):
    a = a.astype(np.float32)
    return np.where(np.isfinite(a) & (a > -11000), a, np.nanmedian(a))


bed = clean(np.load(os.path.join(D, "bed.npy")))
surf = clean(np.load(os.path.join(D, "surf.npy"))) if os.path.exists(os.path.join(D, "surf.npy")) else bed.copy()
step = max(1, int(math.ceil(max(bed.shape) / cfg.get("grid", 1000))))
bed, surf = bed[::step, ::step], surf[::step, ::step]
ny, nx = bed.shape
xs = np.linspace(-WKM / 2, WKM / 2, nx, dtype=np.float32)
ys = np.linspace(HKM / 2, -HKM / 2, ny, dtype=np.float32)      # row 0 = north edge of the map
X, Y = np.meshgrid(xs, ys)
ii = np.arange(ny * nx).reshape(ny, nx)
QUADS = np.stack([ii[:-1, :-1], ii[:-1, 1:], ii[1:, 1:], ii[1:, :-1]], -1).reshape(-1, 4)


def grid(name, Zm):
    verts = np.stack([X, Y, Zm / 1000.0 * EX], -1).reshape(-1, 3).astype(np.float32)
    me = bpy.data.meshes.new(name)
    me.vertices.add(len(verts)); me.vertices.foreach_set("co", verts.ravel())
    me.loops.add(QUADS.size); me.loops.foreach_set("vertex_index", QUADS.ravel())
    me.polygons.add(len(QUADS)); me.polygons.foreach_set("loop_start", np.arange(0, QUADS.size, 4))
    me.polygons.foreach_set("loop_total", np.full(len(QUADS), 4))
    me.update(); me.polygons.foreach_set("use_smooth", np.ones(len(QUADS), bool))
    ob = bpy.data.objects.new(name, me); sc.collection.objects.link(ob)
    return ob, verts


def ramp(z):
    """Bedrock colour by elevation (metres): dark sea floor, brown-grey lowland rock, pale high rock."""
    stops = [(-6000, (0.020, 0.035, 0.070)), (-1500, (0.045, 0.080, 0.120)), (-200, (0.120, 0.160, 0.180)),
             (0, (0.040, 0.040, 0.044)), (700, (0.062, 0.060, 0.064)), (1800, (0.100, 0.098, 0.104)),
             (2900, (0.190, 0.190, 0.200))]                    # linear albedo: dark grey rock, paler summits
    zs = np.array([s[0] for s in stops], np.float32)
    out = np.zeros(z.shape + (4,), np.float32); out[..., 3] = 1
    for k in range(3):
        out[..., k] = np.interp(z, zs, np.array([s[1][k] for s in stops], np.float32))
    return out


# ---------------------------------------------------------------- bedrock
bob, _ = grid("bedrock", bed)
col = bob.data.color_attributes.new("col", "FLOAT_COLOR", "POINT")
col.data.foreach_set("color", ramp(bed if cfg.get("sea_plane", True) else np.maximum(bed, 0.0)).ravel())   # inland: rock colours only
bm = bpy.data.materials.new("rock"); bm.use_nodes = True
nt = bm.node_tree; bsdf = nt.nodes.get("Principled BSDF")
at = nt.nodes.new("ShaderNodeAttribute"); at.attribute_name = "col"
nt.links.new(at.outputs["Color"], bsdf.inputs["Base Color"])
bsdf.inputs["Roughness"].default_value = 0.9
bob.data.materials.append(bm)

# ---------------------------------------------------------------- ice (top surface that drains away)
if cfg.get("ice", True):
    thick = surf - bed
    on = thick > 15
    sunk = bed - 150.0                                           # just under the rock: hidden once "melted"
    iob, _ = grid("ice", np.where(on, surf, sunk))
    iob.shape_key_add(name="Basis")
    gone = iob.shape_key_add(name="melted", from_mix=False)
    gz = np.stack([X, Y, sunk / 1000.0 * EX], -1).reshape(-1, 3).astype(np.float32)
    gone.data.foreach_set("co", gz.ravel())
    im = bpy.data.materials.new("ice"); im.use_nodes = True
    ib = im.node_tree.nodes.get("Principled BSDF")
    ib.inputs["Base Color"].default_value = (0.86, 0.92, 0.98, 1)
    ib.inputs["Roughness"].default_value = 0.3
    iob.data.materials.append(im)
    m = cfg.get("melt")
    if m:
        fa, fb = 1 + round((N - 1) * m[0]), 1 + round((N - 1) * m[1])
        gone.value = 0.0; gone.keyframe_insert("value", frame=fa)
        gone.value = 1.0; gone.keyframe_insert("value", frame=fb)

# ---------------------------------------------------------------- sea
bpy.ops.mesh.primitive_plane_add(size=1, location=(0, 0, 0 if cfg.get("sea_plane", True) else -50))
sea = bpy.context.active_object; sea.scale = (WKM * 8, HKM * 8, 1)       # "sea_plane": false = inland shot, no sea
wm = bpy.data.materials.new("sea"); wm.use_nodes = True
wb = wm.node_tree.nodes.get("Principled BSDF")
wb.inputs["Base Color"].default_value = (0.012, 0.045, 0.090, 1)
wb.inputs["Roughness"].default_value = 0.12
sea.data.materials.append(wm)
s = cfg.get("sea")
if s:
    fa, fb = 1 + round((N - 1) * s[2]), 1 + round((N - 1) * s[3])
    sea.location.z = s[0] / 1000.0 * EX; sea.keyframe_insert("location", index=2, frame=fa)
    sea.location.z = s[1] / 1000.0 * EX; sea.keyframe_insert("location", index=2, frame=fb)

# ---------------------------------------------------------------- sky and sun
world = bpy.data.worlds.new("sky"); sc.world = world; world.use_nodes = True
wn = world.node_tree
el, az = cfg.get("sun", [22, 210])
try:
    sky = wn.nodes.new("ShaderNodeTexSky")
    for t in ("MULTIPLE_SCATTERING", "NISHITA", "HOSEK_WILKIE"):
        try:
            sky.sky_type = t; break
        except Exception:
            pass
    try:
        sky.sun_elevation = math.radians(el); sky.sun_rotation = math.radians(az)
    except Exception:
        pass
    wn.links.new(sky.outputs["Color"], wn.nodes["Background"].inputs["Color"])
    wn.nodes["Background"].inputs["Strength"].default_value = cfg.get("sky", 0.3)
except Exception:
    wn.nodes["Background"].inputs["Color"].default_value = (0.45, 0.6, 0.85, 1)
if cfg.get("haze", 0) > 0:                                     # aerial perspective over long inland views
    vol = wn.nodes.new("ShaderNodeVolumePrincipled"); vol.inputs["Density"].default_value = cfg["haze"]
    vol.inputs["Color"].default_value = (0.75, 0.85, 1.0, 1)
    wn.links.new(vol.outputs["Volume"], wn.nodes["World Output"].inputs["Volume"])
sun = bpy.data.lights.new("sun", "SUN"); sun.energy = cfg.get("sun_energy", 3.5); sun.angle = math.radians(1.0)
sun.color = (1.0, 0.95, 0.88)
so = bpy.data.objects.new("sun", sun); sc.collection.objects.link(so)
so.rotation_euler = (math.radians(90 - el), 0, math.radians(az + 90))

# ---------------------------------------------------------------- camera
from mathutils import Vector
cam = bpy.data.cameras.new("cam"); cam.lens = cfg.get("lens", 35); cam.clip_start = 0.01; cam.clip_end = 2000
co = bpy.data.objects.new("cam", cam); sc.collection.objects.link(co); sc.camera = co
tgt = bpy.data.objects.new("tgt", None); sc.collection.objects.link(tgt)
c = co.constraints.new("TRACK_TO"); c.target = tgt; c.track_axis = "TRACK_NEGATIVE_Z"; c.up_axis = "UP_Y"
P = lambda p: Vector(((p[0] - 0.5) * WKM, (p[1] - 0.5) * HKM, p[2] / U))
path = cfg["path"]; look = cfg.get("look") or [[0.5, 0.5, 0.0]]
if len(look) == 1:
    look = look * len(path)
for k, (p, l) in enumerate(zip(path, look)):
    f = 1 + round((N - 1) * k / max(1, len(path) - 1))
    co.location = P(p); co.keyframe_insert("location", frame=f)
    tgt.location = P(l); tgt.keyframe_insert("location", frame=f)

# ---------------------------------------------------------------- render
eng = [e.identifier for e in bpy.types.RenderSettings.bl_rna.properties["engine"].enum_items]
sc.render.engine = "BLENDER_EEVEE" if "BLENDER_EEVEE" in eng else "BLENDER_EEVEE_NEXT"
try:
    sc.eevee.taa_render_samples = int(cfg.get("samples", 24))
except Exception:
    pass
sc.render.resolution_x, sc.render.resolution_y = RW, RH; sc.render.resolution_percentage = 100
vt = [v.name for v in sc.view_settings.bl_rna.properties["view_transform"].enum_items]
sc.view_settings.view_transform = "AgX" if "AgX" in vt else "Filmic"
looks = [v.identifier for v in sc.view_settings.bl_rna.properties["look"].enum_items]
for lk in ("AgX - Medium High Contrast", "Medium High Contrast", "None"):
    if lk in looks:
        sc.view_settings.look = lk; break
sc.view_settings.exposure = cfg.get("exposure", -0.2)
sc.render.image_settings.file_format = "PNG"
os.makedirs(OUT, exist_ok=True)
fr = os.environ.get("TERRAIN_FRAMES")
a, b = (map(int, fr.split(":")) if fr else (1, N))
for f in range(a, min(b, N) + 1):
    sc.frame_set(f)
    sc.render.filepath = os.path.join(OUT, "frame_%04d.png" % f)
    bpy.ops.render.render(write_still=True)
print("rendered frames", a, "to", min(b, N))
