"""Idiom Zoo savanna set (cel-shaded, Blender 5.3 EEVEE), rendered as multiplane layers:
sky / far / mid / ground / front PNGs (2560x1440, transparent except sky) for a 2.5D camera."""
import bpy, math, random, os
OUT = os.environ.get("IZ_OUT", os.path.join(os.path.dirname(os.path.abspath(__file__)), "layers"))
random.seed(7)
sc = bpy.context.scene
for o in list(bpy.data.objects): bpy.data.objects.remove(o, do_unlink=True)
for c in list(bpy.data.collections): bpy.data.collections.remove(c)
cols = {}
for n in ("far", "mid", "ground", "front"):
    c = bpy.data.collections.new(n); sc.collection.children.link(c); cols[n] = c

def toon(name, rgb, steps=(0.0, 0.42, 0.75), shade=(0.62, 0.82, 1.0)):
    """Cel shader: Diffuse -> Shader to RGB -> constant colour ramp (3 bands)."""
    m = bpy.data.materials.new(name); m.use_nodes = True
    nt = m.node_tree; nt.nodes.clear()
    out = nt.nodes.new("ShaderNodeOutputMaterial")
    dif = nt.nodes.new("ShaderNodeBsdfDiffuse"); dif.inputs["Color"].default_value = (1, 1, 1, 1)
    s2r = nt.nodes.new("ShaderNodeShaderToRGB")
    ramp = nt.nodes.new("ShaderNodeValToRGB"); ramp.color_ramp.interpolation = "CONSTANT"
    el = ramp.color_ramp.elements
    while len(el) < len(steps): el.new(0.5)
    for e, p, k in zip(el, steps, shade):
        e.position = p; e.color = (rgb[0] * k, rgb[1] * k, rgb[2] * k, 1)
    em = nt.nodes.new("ShaderNodeEmission"); em.inputs["Strength"].default_value = 1.0
    nt.links.new(dif.outputs[0], s2r.inputs[0]); nt.links.new(s2r.outputs["Color"], ramp.inputs["Fac"])
    nt.links.new(ramp.outputs["Color"], em.inputs["Color"]); nt.links.new(em.outputs[0], out.inputs["Surface"])
    return m

def link(o, col):
    for c in o.users_collection: c.objects.unlink(o)
    cols[col].objects.link(o)

def mesh(prim, loc, scale, mat, col, rot=(0, 0, 0), **kw):
    getattr(bpy.ops.mesh, prim)(location=loc, rotation=rot, **kw); o = bpy.context.active_object
    o.scale = scale; o.data.materials.append(mat); link(o, col); return o

def displace(o, strength, size, seed=0):
    tex = bpy.data.textures.new("n%d" % seed, "CLOUDS"); tex.noise_scale = size; tex.noise_depth = 1
    m = o.modifiers.new("d", "DISPLACE"); m.texture = tex; m.strength = strength
    bpy.context.view_layer.objects.active = o
    return m

SAND = toon("Sand", (0.97, 0.72, 0.38), shade=(0.72, 0.88, 1.0)); SAND2 = toon("Sand2", (0.90, 0.60, 0.32), shade=(0.72, 0.88, 1.0))
HILL = toon("Hill", (0.78, 0.55, 0.47), shade=(0.8, 0.9, 1.0)); HILL2 = toon("Hill2", (0.62, 0.47, 0.52), shade=(0.85, 0.93, 1.0))
LEAF = toon("Leaf", (0.30, 0.58, 0.22), shade=(0.6, 0.82, 1.0)); LEAF_FAR = toon("LeafFar", (0.42, 0.50, 0.38), shade=(0.8, 0.9, 1.0))
BARK = toon("Bark", (0.42, 0.29, 0.20)); ROCK = toon("Rock", (0.66, 0.58, 0.52)); GRASS = toon("Grass", (0.70, 0.66, 0.22), shade=(0.62, 0.84, 1.0))

# ---- ground: big gently rolling sand plain ----
g = mesh("primitive_grid_add", (0, 30, 0), (1, 1, 1), SAND, "ground", x_subdivisions=360, y_subdivisions=200, size=320)
displace(g, 0.6, 6.0, 1)
# a few low dunes in the middle distance (still ground layer)
for i in range(5):
    d = mesh("primitive_uv_sphere_add", (random.uniform(-40, 40), random.uniform(25, 45), -3.2), (random.uniform(9, 15), random.uniform(5, 8), 4.0), SAND2, "ground")
# ---- far hills ----
for i in range(7):
    x = -110 + i * 36 + random.uniform(-8, 8)
    h = mesh("primitive_uv_sphere_add", (x, random.uniform(150, 175), -10), (random.uniform(30, 45), 15, random.uniform(16, 26)), HILL if i % 2 else HILL2, "far")

def acacia(x, y, s, col, leaf):
    # trunk: tilted cylinders forking into two branches, then a flat umbrella canopy
    t = mesh("primitive_cylinder_add", (x, y, 1.6 * s), (0.18 * s, 0.18 * s, 1.6 * s), BARK, col, vertices=10)
    for sgn in (-1, 1):
        mesh("primitive_cylinder_add", (x + sgn * 0.7 * s, y, 3.6 * s), (0.12 * s, 0.12 * s, 0.9 * s), BARK, col,
             rot=(0, sgn * math.radians(35), 0), vertices=8)
    for k in range(6):
        cx = x + random.uniform(-2.2, 2.2) * s; cy = y + random.uniform(-1.0, 1.0) * s
        mesh("primitive_ico_sphere_add", (cx, cy, 4.4 * s + random.uniform(-0.2, 0.3) * s),
             (random.uniform(1.4, 2.0) * s, random.uniform(1.2, 1.7) * s, 0.42 * s), leaf, col, subdivisions=2)

for (x, y, s) in [(-34, 60, 1.6), (26, 72, 1.9), (55, 66, 1.4), (-60, 80, 1.7), (5, 95, 1.5), (-17, 24, 1.15), (19, 30, 1.25)]:
    acacia(x, y, s, "mid", LEAF)
for (x, y, s) in [(-80, 140, 2.2), (70, 135, 2.0), (-10, 150, 1.8)]:
    acacia(x, y, s, "far", LEAF_FAR)
# rocks + dry grass tufts in the mid/ground
for i in range(10):
    r = mesh("primitive_ico_sphere_add", (random.uniform(-30, 30), random.uniform(14, 40), 0.2), (random.uniform(0.6, 1.8),) * 2 + (random.uniform(0.4, 0.9),), ROCK, "ground", subdivisions=1)
def tuft(x, y, s, col):
    for k in range(3):
        mesh("primitive_ico_sphere_add", (x + (k - 1) * 0.55 * s, y + random.uniform(-0.2, 0.2), 0.75 * s),
             (0.55 * s, 0.45 * s, 0.42 * s), GRASS, col, subdivisions=2)
for i in range(14):
    tuft(random.choice([-1, 1]) * random.uniform(7, 30), random.uniform(10, 34), random.uniform(0.7, 1.1), "mid")
# ---- wide-plate extension (3840 px plate, same centre): more hills / trees / dunes out to the sides.
# A separate RNG keeps the original centre composition identical.
rx = random.Random(77)
for i in range(6):
    x = rx.choice([-1, 1]) * rx.uniform(120, 240)
    mesh("primitive_uv_sphere_add", (x, rx.uniform(150, 185), -10), (rx.uniform(34, 48), 15, rx.uniform(16, 26)), HILL if i % 2 else HILL2, "far")
for (x, y, s_) in [(-150, 150, 2.1), (140, 145, 2.3), (-200, 170, 1.9), (200, 165, 2.0)]:
    acacia(x, y, s_, "far", LEAF_FAR)
for (x, y, s_) in [(-62, 50, 1.5), (68, 58, 1.7), (-95, 75, 1.6), (100, 85, 1.5), (-45, 34, 1.2), (44, 38, 1.3)]:
    acacia(x, y, s_, "mid", LEAF)
for i in range(6):
    mesh("primitive_uv_sphere_add", (rx.choice([-1, 1]) * rx.uniform(50, 110), rx.uniform(25, 50), -3.2), (rx.uniform(9, 15), rx.uniform(5, 8), 4.0), SAND2, "ground")
for i in range(8):
    mesh("primitive_ico_sphere_add", (rx.choice([-1, 1]) * rx.uniform(18, 45), rx.uniform(14, 40), 0.2), (rx.uniform(0.6, 1.8),) * 2 + (rx.uniform(0.4, 0.9),), ROCK, "ground", subdivisions=1)
for i in range(10):
    tuft(rx.choice([-1, 1]) * rx.uniform(14, 40), rx.uniform(12, 34), rx.uniform(0.7, 1.1), "mid")
# foreground framing: big rock left + grass tufts right, very close to camera
mesh("primitive_ico_sphere_add", (-5.6, 3.4, -0.3), (2.0, 1.3, 1.25), ROCK, "front", subdivisions=2)
for i in range(5):
    tuft(4.6 + i * 0.5, 3.2 + random.uniform(-0.3, 0.3), 0.9, "front")

# ---- light, world, camera ----
bpy.ops.object.light_add(type="SUN", location=(0, 0, 20)); sun = bpy.context.active_object
sun.data.energy = 3.2; sun.data.color = (1.0, 0.92, 0.80); sun.rotation_euler = (math.radians(58), 0, math.radians(-38))
sun.data.angle = math.radians(4)
w = sc.world or bpy.data.worlds.new("W"); sc.world = w; w.use_nodes = True
nt = w.node_tree; nt.nodes.clear()
out = nt.nodes.new("ShaderNodeOutputWorld"); bg = nt.nodes.new("ShaderNodeBackground")
tc = nt.nodes.new("ShaderNodeTexCoord"); sep = nt.nodes.new("ShaderNodeSeparateXYZ")
ramp = nt.nodes.new("ShaderNodeValToRGB"); e = ramp.color_ramp.elements
e[0].position = 0.0; e[0].color = (1.0, 0.78, 0.52, 1); e[1].position = 0.32; e[1].color = (0.28, 0.58, 0.92, 1)
e2 = e.new(0.10); e2.color = (0.98, 0.86, 0.70, 1)
nt.links.new(tc.outputs["Generated"], sep.inputs[0]); nt.links.new(sep.outputs["Z"], ramp.inputs["Fac"])
nt.links.new(ramp.outputs["Color"], bg.inputs["Color"])
bg.inputs["Strength"].default_value = 1.0; nt.links.new(bg.outputs[0], out.inputs[0])
bpy.ops.object.camera_add(location=(0, -6, 2.3), rotation=(math.radians(86.5), 0, 0)); cam = bpy.context.active_object
cam.data.lens = 26; cam.data.sensor_fit = "VERTICAL"; cam.data.sensor_height = 36 * 1440 / 2560; sc.camera = cam

for eng in ("BLENDER_EEVEE_NEXT", "BLENDER_EEVEE"):
    try: sc.render.engine = eng; break
    except Exception: pass
sc.view_settings.view_transform = "Standard"
try: sc.eevee.taa_render_samples = 16
except Exception: pass
sc.render.resolution_x, sc.render.resolution_y = 3840, 1440
# Freestyle ink lines (navy, matching the characters' outlines)
sc.render.use_freestyle = True; sc.render.line_thickness_mode = "ABSOLUTE"; sc.render.line_thickness = 2.2
ls = bpy.context.view_layer.freestyle_settings.linesets[0] if bpy.context.view_layer.freestyle_settings.linesets else bpy.context.view_layer.freestyle_settings.linesets.new("L")
ls.linestyle.color = (0.11, 0.09, 0.2); ls.select_by_visibility = True
ls.select_silhouette = True; ls.select_border = True; ls.select_crease = False
ls.select_by_collection = True

def only(layer):
    for n, c in cols.items():
        vis = (n == layer)
        for o in c.objects:
            o.hide_render = False
            o.visible_camera = vis          # hidden objects still cast shadows onto this layer
    sc.render.film_transparent = layer != "sky"

for layer in ("sky", "far", "mid", "ground", "front"):
    if layer == "sky":
        for c in cols.values():
            for o in c.objects: o.visible_camera = False
        sc.render.film_transparent = False; sc.render.use_freestyle = False
    else:
        only(layer); sc.render.use_freestyle = layer != "ground"; ls.collection = cols[layer]
    sc.render.filepath = os.path.join(OUT, layer + ".png")
    bpy.ops.render.render(write_still=True)
    print("LAYER", layer, flush=True)
