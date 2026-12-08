"""Idiom Zoo sets (cel-shaded, Blender 5.x EEVEE, headless), rendered once as multiplane layers
sky / far / mid / ground / front (3840x1440 PNG, transparent except sky) for the 2.5D camera in film.py.

    IZ_SET=day|dusk|river|meadow|room|town|harbour|kitchen|tundra|forest  xvfb-run -a blender -b -noaudio -P sets.py

day    = sunny savanna (ostrich, elephant, outro)      dusk  = the same savanna at sunset (bats)
river  = savanna riverbank, water right behind the cast (crocodile)
meadow = green pasture with a wooden fence + round trees (chameleon, bull)
room   = cosy living room: wall + window, shelf, sofa, wooden floor (goldfish)
town   = storybook village green: timber-framed cottages, a church spire, a dry-stone wall (nursery rhymes)
harbour = stone quay by the sea: bollards, crates, fishing boats, a row of tall colourful gabled houses (world sayings)
kitchen = cosy cartoon kitchen: window over the sink, teal cabinets, stove + pot, mint fridge, shelves with jars (kitchen sayings)
tundra = Arctic tundra: snowfield, snowy spruces, white-capped rocks, pointed snow mountains (lemmings)
forest = green woodland: pines + round oaks, ferns, a fallen log, toadstools (bears, sloths, skunks)
Vertical sensor fit: the centre 2560 px keep the approved look-test framing, the extra width is pan room.
"""
import bpy, math, random, os
VAR = os.environ.get("IZ_SET", "day")
OUT = os.environ.get("IZ_OUT", os.path.join(os.path.dirname(os.path.abspath(__file__)), "layers", VAR))
random.seed(7)
sc = bpy.context.scene
for o in list(bpy.data.objects): bpy.data.objects.remove(o, do_unlink=True)
for c in list(bpy.data.collections): bpy.data.collections.remove(c)
cols = {}
for n in ("far", "mid", "ground", "front"):
    c = bpy.data.collections.new(n); sc.collection.children.link(c); cols[n] = c
if VAR in ("town", "harbour"):   # village buildings render WITH the ground layer (correct occlusion on the ground)
    c = bpy.data.collections.new("village"); sc.collection.children.link(c); cols["village"] = c

def toon(name, rgb, steps=(0.0, 0.42, 0.75), shade=(0.62, 0.82, 1.0)):
    """Cel shader: Diffuse -> Shader to RGB -> constant colour ramp (3 bands) -> Emission."""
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
    return m

# ---------------------------------------------------------------- palettes
P = {
    "day":   dict(sand=(0.97, 0.72, 0.38), sand2=(0.90, 0.60, 0.32), hill=(0.78, 0.55, 0.47), hill2=(0.62, 0.47, 0.52),
                  leaf=(0.30, 0.58, 0.22), leaf_far=(0.42, 0.50, 0.38), bark=(0.42, 0.29, 0.20), rock=(0.66, 0.58, 0.52),
                  grass=(0.70, 0.66, 0.22), sky=[(0.0, (1.0, 0.78, 0.52)), (0.10, (0.98, 0.86, 0.70)), (0.32, (0.28, 0.58, 0.92))],
                  sun=(3.2, (1.0, 0.92, 0.80), 58)),
    "dusk":  dict(sand=(0.78, 0.48, 0.36), sand2=(0.66, 0.38, 0.32), hill=(0.48, 0.30, 0.42), hill2=(0.36, 0.25, 0.40),
                  leaf=(0.16, 0.26, 0.22), leaf_far=(0.26, 0.24, 0.32), bark=(0.22, 0.14, 0.14), rock=(0.48, 0.38, 0.44),
                  grass=(0.46, 0.36, 0.22), sky=[(0.0, (1.0, 0.56, 0.30)), (0.08, (0.95, 0.42, 0.38)), (0.20, (0.45, 0.28, 0.52)),
                  (0.45, (0.10, 0.10, 0.28))], sun=(2.2, (1.0, 0.62, 0.42), 80)),
    "meadow": dict(sand=(0.50, 0.78, 0.30), sand2=(0.42, 0.70, 0.26), hill=(0.36, 0.62, 0.36), hill2=(0.48, 0.66, 0.50),
                   leaf=(0.22, 0.55, 0.22), leaf_far=(0.36, 0.56, 0.40), bark=(0.42, 0.29, 0.20), rock=(0.66, 0.64, 0.60),
                   grass=(0.40, 0.68, 0.22), sky=[(0.0, (0.86, 0.94, 0.98)), (0.12, (0.70, 0.86, 0.98)), (0.34, (0.30, 0.60, 0.94))],
                   sun=(3.2, (1.0, 0.96, 0.88), 55)),
}
P["river"] = dict(P["day"])
P["town"] = dict(P["meadow"], sand=(0.46, 0.73, 0.28), sand2=(0.40, 0.66, 0.25), hill=(0.40, 0.64, 0.42), hill2=(0.52, 0.68, 0.54),
                 sky=[(0.0, (0.95, 0.93, 0.88)), (0.12, (0.74, 0.88, 0.98)), (0.34, (0.34, 0.62, 0.94))])
P["harbour"] = dict(P["town"], sand=(0.78, 0.74, 0.68), sand2=(0.70, 0.66, 0.60), rock=(0.62, 0.60, 0.58),
                    sky=[(0.0, (0.96, 0.94, 0.90)), (0.10, (0.78, 0.90, 0.98)), (0.34, (0.36, 0.64, 0.95))])
P["tundra"] = dict(sand=(0.95, 0.97, 1.0), sand2=(0.84, 0.90, 0.98), hill=(0.78, 0.85, 0.96), hill2=(0.66, 0.76, 0.92),
                 leaf=(0.16, 0.40, 0.36), leaf_far=(0.44, 0.58, 0.66), bark=(0.36, 0.26, 0.22), rock=(0.56, 0.60, 0.68),
                 grass=(0.74, 0.70, 0.50), sky=[(0.0, (0.96, 0.97, 1.0)), (0.12, (0.80, 0.90, 0.99)), (0.34, (0.44, 0.68, 0.95))],
                 sun=(3.0, (1.0, 0.97, 0.92), 42))
P["forest"] = dict(P["meadow"], sand=(0.40, 0.62, 0.26), sand2=(0.52, 0.40, 0.26), hill=(0.30, 0.52, 0.34), hill2=(0.40, 0.58, 0.44),
                   leaf=(0.18, 0.48, 0.22), leaf_far=(0.30, 0.48, 0.38), bark=(0.40, 0.27, 0.18), rock=(0.58, 0.58, 0.54),
                   grass=(0.30, 0.58, 0.22), sky=[(0.0, (0.90, 0.96, 0.92)), (0.12, (0.72, 0.88, 0.94)), (0.34, (0.34, 0.62, 0.90))])
pal = P.get(VAR, P["day"])

def world_sky(stops):
    w = sc.world or bpy.data.worlds.new("W"); sc.world = w; w.use_nodes = True
    nt = w.node_tree; nt.nodes.clear()
    out = nt.nodes.new("ShaderNodeOutputWorld"); bg = nt.nodes.new("ShaderNodeBackground")
    tc = nt.nodes.new("ShaderNodeTexCoord"); sep = nt.nodes.new("ShaderNodeSeparateXYZ")
    ramp = nt.nodes.new("ShaderNodeValToRGB"); e = ramp.color_ramp.elements
    while len(e) < len(stops): e.new(0.5)
    for el, (p, col) in zip(e, stops): el.position = p; el.color = col + (1,)
    nt.links.new(tc.outputs["Generated"], sep.inputs[0]); nt.links.new(sep.outputs["Z"], ramp.inputs["Fac"])
    nt.links.new(ramp.outputs["Color"], bg.inputs["Color"])
    bg.inputs["Strength"].default_value = 1.0; nt.links.new(bg.outputs[0], out.inputs[0])

def sun(energy, col, elev):
    bpy.ops.object.light_add(type="SUN", location=(0, 0, 20)); s = bpy.context.active_object
    s.data.energy = energy; s.data.color = col; s.rotation_euler = (math.radians(elev), 0, math.radians(-38))
    s.data.angle = math.radians(4)

# ---------------------------------------------------------------- outdoor sets
def outdoor():
    SAND = toon("Sand", pal["sand"], shade=(0.72, 0.88, 1.0)); SAND2 = toon("Sand2", pal["sand2"], shade=(0.72, 0.88, 1.0))
    HILL = toon("Hill", pal["hill"], shade=(0.8, 0.9, 1.0)); HILL2 = toon("Hill2", pal["hill2"], shade=(0.85, 0.93, 1.0))
    LEAF = toon("Leaf", pal["leaf"], shade=(0.6, 0.82, 1.0)); LEAF_FAR = toon("LeafFar", pal["leaf_far"], shade=(0.8, 0.9, 1.0))
    BARK = toon("Bark", pal["bark"]); ROCK = toon("Rock", pal["rock"]); GRASS = toon("Grass", pal["grass"], shade=(0.62, 0.84, 1.0))
    round_trees = VAR in ("meadow", "town", "forest")
    HB = VAR == "harbour"
    g = mesh("primitive_grid_add", (0, 30, 0), (1, 1, 1), SAND, "ground", x_subdivisions=360, y_subdivisions=200, size=320)
    displace(g, 0.12 if HB else 0.6, 6.0, 1)
    for i in range(0 if HB else 5):
        mesh("primitive_uv_sphere_add", (random.uniform(-40, 40), random.uniform(25, 45), -3.2),
             (random.uniform(9, 15), random.uniform(5, 8), 4.0), SAND2, "ground")
    for i in range(7):
        x = -110 + i * 36 + random.uniform(-8, 8)
        mesh("primitive_uv_sphere_add", (x, random.uniform(150, 175), -10),
             (random.uniform(30, 45), 15, random.uniform(16, 26)), HILL if i % 2 else HILL2, "far")

    SNOWY = VAR == "tundra"; WOODS = VAR == "forest"
    if SNOWY or WOODS:
        PINE = toon("Pine", pal["leaf"], shade=(0.62, 0.84, 1.0)); PINE_FAR = toon("PineFar", pal["leaf_far"], shade=(0.8, 0.9, 1.0))
        CAP = toon("SnowCap", (0.97, 0.98, 1.0), shade=(0.80, 0.92, 1.0))
    rp = random.Random(31)                          # own RNG: snow/forest extras never shift the other sets

    def pine(x, y, s, col, far=False):
        mesh("primitive_cylinder_add", (x, y, 0.9 * s), (0.16 * s, 0.16 * s, 0.9 * s), BARK, col, vertices=8)
        for k, (z, r, h) in enumerate(((1.8, 1.9, 1.9), (3.1, 1.5, 1.7), (4.3, 1.05, 1.5), (5.3, 0.62, 1.2))):
            mesh("primitive_cone_add", (x, y, (z + h / 2) * s), (r * s, r * s, h / 2 * s), PINE_FAR if far else PINE, col, vertices=12)
            if SNOWY:                                   # a white cap on each tier
                mesh("primitive_cone_add", (x, y, (z + h * 0.72) * s), (r * 0.62 * s, r * 0.62 * s, h * 0.30 * s), CAP, col, vertices=12)

    def tree(x, y, s, col, leaf):
        if SNOWY or (WOODS and rp.random() < 0.5):
            pine(x, y, s * 1.15, col, far=col == "far"); return
        mesh("primitive_cylinder_add", (x, y, 1.6 * s), (0.18 * s, 0.18 * s, 1.6 * s), BARK, col, vertices=10)
        if round_trees:          # rounded deciduous crown
            for k in range(5):
                mesh("primitive_ico_sphere_add", (x + random.uniform(-1.2, 1.2) * s, y + random.uniform(-0.6, 0.6) * s,
                     4.2 * s + random.uniform(-0.4, 0.6) * s), (random.uniform(1.3, 1.8) * s,) * 2 + (random.uniform(1.2, 1.6) * s,),
                     leaf, col, subdivisions=2)
            return
        for sgn in (-1, 1):
            mesh("primitive_cylinder_add", (x + sgn * 0.7 * s, y, 3.6 * s), (0.12 * s, 0.12 * s, 0.9 * s), BARK, col,
                 rot=(0, sgn * math.radians(35), 0), vertices=8)
        for k in range(6):
            mesh("primitive_ico_sphere_add", (x + random.uniform(-2.2, 2.2) * s, y + random.uniform(-1.0, 1.0) * s,
                 4.4 * s + random.uniform(-0.2, 0.3) * s), (random.uniform(1.4, 2.0) * s, random.uniform(1.2, 1.7) * s, 0.42 * s),
                 leaf, col, subdivisions=2)

    for (x, y, s) in [(-34, 60, 1.6), (26, 72, 1.9), (55, 66, 1.4), (-60, 80, 1.7), (5, 95, 1.5), (-17, 24, 1.15), (19, 30, 1.25)]:
        if (VAR == "town" and y < 40) or HB: continue
        tree(x, y, s, "mid", LEAF)
    for (x, y, s) in [(-80, 140, 2.2), (70, 135, 2.0), (-10, 150, 1.8)]:
        tree(x, y, s, "far", LEAF_FAR)
    for i in range(10):
        loc = (random.uniform(-30, 30), random.uniform(14, 40), 0.2); sz = (random.uniform(0.6, 1.8),) * 2 + (random.uniform(0.4, 0.9),)
        if not HB: mesh("primitive_ico_sphere_add", loc, sz, ROCK, "ground", subdivisions=1)

    def tuft(x, y, s, col):
        for k in range(3):
            mesh("primitive_ico_sphere_add", (x + (k - 1) * 0.55 * s, y + random.uniform(-0.2, 0.2), 0.75 * s),
                 (0.55 * s, 0.45 * s, 0.42 * s), GRASS, col, subdivisions=2)
    for i in range(14):
        tx, ty, ts = random.choice([-1, 1]) * random.uniform(7, 30), random.uniform(10, 34), random.uniform(0.7, 1.1)
        if not HB: tuft(tx, ty, ts, "mid")
    rx = random.Random(77)                       # wide-plate extension, separate RNG keeps the centre identical
    for i in range(6):
        mesh("primitive_uv_sphere_add", (rx.choice([-1, 1]) * rx.uniform(120, 240), rx.uniform(150, 185), -10),
             (rx.uniform(34, 48), 15, rx.uniform(16, 26)), HILL if i % 2 else HILL2, "far")
    for (x, y, s_) in [(-150, 150, 2.1), (140, 145, 2.3), (-200, 170, 1.9), (200, 165, 2.0)]:
        tree(x, y, s_, "far", LEAF_FAR)
    for (x, y, s_) in [(-62, 50, 1.5), (68, 58, 1.7), (-95, 75, 1.6), (100, 85, 1.5), (-45, 34, 1.2), (44, 38, 1.3)]:
        if (VAR == "town" and y < 40) or HB: continue
        tree(x, y, s_, "mid", LEAF)
    for i in range(6):
        loc = (rx.choice([-1, 1]) * rx.uniform(50, 110), rx.uniform(25, 50), -3.2); sz = (rx.uniform(9, 15), rx.uniform(5, 8), 4.0)
        if not HB: mesh("primitive_uv_sphere_add", loc, sz, SAND2, "ground")
    for i in range(8):
        loc = (rx.choice([-1, 1]) * rx.uniform(18, 45), rx.uniform(14, 40), 0.2); sz = (rx.uniform(0.6, 1.8),) * 2 + (rx.uniform(0.4, 0.9),)
        if not HB: mesh("primitive_ico_sphere_add", loc, sz, ROCK, "ground", subdivisions=1)
    for i in range(10):
        tx, ty, ts = rx.choice([-1, 1]) * rx.uniform(14, 40), rx.uniform(12, 34), rx.uniform(0.7, 1.1)
        if not HB: tuft(tx, ty, ts, "mid")
    # foreground framing rock (left)
    mesh("primitive_ico_sphere_add", (-5.6, 3.4, -0.3), (2.0, 1.3, 1.25), ROCK, "front", subdivisions=2)

    if VAR == "river":       # a calm river right behind the cast (screen y ~720-865), far bank with reeds
        WATER = toon("Water", (0.24, 0.62, 0.78), shade=(0.85, 0.95, 1.05))
        mesh("primitive_plane_add", (0, 4.2, 0.40), (220, 2.6, 1), WATER, "ground")
        BANK = toon("Bank", (0.80, 0.58, 0.34), shade=(0.72, 0.88, 1.0))
        mesh("primitive_cube_add", (0, 7.2, 0.0), (220, 0.5, 0.18), BANK, "ground")
        for i in range(26):
            x = -40 + i * 3.1 + random.uniform(-0.8, 0.8)
            mesh("primitive_cone_add", (x, 7.6 + random.uniform(0, 0.6), 0.6), (0.18, 0.18, 0.9), GRASS, "mid", vertices=6)
    if VAR == "meadow":      # wooden fence across the middle distance
        WOOD = toon("Wood", (0.62, 0.44, 0.28))
        for i in range(-14, 15):
            mesh("primitive_cube_add", (i * 2.4, 16, 0.55), (0.09, 0.09, 0.6), WOOD, "mid")
        for z in (0.45, 0.9):
            mesh("primitive_cube_add", (0, 16, z), (34, 0.05, 0.07), WOOD, "mid")
    if VAR == "tundra":      # pointed snow mountains behind the hills, snow caps on the rocks, a frozen pond
        for i in range(9):
            x = -230 + i * 58 + rp.uniform(-14, 14); h = rp.uniform(40, 62); r = rp.uniform(30, 44)
            mesh("primitive_cone_add", (x, rp.uniform(190, 215), h / 2 - 8), (r, r * 0.7, h / 2), HILL2 if i % 2 else HILL, "far", vertices=7)
            mesh("primitive_cone_add", (x, rp.uniform(186, 190) - 2, h - 8 - h * 0.17), (r * 0.36, r * 0.36 * 0.7, h * 0.17), CAP, "far", vertices=7)
        for o in list(cols["ground"].objects) + list(cols["front"].objects):
            if o.data.materials and o.data.materials[0].name.startswith("Rock"):
                mesh("primitive_ico_sphere_add", (o.location.x, o.location.y, o.location.z + o.scale.z * 0.55),
                     (o.scale.x * 0.85, o.scale.y * 0.85, o.scale.z * 0.45), CAP, o.users_collection[0].name, subdivisions=2)
        ICE = toon("Ice", (0.72, 0.86, 0.96), shade=(0.90, 0.98, 1.05))
        mesh("primitive_cylinder_add", (-26, 34, 0.25), (9, 3.2, 0.05), ICE, "ground", vertices=32)
    if VAR == "forest":      # a fallen log, ferns, toadstools, a few extra pines close behind the cast
        LOG = toon("Log", (0.50, 0.34, 0.22)); CUT = toon("Cut", (0.86, 0.70, 0.46))
        mesh("primitive_cylinder_add", (13, 12, 0.55), (0.55, 0.55, 3.2), LOG, "mid", rot=(0, math.radians(90), math.radians(12)), vertices=16)
        mesh("primitive_cylinder_add", (16.2, 12.68, 0.55), (0.5, 0.5, 0.04), CUT, "mid", rot=(0, math.radians(90), math.radians(12)), vertices=16)
        RED_ = toon("Toad", (0.90, 0.22, 0.18)); STEM = toon("Stem", (0.96, 0.92, 0.84))
        for (x, y, sz) in ((-11, 9, 0.5), (-10.2, 9.6, 0.35), (9.5, 10.5, 0.42), (21, 14, 0.5), (-19, 12, 0.45)):
            mesh("primitive_cylinder_add", (x, y, 0.35 * sz / 0.5), (0.12 * sz / 0.5, 0.12 * sz / 0.5, 0.35 * sz / 0.5), STEM, "mid", vertices=10)
            mesh("primitive_uv_sphere_add", (x, y, 0.72 * sz / 0.5), (sz, sz, sz * 0.55), RED_, "mid", segments=16, ring_count=8)
        FERN = toon("Fern", (0.26, 0.56, 0.24), shade=(0.6, 0.84, 1.0))
        for i in range(16):
            x = rp.choice([-1, 1]) * rp.uniform(8, 36); y = rp.uniform(9, 30)
            for k in range(5):
                a_ = math.radians(-60 + 30 * k)
                mesh("primitive_cone_add", (x + 0.7 * math.sin(a_), y, 0.5), (0.22, 0.22, 0.9), FERN, "mid",
                     rot=(0, a_, 0), vertices=4)
        for (x, y, s_) in ((-30, 26, 1.3), (32, 28, 1.4), (-48, 40, 1.5), (52, 44, 1.4)):
            pine(x, y, s_ * 1.15, "mid")
        for i in range(26):                         # the wood itself: trees at every depth behind the cast
            x = -78 + i * 6.2 + rp.uniform(-2.0, 2.0); y = rp.uniform(42, 78); s_ = rp.uniform(1.2, 1.9)
            tree(x, y, s_, "mid", LEAF)
        for i in range(60):                         # a dense dark tree line on the far hills
            x = -260 + i * 8.8 + rp.uniform(-3, 3)
            pine(x, rp.uniform(118, 136), rp.uniform(2.0, 2.8), "far", far=True)
    if VAR == "town":        # storybook village: timber-framed cottages, a church with a spire, a low stone wall
        PL = [toon("Pl%d" % i, c_, shade=(0.80, 0.92, 1.0)) for i, c_ in
              enumerate([(0.98, 0.94, 0.84), (0.99, 0.86, 0.68), (0.93, 0.90, 0.82), (0.97, 0.80, 0.74)])]
        BEAM = toon("Beam", (0.38, 0.25, 0.17)); STONE = toon("Stone", (0.76, 0.74, 0.70), shade=(0.78, 0.92, 1.0))
        RF = [toon("Rf%d" % i, c_, shade=(0.66, 0.86, 1.0)) for i, c_ in
              enumerate([(0.80, 0.34, 0.24), (0.58, 0.38, 0.30), (0.42, 0.46, 0.58), (0.86, 0.56, 0.26)])]
        GLASS = toon("Glass", (0.99, 0.88, 0.50), shade=(1.0, 1.0, 1.0)); DOOR = toon("Door", (0.30, 0.50, 0.64))
        rt = random.Random(5)

        def roof(x, y, z0, w, d, h, mat, wall=None):
            """Pitched roof along x: two sloped slabs (eaves overhang) over a triangular gable wall in the wall colour."""
            if wall is not None:
                # Blender's 3-vertex cylinder starts at local +Y: rot (90, 0, 90) maps x->y, y->z (apex up), z->x (ridge)
                mesh("primitive_cylinder_add", (x, y, z0 + h / 3), (d / 1.732, h / 1.5, w / 2), wall, "village",
                     rot=(math.radians(90), 0, math.radians(90)), vertices=3)
            run = d / 2 * 1.16; L = math.hypot(run, h * 1.04); a = math.atan2(h * 1.04, run)
            for sgn in (-1, 1):
                mesh("primitive_cube_add", (x, y + sgn * run / 2, z0 + h * 1.04 / 2 - 0.05), (w / 2 * 1.07, L / 2, 0.09), mat, "village",
                     rot=(-sgn * a, 0, 0))

        def cottage(x, y, w, d, hb, k):
            mesh("primitive_cube_add", (x, y, hb / 2), (w / 2, d / 2, hb / 2), PL[k % 4], "village")
            roof(x, y, hb, w, d, 0.55 * d + 0.4, RF[k % 4], wall=PL[k % 4])
            fy = y - d / 2 - 0.04
            for bx in (-w / 2 + 0.12, w / 2 - 0.12) + ((0.0,) if w > 4.2 else ()):
                mesh("primitive_cube_add", (x + bx, fy, hb / 2), (0.12, 0.05, hb / 2), BEAM, "village")
            mesh("primitive_cube_add", (x, fy, hb * 0.52), (w / 2, 0.05, 0.10), BEAM, "village")
            mesh("primitive_cube_add", (x, fy, hb - 0.08), (w / 2, 0.05, 0.10), BEAM, "village")
            for sgn in (-1, 1):            # braces
                mesh("primitive_cube_add", (x + sgn * w * 0.30, fy - 0.01, hb * 0.76), (0.09, 0.04, hb * 0.27), BEAM, "village",
                     rot=(0, sgn * math.radians(38), 0))
            mesh("primitive_cube_add", (x - w * 0.22, fy - 0.05, hb * 0.24), (0.42, 0.05, hb * 0.24), DOOR, "village")
            for (wx, wz) in ((w * 0.20, hb * 0.27), (-w * 0.26, hb * 0.76), (w * 0.12, hb * 0.76)):
                mesh("primitive_cube_add", (x + wx, fy - 0.05, wz), (0.36, 0.05, 0.32), GLASS, "village")
                mesh("primitive_cube_add", (x + wx, fy - 0.08, wz), (0.40, 0.03, 0.04), BEAM, "village")
            if rt.random() < 0.8:          # chimney
                mesh("primitive_cube_add", (x + w * rt.uniform(0.15, 0.32) * rt.choice([-1, 1]), y + d * 0.15, hb + 0.55 * d + 0.3),
                     (0.32, 0.32, 0.9), STONE, "village")

        k = 0
        for (x, y, w, d, hb) in [(-24, 29, 5.2, 4.2, 3.4), (-18, 32, 4.4, 4.0, 4.0), (-11.5, 30, 5.0, 4.4, 3.2),
                                 (12.5, 31, 4.8, 4.2, 3.6), (18.5, 33, 5.4, 4.4, 3.0), (25, 30, 4.6, 4.0, 3.8),
                                 (-36, 38, 5.6, 4.4, 3.6), (36, 40, 5.6, 4.6, 3.4), (-48, 46, 5.0, 4.2, 3.2), (48, 48, 5.2, 4.4, 3.6)]:
            cottage(x, y, w, d, hb, k); k += 1
        # the church: nave + square tower + spire, just right of centre behind the cottages
        cx, cy = 4, 52
        mesh("primitive_cube_add", (cx - 6, cy + 2, 3.0), (6.0, 3.0, 3.0), STONE, "village")
        roof(cx - 6, cy + 2, 6.0, 12.0, 6.0, 3.0, RF[2], wall=STONE)
        for wx in (-10.0, -7.4, -4.8, -2.2):
            mesh("primitive_cube_add", (cx + wx, cy - 1.05, 3.4), (0.45, 0.06, 1.0), GLASS, "village")
        mesh("primitive_cube_add", (cx + 1.2, cy - 2.25, 1.1), (0.75, 0.06, 1.1), DOOR, "village")
        mesh("primitive_cube_add", (cx + 1.2, cy, 6.5), (2.2, 2.2, 6.5), STONE, "village")
        for zz in (9.0, 11.4):
            mesh("primitive_cube_add", (cx + 1.2, cy - 2.25, zz), (0.5, 0.05, 0.7), BEAM, "village")
        mesh("primitive_cone_add", (cx + 1.2, cy, 13.0 + 3.6), (3.0, 3.0, 3.6), RF[2], "village", vertices=4,
             rot=(0, 0, math.radians(45)))
        mesh("primitive_cylinder_add", (cx + 1.2, cy - 2.3, 7.4), (1.0, 1.0, 0.05), PL[0], "village", vertices=24,
             rot=(math.radians(90), 0, 0))     # clock face
        # a low dry-stone wall across the middle distance
        for i in range(-20, 21):
            mesh("primitive_cube_add", (i * 1.6, 13 + 0.15 * math.sin(i), 0.35), (0.78, 0.35, 0.35 + 0.05 * (i % 3)), STONE, "village")
    if HB:                   # a stone quay in front, the sea behind the cast, fishing boats, tall colourful houses across the water
        WATER = toon("Sea", (0.20, 0.56, 0.74), shade=(0.82, 0.94, 1.05))
        mesh("primitive_plane_add", (0, 60, 0.28), (260, 55.6, 1), WATER, "ground")
        EDGE = toon("Edge", (0.62, 0.60, 0.57), shade=(0.72, 0.88, 1.0))
        for i in range(-30, 31):                      # dressed stone blocks along the quay edge
            mesh("primitive_cube_add", (i * 1.5, 4.65, 0.22), (0.72, 0.32, 0.30 + 0.03 * (i % 3)), EDGE, "ground")
        IRON = toon("Iron", (0.22, 0.24, 0.28))
        for x in (-16, -8.5, 8.5, 16, 24):              # bollards
            mesh("primitive_cylinder_add", (x, 4.4, 0.75), (0.28, 0.28, 0.45), IRON, "village", vertices=16)
            mesh("primitive_uv_sphere_add", (x, 4.4, 1.2), (0.36, 0.36, 0.2), IRON, "village")
        WOOD = toon("Crate", (0.66, 0.48, 0.30)); ROPE = toon("Rope", (0.86, 0.76, 0.52))
        for (x, y, k) in ((-11.5, 3.2, 1.0), (-10.4, 3.4, 0.8), (-11.0, 3.3, 0.7), (11.8, 3.3, 0.9)):
            mesh("primitive_cube_add", (x, y, 0.45 * k + (0.9 if k == 0.7 else 0)), (0.45 * k,) * 3, WOOD, "village",
                 rot=(0, 0, math.radians(8 * k)))
        mesh("primitive_torus_add", (13.2, 3.4, 0.18), (0.7, 0.7, 0.9), ROPE, "village", major_radius=0.6, minor_radius=0.14)
        HULL = [toon("Hull%d" % i, c_, shade=(0.72, 0.90, 1.0)) for i, c_ in
                enumerate([(0.86, 0.26, 0.22), (0.20, 0.42, 0.70), (0.98, 0.84, 0.36), (0.30, 0.62, 0.44)])]
        WHITE = toon("White", (0.97, 0.96, 0.93)); MAST = toon("Mast", (0.50, 0.36, 0.24)); GL = toon("GlassH", (0.30, 0.36, 0.46))
        rb = random.Random(11)
        for k, (x, y) in enumerate([(-22, 14), (-6, 20), (9, 15), (24, 22), (-34, 26), (36, 17)]):
            L_ = rb.uniform(3.2, 4.4)
            hull = mesh("primitive_cube_add", (x, y, 0.95), (L_, 1.15, 0.62), HULL[k % 4], "village")
            for v in hull.data.vertices:              # side profile of a fishing boat: narrow keel, raked bow, raised sheer
                if v.co.z < 0: v.co.x *= 0.74; v.co.y *= 0.55
                else:
                    if v.co.x > 0: v.co.x *= 1.16; v.co.z *= 1.22
            mesh("primitive_cube_add", (x + L_ * 0.04, y, 1.52), (L_ * 1.08, 1.18, 0.07), WHITE, "village")   # gunwale stripe
            mesh("primitive_cube_add", (x, y, 1.62), (L_ * 0.9, 0.95, 0.06), WHITE, "village")        # deck
            mesh("primitive_cube_add", (x - L_ * 0.25, y, 2.15), (0.85, 0.65, 0.55), WHITE, "village")  # wheelhouse
            mesh("primitive_cube_add", (x - L_ * 0.25, y - 0.66, 2.25), (0.55, 0.03, 0.22), GL, "village")  # its window
            mesh("primitive_cylinder_add", (x + L_ * 0.25, y, 3.4), (0.07, 0.07, 1.9), MAST, "village", vertices=8)
        PL = [toon("Hp%d" % i, c_, shade=(0.80, 0.92, 1.0)) for i, c_ in
              enumerate([(0.93, 0.36, 0.30), (0.98, 0.80, 0.34), (0.34, 0.58, 0.82), (0.40, 0.72, 0.52), (0.98, 0.62, 0.36),
                         (0.92, 0.56, 0.66), (0.96, 0.92, 0.84)])]
        RFH = toon("RfH", (0.30, 0.26, 0.28), shade=(0.66, 0.86, 1.0))
        TRIMH = toon("TrimH", (0.98, 0.97, 0.94)); QUAY = toon("Quay2", (0.66, 0.62, 0.56))
        mesh("primitive_cube_add", (0, 44.5, 0.3), (120, 3.0, 0.45), QUAY, "village")             # the far quay
        x = -62.0; k = 0; rh = random.Random(21)
        while x < 62:
            w = rh.uniform(3.4, 4.6); d = 5.0; hb = rh.uniform(6.5, 9.5); y = 49 + rh.uniform(-0.4, 0.4)
            mat = PL[(k * 3) % 7]
            mesh("primitive_cube_add", (x + w / 2, y, hb / 2), (w / 2 - 0.03, d / 2, hb / 2), mat, "village")
            h = 0.9 * w                                       # gable facing the water: triangular prism, ridge along y
            mesh("primitive_cylinder_add", (x + w / 2, y, hb + h / 3), (w / 1.732 * 1.0, h / 1.5, d / 2), mat, "village",
                 rot=(math.radians(90), 0, 0), vertices=3)
            run = w / 2 * 1.10; Lr = math.hypot(run, h * 1.02); a = math.atan2(h * 1.02, run)
            for sgn in (-1, 1):
                mesh("primitive_cube_add", (x + w / 2 + sgn * run / 2, y + 0.06, hb + h * 1.02 / 2 - 0.05), (Lr / 2, d / 2 * 1.04, 0.10),
                     RFH, "village", rot=(0, sgn * a, 0))
            fy = y - d / 2 - 0.05
            for row in range(int((hb - 1.4) // 1.9)):
                for col in (-1, 1) if w > 3.8 else (0,):
                    wx = x + w / 2 + col * w * 0.22; wz = 1.9 + row * 1.9
                    mesh("primitive_cube_add", (wx, fy, wz), (0.42, 0.05, 0.55), GL, "village")
                    mesh("primitive_cube_add", (wx, fy - 0.03, wz - 0.6), (0.5, 0.05, 0.07), TRIMH, "village")
            mesh("primitive_cube_add", (x + w / 2, fy, hb + h * 0.32), (0.32, 0.05, 0.42), GL, "village")   # attic window
            x += w + rh.uniform(0.0, 0.25); k += 1
    world_sky(pal["sky"]); sun(*pal["sun"])

# ---------------------------------------------------------------- living room
def room():
    WALL = toon("Wall", (0.96, 0.78, 0.55), shade=(0.82, 0.92, 1.0)); TRIM = toon("Trim", (0.96, 0.95, 0.92))
    FLOOR = toon("Floor", (0.80, 0.56, 0.36), shade=(0.75, 0.9, 1.0)); RUG = toon("Rug", (0.36, 0.62, 0.70))
    SOFA = toon("Sofa", (0.88, 0.42, 0.36), shade=(0.7, 0.88, 1.0)); WOOD = toon("Wood", (0.58, 0.38, 0.24))
    PLANT = toon("Plant", (0.28, 0.62, 0.30), shade=(0.6, 0.82, 1.0)); POT = toon("Pot", (0.86, 0.52, 0.30))
    BOOK = [toon("B%d" % i, c) for i, c in enumerate([(0.85, 0.30, 0.30), (0.30, 0.55, 0.85), (0.95, 0.78, 0.25), (0.40, 0.70, 0.45)])]
    mesh("primitive_plane_add", (0, 6, 0), (40, 12, 1), FLOOR, "ground")
    mesh("primitive_plane_add", (0, 4.6, 0.01), (6.5, 1.6, 1), RUG, "ground")
    # back wall built around two window openings, so the sky layer shows through the glass
    mesh("primitive_cube_add", (0, 9, 1.1), (40, 0.2, 1.1), WALL, "far")              # below the windows
    mesh("primitive_cube_add", (0, 9, 8.3), (40, 0.2, 3.7), WALL, "far")              # above
    for (xa, xb) in ((-40, -9.9), (-5.1, 5.1), (9.9, 40)):                              # between
        mesh("primitive_cube_add", ((xa + xb) / 2, 9, 3.4), ((xb - xa) / 2, 0.2, 1.2), WALL, "far")
    wall = None
    for x0 in (-7.5, 7.5):
        mesh("primitive_cube_add", (x0, 8.75, 4.6), (2.4, 0.08, 0.1), TRIM, "far")
        mesh("primitive_cube_add", (x0, 8.75, 2.2), (2.4, 0.08, 0.1), TRIM, "far")
        for dx in (-2.4, 0, 2.4):
            mesh("primitive_cube_add", (x0 + dx, 8.75, 3.4), (0.08, 0.08, 1.3), TRIM, "far")
    mesh("primitive_cube_add", (0, 8.8, 0.25), (40, 0.06, 0.25), TRIM, "far")          # skirting board
    # shelf with books + sofa + side table
    mesh("primitive_cube_add", (0, 8.6, 5.0), (2.6, 0.3, 0.06), WOOD, "far")
    for i in range(8):
        mesh("primitive_cube_add", (-2.2 + i * 0.5, 8.6, 5.42), (0.18, 0.22, 0.36 + 0.06 * (i % 3)), BOOK[i % 4], "far")
    ART = toon("Art", (0.35, 0.65, 0.85)); ART2 = toon("Art2", (0.95, 0.62, 0.30))
    for (x0, m_) in ((-15, ART), (15, ART2)):
        mesh("primitive_cube_add", (x0, 8.75, 4.0), (1.6, 0.06, 1.2), WOOD, "far")
        mesh("primitive_cube_add", (x0, 8.7, 4.0), (1.35, 0.06, 0.95), m_, "far")
    mesh("primitive_cube_add", (0, 7.4, 0.9), (4.4, 1.0, 0.5), SOFA, "mid")
    mesh("primitive_cube_add", (0, 8.2, 1.8), (4.4, 0.35, 1.0), SOFA, "mid")
    for sgn in (-1, 1):
        mesh("primitive_cube_add", (sgn * 4.5, 7.4, 1.3), (0.4, 1.0, 0.85), SOFA, "mid")
    for sgn in (-1, 1):
        mesh("primitive_cylinder_add", (sgn * 10.6, 7.8, 0.9), (0.7, 0.7, 0.9), POT, "mid", vertices=16)
        for k in range(5):
            mesh("primitive_ico_sphere_add", (sgn * 10.6 + random.uniform(-0.8, 0.8), 7.8, 2.4 + random.uniform(0, 1.6)),
                 (0.8, 0.6, 0.9), PLANT, "mid", subdivisions=2)
    world_sky([(0.0, (0.80, 0.92, 1.0)), (0.3, (0.45, 0.72, 0.98))]); sun(2.6, (1.0, 0.95, 0.85), 50)
    # a soft interior fill so walls aren't black on the shadow side
    bpy.ops.object.light_add(type="AREA", location=(0, -4, 6)); a = bpy.context.active_object
    a.data.energy = 900; a.data.size = 12; a.rotation_euler = (math.radians(60), 0, 0)
    return wall

# ---------------------------------------------------------------- kitchen
def kitchen():
    """A cosy cartoon kitchen: butter-yellow wall, a window over the sink, teal cabinets with a wooden worktop, a cream
    stove with a copper pot under a hood, a mint fridge, open shelves with jars (one honey), a rail of copper pans, a wall
    clock, pendant lamps and a red-and-cream chequered floor. Counter top kept below the cast's eye line."""
    WALL = toon("KWall", (0.98, 0.88, 0.62), shade=(0.84, 0.93, 1.0)); TILE = toon("KTile", (0.97, 0.97, 0.95), shade=(0.86, 0.95, 1.0))
    GROUT = toon("KGrout", (0.74, 0.80, 0.84)); TRIM = toon("KTrim", (0.97, 0.96, 0.92))
    CAB = toon("KCab", (0.30, 0.58, 0.68), shade=(0.70, 0.88, 1.0)); DOOR = toon("KDoor", (0.38, 0.67, 0.77), shade=(0.72, 0.90, 1.0))
    TOP = toon("KTop", (0.82, 0.60, 0.38), shade=(0.74, 0.90, 1.0)); BRASS = toon("KBrass", (0.96, 0.76, 0.30))
    FL1 = toon("KFl1", (0.96, 0.91, 0.80), shade=(0.80, 0.93, 1.0)); FL2 = toon("KFl2", (0.80, 0.36, 0.30), shade=(0.80, 0.93, 1.0))
    FRIDGE = toon("KFridge", (0.62, 0.86, 0.78), shade=(0.72, 0.90, 1.0)); CHROME = toon("KChrome", (0.84, 0.86, 0.90))
    STOVE = toon("KStove", (0.96, 0.93, 0.86), shade=(0.76, 0.90, 1.0)); DARK = toon("KDark", (0.18, 0.18, 0.22))
    COPPER = toon("KCopper", (0.88, 0.50, 0.28), shade=(0.66, 0.86, 1.0)); POTR = toon("KPot", (0.86, 0.26, 0.22), shade=(0.66, 0.86, 1.0))
    WOOD = toon("KWood", (0.62, 0.42, 0.26)); GLASSJ = toon("KJar", (0.80, 0.92, 0.94), shade=(0.82, 0.94, 1.0))
    HONEY = toon("KHoney", (0.98, 0.70, 0.16)); PLANT = toon("KPlant", (0.30, 0.64, 0.32), shade=(0.6, 0.82, 1.0))
    POT = toon("KTerracotta", (0.86, 0.52, 0.30)); LAMP = toon("KLamp", (0.20, 0.42, 0.40))
    LID = [toon("KLid%d" % i, c_) for i, c_ in enumerate([(0.86, 0.26, 0.22), (0.30, 0.55, 0.85), (0.98, 0.78, 0.25), (0.40, 0.70, 0.45)])]
    FRUIT = [toon("KFr%d" % i, c_) for i, c_ in enumerate([(0.88, 0.18, 0.16), (0.98, 0.62, 0.14), (0.60, 0.80, 0.22)])]
    PLATE = toon("KPlate", (0.96, 0.97, 1.0)); PLATEB = toon("KPlateB", (0.36, 0.56, 0.84))
    # floor: cream base + terracotta tiles in a chequer (ground layer renders without outlines)
    mesh("primitive_plane_add", (0, 6, 0), (48, 14, 1), FL1, "ground")
    T_ = 1.7
    for i in range(-28, 29):
        for j in range(-3, 6):
            if (i + j) % 2: mesh("primitive_plane_add", (i * T_, j * T_ + 0.6, 0.004), (T_ / 2, T_ / 2, 1), FL2, "ground")
    # back wall around one window opening (over the sink), so the sky shows through the glass
    WX0, WX1, WZ0, WZ1 = -10.6, -5.4, 2.9, 5.7
    mesh("primitive_cube_add", (0, 9, WZ0 / 2), (48, 0.2, WZ0 / 2), WALL, "far")
    mesh("primitive_cube_add", (0, 9, (WZ1 + 12) / 2), (48, 0.2, (12 - WZ1) / 2), WALL, "far")
    mesh("primitive_cube_add", ((WX0 - 48) / 2, 9, (WZ0 + WZ1) / 2), ((48 + WX0) / 2, 0.2, (WZ1 - WZ0) / 2), WALL, "far")
    mesh("primitive_cube_add", ((WX1 + 48) / 2, 9, (WZ0 + WZ1) / 2), ((48 - WX1) / 2, 0.2, (WZ1 - WZ0) / 2), WALL, "far")
    for z in (WZ0, WZ1):
        mesh("primitive_cube_add", ((WX0 + WX1) / 2, 8.74, z), ((WX1 - WX0) / 2 + 0.14, 0.1, 0.12), TRIM, "far")
    for x in (WX0, (WX0 + WX1) / 2, WX1):
        mesh("primitive_cube_add", (x, 8.74, (WZ0 + WZ1) / 2), (0.11, 0.1, (WZ1 - WZ0) / 2), TRIM, "far")
    mesh("primitive_cube_add", ((WX0 + WX1) / 2, 8.6, WZ0 - 0.05), ((WX1 - WX0) / 2 + 0.4, 0.3, 0.07), TRIM, "far")   # sill
    for k, x in enumerate((-9.6, -6.4)):                                     # herbs on the sill
        mesh("primitive_cylinder_add", (x, 8.55, WZ0 + 0.3), (0.32, 0.32, 0.3), POT, "far", vertices=14)
        for m in range(3):
            mesh("primitive_ico_sphere_add", (x + (m - 1) * 0.25, 8.5, WZ0 + 0.85 + 0.15 * (m % 2)), (0.34, 0.26, 0.34), PLANT, "far", subdivisions=2)
    # tiled splashback between the worktop and the shelves: one plane, grout drawn by a brick-texture grid in the shader
    CZ = 1.62                                                                 # worktop height
    SPH = (WZ0 - 0.12 - CZ) / 2                                              # up to just under the window sill
    sp = mesh("primitive_plane_add", (0, 8.77, CZ + SPH), (48, SPH, 1), TILE, "far", rot=(math.radians(90), 0, 0))
    m = bpy.data.materials.new("KSplash"); m.use_nodes = True; nt = m.node_tree; nt.nodes.clear()
    out = nt.nodes.new("ShaderNodeOutputMaterial"); em = nt.nodes.new("ShaderNodeEmission")
    tc = nt.nodes.new("ShaderNodeTexCoord"); mp = nt.nodes.new("ShaderNodeMapping"); mp.inputs["Scale"].default_value = (48, SPH, 1)
    br = nt.nodes.new("ShaderNodeTexBrick"); br.offset = 0.0; br.offset_frequency = 1
    br.inputs["Color1"].default_value = (0.97, 0.97, 0.95, 1); br.inputs["Color2"].default_value = (0.93, 0.95, 0.96, 1)
    br.inputs["Mortar"].default_value = (0.70, 0.76, 0.82, 1); br.inputs["Scale"].default_value = 1.0
    br.inputs["Mortar Size"].default_value = 0.035; br.inputs["Brick Width"].default_value = 0.76; br.inputs["Row Height"].default_value = 0.38
    nt.links.new(tc.outputs["Object"], mp.inputs["Vector"]); nt.links.new(mp.outputs["Vector"], br.inputs["Vector"])
    nt.links.new(br.outputs["Color"], em.inputs["Color"]); nt.links.new(em.outputs[0], out.inputs["Surface"])
    sp.data.materials.clear(); sp.data.materials.append(m)
    # lower cabinets + worktop (mid layer, in front of the wall)
    CX0, CX1 = -26.0, 6.0
    mesh("primitive_cube_add", ((CX0 + CX1) / 2, 8.1, CZ / 2), ((CX1 - CX0) / 2, 0.75, CZ / 2), CAB, "mid")
    mesh("primitive_cube_add", ((CX0 + CX1) / 2, 7.95, CZ + 0.08), ((CX1 - CX0) / 2 + 0.15, 0.95, 0.09), TOP, "mid")
    x = CX0 + 0.15
    while x + 1.5 < CX1:
        if not (2.1 < x + 0.75 < 5.9):                                        # leave the stove gap
            mesh("primitive_cube_add", (x + 0.75, 7.33, CZ * 0.47), (0.66, 0.04, CZ * 0.38), DOOR, "mid")
            mesh("primitive_uv_sphere_add", (x + 1.18, 7.26, CZ * 0.70), (0.09, 0.09, 0.09), BRASS, "mid")
        x += 1.5
    # sink under the window + tap
    SX = (WX0 + WX1) / 2
    mesh("primitive_cube_add", (SX, 7.9, CZ + 0.16), (1.6, 0.55, 0.03), CHROME, "mid")
    mesh("primitive_cylinder_add", (SX, 8.55, CZ + 0.55), (0.07, 0.07, 0.45), CHROME, "mid", vertices=12)
    mesh("primitive_cylinder_add", (SX, 8.3, CZ + 1.0), (0.06, 0.06, 0.3), CHROME, "mid", vertices=12, rot=(math.radians(90), 0, 0))
    # stove (cream, black hob, oven window) with a red pot, and a hood above
    STX = 3.9
    mesh("primitive_cube_add", (STX, 8.05, CZ / 2), (1.75, 0.8, CZ / 2), STOVE, "mid")
    mesh("primitive_cube_add", (STX, 7.24, CZ * 0.42), (1.3, 0.03, CZ * 0.26), DARK, "mid")
    mesh("primitive_cube_add", (STX, 7.22, CZ * 0.80), (1.3, 0.04, 0.05), CHROME, "mid")
    for k in range(4):
        mesh("primitive_cylinder_add", (STX - 1.2 + 0.8 * k, 7.22, CZ * 0.92), (0.10, 0.10, 0.05), DARK, "mid", vertices=12,
             rot=(math.radians(90), 0, 0))
    mesh("primitive_cube_add", (STX, 8.05, CZ + 0.06), (1.8, 0.82, 0.07), DARK, "mid")
    mesh("primitive_cylinder_add", (STX - 0.6, 8.0, CZ + 0.62), (0.75, 0.75, 0.55), POTR, "mid", vertices=24)
    mesh("primitive_cylinder_add", (STX - 0.6, 8.0, CZ + 1.20), (0.80, 0.80, 0.05), POTR, "mid", vertices=24)
    mesh("primitive_uv_sphere_add", (STX - 0.6, 8.0, CZ + 1.32), (0.14, 0.14, 0.1), DARK, "mid")
    mesh("primitive_cylinder_add", (STX + 0.9, 8.0, CZ + 0.28), (0.55, 0.55, 0.2), COPPER, "mid", vertices=20)   # frying pan
    mesh("primitive_cylinder_add", (STX + 1.9, 8.0, CZ + 0.38), (0.07, 0.07, 0.6), WOOD, "mid", vertices=8,
         rot=(0, math.radians(90), 0))
    mesh("primitive_cube_add", (STX, 8.45, 5.25), (1.95, 0.55, 0.28), STOVE, "far")                  # range hood
    mesh("primitive_cube_add", (STX, 8.25, 4.95), (1.85, 0.3, 0.04), CHROME, "far")
    mesh("primitive_cube_add", (STX, 8.65, 7.0), (0.6, 0.25, 1.5), STOVE, "far")
    # mint fridge (tall, rounded look from bevel-free blocks), handle, a magnet
    FX = 8.05
    mesh("primitive_cube_add", (FX, 7.9, 3.15), (1.85, 0.95, 3.15), FRIDGE, "mid")
    mesh("primitive_cube_add", (FX, 6.93, 4.25), (1.75, 0.04, 0.03), CHROME, "mid")
    mesh("primitive_cube_add", (FX - 1.35, 6.9, 5.1), (0.07, 0.07, 0.6), CHROME, "mid")
    mesh("primitive_cube_add", (FX - 1.35, 6.9, 2.9), (0.07, 0.07, 0.9), CHROME, "mid")
    mesh("primitive_cube_add", (FX + 0.6, 6.92, 5.0), (0.35, 0.03, 0.45), toon("KNote", (0.98, 0.95, 0.70)), "mid")
    mesh("primitive_uv_sphere_add", (FX + 0.6, 6.88, 5.4), (0.1, 0.06, 0.1), LID[0], "mid")
    # upper cabinets left of the window and right of the hood
    for (x0, x1) in ((-24.5, -12.0), (10.2, 17.2)):
        mesh("primitive_cube_add", ((x0 + x1) / 2, 8.5, 6.6), ((x1 - x0) / 2, 0.45, 1.15), CAB, "far")
        x = x0 + 0.1
        while x + 1.4 <= x1 + 0.05:
            mesh("primitive_cube_add", (x + 0.7, 8.03, 6.6), (0.6, 0.03, 0.98), DOOR, "far")
            mesh("primitive_uv_sphere_add", (x + 1.12, 7.98, 5.85), (0.08, 0.08, 0.08), BRASS, "far")
            x += 1.4
    # open shelves between the window and the hood: jars (one honey) and a stack of plates
    for z in (4.15, 5.65):
        mesh("primitive_cube_add", (-1.6, 8.6, z), (3.0, 0.32, 0.06), WOOD, "far")
    for k, x in enumerate((-4.0, -3.1, -2.2, -1.2)):
        h_ = 0.42 + 0.08 * (k % 2)
        mesh("primitive_cylinder_add", (x, 8.55, 4.21 + h_), (0.34, 0.34, h_), HONEY if k == 2 else GLASSJ, "far", vertices=16)
        mesh("primitive_cylinder_add", (x, 8.55, 4.21 + 2 * h_ + 0.06), (0.36, 0.36, 0.07), LID[k % 4], "far", vertices=16)
    for k in range(6):
        mesh("primitive_cylinder_add", (0.4, 8.55, 4.24 + 0.08 * k), (0.62, 0.62, 0.035), PLATE if k % 2 else PLATEB, "far",
             vertices=24)
    for k, x in enumerate((-3.6, -2.4, -1.2, 0.0, 1.0)):                     # mugs + a teapot on the top shelf
        if k == 4:
            mesh("primitive_uv_sphere_add", (x, 8.5, 6.12), (0.48, 0.42, 0.42), LID[1], "far")
            mesh("primitive_cone_add", (x - 0.6, 8.5, 6.2), (0.12, 0.12, 0.3), LID[1], "far", vertices=8, rot=(0, math.radians(-60), 0))
        else:
            mesh("primitive_cylinder_add", (x, 8.5, 5.98), (0.26, 0.26, 0.27), LID[k % 4], "far", vertices=14)
    # a wall clock over the worktop, between the shelves and the hood
    mesh("primitive_cylinder_add", (1.75, 8.7, 6.15), (0.62, 0.62, 0.06), TRIM, "far", vertices=32, rot=(math.radians(90), 0, 0))
    mesh("primitive_torus_add", (1.75, 8.66, 6.15), (1, 1, 1), DARK, "far", rot=(math.radians(90), 0, 0), major_radius=0.64,
         minor_radius=0.06)
    mesh("primitive_cube_add", (1.75, 8.6, 6.33), (0.03, 0.02, 0.2), DARK, "far")
    mesh("primitive_cube_add", (1.88, 8.6, 6.15), (0.15, 0.02, 0.03), DARK, "far")
    # pan rail with copper pans (left of the window)
    mesh("primitive_cylinder_add", (-16.5, 8.7, 4.55), (0.05, 0.05, 3.0), CHROME, "far", vertices=8, rot=(0, math.radians(90), 0))
    for k, x in enumerate((-18.8, -17.2, -15.6, -14.2)):
        r_ = (0.62, 0.48, 0.55, 0.4)[k]
        mesh("primitive_cylinder_add", (x, 8.68, 4.4 - 0.55 - r_), (r_, r_, 0.05), COPPER, "far", vertices=24, rot=(math.radians(90), 0, 0))
        mesh("primitive_cube_add", (x, 8.66, 4.4 - 0.3), (0.05, 0.03, 0.32), WOOD, "far")
    # on the worktop: a fruit bowl, a bread board, a knife-free utensil pot
    mesh("primitive_uv_sphere_add", (-1.4, 7.9, CZ + 0.2), (0.85, 0.6, 0.32), PLATEB, "mid")
    for k, (dx, dz) in enumerate(((-0.4, 0.45), (0.15, 0.5), (0.5, 0.42), (-0.1, 0.78))):
        mesh("primitive_uv_sphere_add", (-1.4 + dx, 7.8, CZ + dz), (0.27, 0.27, 0.27), FRUIT[k % 3], "mid")
    mesh("primitive_cube_add", (-15.2, 8.2, CZ + 0.24), (1.1, 0.5, 0.06), WOOD, "mid")
    mesh("primitive_uv_sphere_add", (-15.2, 8.2, CZ + 0.55), (0.85, 0.4, 0.3), toon("KBread", (0.86, 0.60, 0.30)), "mid")
    mesh("primitive_cylinder_add", (-12.9, 8.3, CZ + 0.45), (0.3, 0.3, 0.42), POT, "mid", vertices=14)
    for k in range(3):
        mesh("primitive_cylinder_add", (-12.9 + (k - 1) * 0.12, 8.3, CZ + 1.05), (0.05, 0.05, 0.4), WOOD, "mid", vertices=6,
             rot=(0, math.radians((k - 1) * 12), 0))
    # a wooden crate of vegetables framing the left foreground (front layer)
    CR = toon("KCrate", (0.70, 0.50, 0.30)); CAB_ = toon("KCabbage", (0.52, 0.78, 0.36), shade=(0.6, 0.82, 1.0))
    CAR = toon("KCarrot", (0.98, 0.52, 0.14)); LEEK = toon("KLeaf", (0.36, 0.66, 0.30))
    mesh("primitive_cube_add", (-6.2, 3.0, 0.5), (1.25, 0.8, 0.5), CR, "front", rot=(0, 0, math.radians(-8)))
    mesh("primitive_ico_sphere_add", (-6.6, 3.0, 1.1), (0.62, 0.55, 0.5), CAB_, "front", subdivisions=2)
    for k_, (dx, ang) in enumerate(((-5.6, 25), (-5.3, 40), (-5.9, 15))):
        mesh("primitive_cone_add", (dx, 3.0, 1.25), (0.16, 0.16, 0.6), CAR, "front", vertices=10, rot=(0, math.radians(180 + ang), 0))
        mesh("primitive_cone_add", (dx + 0.45 * math.sin(math.radians(ang)), 3.0, 1.9), (0.12, 0.12, 0.35), LEEK, "front", vertices=6,
             rot=(0, math.radians(ang), 0))
    # a kitchen chair at the far right + a mat on the floor
    mesh("primitive_plane_add", (-6.0, 5.4, 0.01), (2.6, 1.0, 1), toon("KMat", (0.36, 0.62, 0.70)), "ground")
    for dx in (-0.8, 0.8):
        for dy in (-0.7, 0.7):
            mesh("primitive_cube_add", (13.4 + dx, 6.2 + dy, 0.75), (0.08, 0.08, 0.75), WOOD, "mid")
    mesh("primitive_cube_add", (13.4, 6.2, 1.55), (0.95, 0.85, 0.08), WOOD, "mid")
    for dx in (-0.8, 0.8):
        mesh("primitive_cube_add", (13.4 + dx, 6.95, 2.6), (0.08, 0.08, 1.05), WOOD, "mid")
    mesh("primitive_cube_add", (13.4, 6.95, 3.35), (0.9, 0.06, 0.25), WOOD, "mid")
    world_sky([(0.0, (0.86, 0.94, 1.0)), (0.3, (0.48, 0.74, 0.98))]); sun(2.6, (1.0, 0.95, 0.85), 50)
    bpy.ops.object.light_add(type="AREA", location=(0, -4, 6)); a = bpy.context.active_object
    a.data.energy = 900; a.data.size = 12; a.rotation_euler = (math.radians(60), 0, 0)


kitchen() if VAR == "kitchen" else (room() if VAR == "room" else outdoor())

bpy.ops.object.camera_add(location=(0, -6, 2.3), rotation=(math.radians(86.5), 0, 0)); cam = bpy.context.active_object
cam.data.lens = 26; cam.data.sensor_fit = "VERTICAL"; cam.data.sensor_height = 36 * 1440 / 2560; sc.camera = cam
for eng in ("BLENDER_EEVEE_NEXT", "BLENDER_EEVEE"):
    try: sc.render.engine = eng; break
    except Exception: pass
sc.view_settings.view_transform = "Standard"
try: sc.eevee.taa_render_samples = 16
except Exception: pass
sc.render.resolution_x, sc.render.resolution_y = 3840, 1440
sc.render.resolution_percentage = int(os.environ.get("IZ_SET_PCT", "100"))
sc.render.use_freestyle = True; sc.render.line_thickness_mode = "ABSOLUTE"; sc.render.line_thickness = 2.2
vl = bpy.context.view_layer
ls = vl.freestyle_settings.linesets[0] if vl.freestyle_settings.linesets else vl.freestyle_settings.linesets.new("L")
ls.linestyle.color = (0.11, 0.09, 0.2); ls.select_by_visibility = True
ls.select_silhouette = True; ls.select_border = True; ls.select_crease = False
ls.select_by_collection = True

def only(layer):
    for n, c in cols.items():
        for o in c.objects:
            o.hide_render = False
            o.visible_camera = (n == layer) or (n == "village" and layer == "ground")   # hidden objects still cast shadows
    sc.render.film_transparent = layer != "sky"

os.makedirs(OUT, exist_ok=True)
for layer in ("sky", "far", "mid", "ground", "front"):
    if layer == "sky":
        for c in cols.values():
            for o in c.objects: o.visible_camera = False
        sc.render.film_transparent = False; sc.render.use_freestyle = False
    else:
        vil = layer == "ground" and "village" in cols
        only(layer); sc.render.use_freestyle = layer not in ("ground",) or vil; ls.collection = cols["village" if vil else layer]
    sc.render.filepath = os.path.join(OUT, layer + ".png")
    bpy.ops.render.render(write_still=True)
    print("LAYER", VAR, layer, flush=True)
