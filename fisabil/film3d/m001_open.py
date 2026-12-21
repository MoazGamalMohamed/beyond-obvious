"""FS-M001 opening: down the Mariana Trench. Every shot acts out its narration line.

Facts: Challenger Deep about 10,935 m (Greenaway et al. 2021, NOAA repository 33477); Everest 8,849 m (2020 survey), so
its top would sit about 2,086 m under the surface; no sunlight below 1,000 m (NOAA Ocean Service, light_travel);
female anglerfish carry a lure lit by symbiotic bacteria, Photobacterium-type (Smithsonian Ocean).
"""
import math
import random

try:
    import bpy
    import kit as K
    from mathutils import Vector
    seg, ease, lerp = K.seg, K.ease, K.lerp
except ImportError:            # finish.py reads this file outside Blender
    pass
BLUE, DEEP, BLACK = (.02, .30, .50), (.004, .045, .11), (.0008, .004, .010)


def shots(T):
    return [dict(t0=0, f=s_dive), dict(t0=T.w(1, 0), f=s_cockpit), dict(t0=T.w(2, 0), f=s_everest),
            dict(t0=T.w(4, 0), f=s_dark), dict(t0=T.w(5, 0), f=s_black), dict(t0=T.w(6, 0), f=s_look),
            dict(t0=T.w(7, 0), f=s_reveal), dict(t0=T.w(8, 0), f=s_angler), dict(t0=T.w(9, 0), f=s_bite),
            dict(t0=T.w(10, 0), f=s_lure), dict(t0=T.w(12, 0), f=s_fall)]


def rays(n=9, col=(.45, .85, 1.), strength=.16, spread=9., seed=2):
    m, out, rnd = K.beam_mat("ray", col, strength), [], random.Random(seed)
    for i in range(n):
        o = K.prim("cone", "ray", m, None, loc=(rnd.uniform(-spread, spread), rnd.uniform(3, 11), 5), rot=(.12, rnd.uniform(-.16, .3), 0),
                   radius1=rnd.uniform(.8, 1.9), radius2=rnd.uniform(.25, .6), depth=24, vertices=40, end_fill_type="NOTHING")
        o.modifiers.clear()
        o.visible_shadow = o.visible_diffuse = o.visible_glossy = False
        out.append(o)
    return m, out


def spin(t):
    for s in "LR":
        bpy.data.objects["prop." + s].rotation_euler = (0, t * 9, 0)


def pilot(scale=.92):
    """The presenter sits behind the window of the submarine at the origin."""
    rig = K.presenter()
    rig.scale = (scale,) * 3
    rig.location = (0, -.62, .10 - 1.62 * scale)
    q = rig.pose.bones["Properties_Character_Snow"]
    q["Hide Left Leg"] = q["Hide Right Leg"] = 1
    for o in list(bpy.data.objects):                      # only the upper body fits in the cabin
        if o.name.startswith(("GEO-snow_pants", "GEO-snow_shoes")):
            bpy.data.objects.remove(o)
    return rig


def s_dive(S, T):
    K.world(BLUE, 1.1)
    fog = K.Fog(7, 34, (.03, .34, .56), .5)
    sub = K.submarine()
    K.head_beams(sub, 500, .25)
    K.light("SUN", (0, 0, 10), 4.5, (.75, .95, 1), .3, (1.5, 3, 0))
    K.light("AREA", (-4, -7, -1), 260, (.3, .7, 1), 5, (0, 0, 0))
    rm, rr = rays(11, strength=.55)
    pilot()
    K.light("POINT", (.25, -1.12, .5), 16, (1, .8, .6), .08)
    fish = [K.fuse(K.small_fish("f%d" % i)) for i in range(5)]
    rnd = random.Random(5)
    pos = [(rnd.uniform(-5, 1), rnd.uniform(3, 6.5), rnd.uniform(-1.5, 2.2)) for _ in fish]

    def anim(t, lt, u):
        d = lt * .55
        sub.location = (0, 0, 1.7 - d)
        sub.rotation_euler = (.10 + .03 * math.sin(lt * 1.3), .04 * math.sin(lt * 1.1), -.62 + .10 * lt)
        rigm = bpy.data.objects.get("RIG-Snow")
        spin(t)
        for i, (f, p) in enumerate(zip(fish, pos)):
            f[0].parent.location = (p[0] + lt * 1.1, p[1], p[2] + .12 * math.sin(lt * 2 + i))
            f[0].parent.scale = (.42,) * 3
            K.swim(f, -lt * 11 + i * 2)
        K.cam((-.9 + .5 * u, -7.2 + 1.7 * ease(u), -.9), (0, -.3, 1.35 - d), 34, (0, -1.4, 1.5 - d), 2.2)
    S.pilot_parent(sub)
    return anim


def cockpit_set():
    """Inside view of the round window: thick ring close to the lens, the presenter behind it, instruments glowing."""
    K.world((.004, .012, .02), 1)
    K.Fog(30, 60, BLACK, .45)
    stl, drk = K.pbr("ring", (.35, .38, .42), .3, 1., bump=.08, bscale=20), K.pbr("wall", (.10, .115, .13), .5, bump=.15, bscale=5)
    K.prim("torus", "w", stl, None, loc=(0, -1.05, 1.66), rot=(math.pi / 2, 0, 0), major_radius=.52, minor_radius=.10, major_segments=96, minor_segments=24)
    for k in range(16):
        a = (k + .5) * math.pi / 8
        K.prim("cylinder", "b", stl, None, loc=(.52 * math.cos(a), -1.155, 1.66 + .52 * math.sin(a)), rot=(math.pi / 2, 0, 0), radius=.026, depth=.04, vertices=6)
    K.keep(K.prim("uv_sphere", "cab", drk, None, loc=(0, .3, 1.55), scale=(1.35, 1.25, 1.1), segments=64, ring_count=32), lambda c: c.y > -.45)
    bz = K.prim("torus", "bez", drk, None, loc=(0, -1.0, 1.66), rot=(math.pi / 2, 0, 0), major_radius=1.55, minor_radius=1.0, major_segments=96, minor_segments=32)
    bz.scale = (1, 1, .12)
    rnd = random.Random(3)
    cols = [(1, .45, .1), (.1, .9, .6), (.2, .6, 1), (1, .15, .1)]
    ms = [K.pbr("led%d" % i, c, .3, emit=c, es=5) for i, c in enumerate(cols)]
    pan = K.pbr("panel", (.05, .055, .065), .4)
    for sx in (-1, 1):
        P = K.empty("pan", (sx * .72, .78, 1.72))
        P.rotation_euler = (0, 0, -sx * .55)
        K.prim("cube", "p", pan, P, scale=(.3, .04, .36), bevel=.02, size=2)
        for i in range(5):
            for j in range(6):
                if rnd.random() < .7:
                    K.prim("uv_sphere", "l", rnd.choice(ms), P, loc=(-.2 + i * .1, -.05, -.27 + j * .105), scale=(.017, .012, .017), segments=12, ring_count=8)
    K.light("AREA", (-.75, -.75, 2.15), 26, (1, .72, .45), .5, (0, 0, 1.65))
    K.light("AREA", (.8, .55, 2.1), 30, (.25, .75, 1), .4, (0, 0, 1.7))


def s_cockpit(S, T):
    cockpit_set()
    rig = K.presenter()
    K.light("AREA", (.3, -1.7, 1.5), 7, (.3, .75, 1), .8, (0, 0, 1.65))

    def anim(t, lt, u):
        K.face(rig, brows=.35 + .5 * ease(seg(lt, 1.6, 2.1)), lids=.15 + .35 * ease(seg(lt, 1.6, 2.1)), yaw=lerp(.28, -.12, ease(seg(lt, .3, 1.7))),
               pitch=lerp(-.02, .14, ease(seg(lt, .3, 1.7))), blink=lt - .9)
        K.cam((.32 - .22 * u, -2.75 + .55 * ease(u), 1.60), (0, 0, 1.65), 46, (0, -.12, 1.68), 2.8)
    return anim


SC = 1 / 1.6                                   # scene units per km (true proportions, no height exaggeration between them)


def s_everest(S, T):
    K.world((.10, .34, .55), .9)
    fog = K.Fog(9, 17, (.012, .16, .34), .3)
    D, H = 10.935 * SC, 8.849 * SC
    rockm = K.pbr("rock", (.10, .075, .06), .85, bump=.7, bscale=1.6, col2=(.20, .15, .11), cscale=.7)
    mt = K.pbr("mtn", (.16, .14, .14), .8, bump=.8, bscale=2.2, col2=(.26, .24, .24), cscale=1.2)
    nt = mt.node_tree                          # snow above ~60 % of the height, broken by the slope
    geo, sep, ramp, mix = nt.nodes.new("ShaderNodeNewGeometry"), nt.nodes.new("ShaderNodeSeparateXYZ"), nt.nodes.new("ShaderNodeMapRange"), nt.nodes.new("ShaderNodeMixRGB")
    tc, nz, add = nt.nodes.new("ShaderNodeTexCoord"), nt.nodes.new("ShaderNodeTexNoise"), nt.nodes.new("ShaderNodeMath")
    nz.inputs["Scale"].default_value, nz.inputs["Detail"].default_value = 1.6, 6
    add.operation = "MULTIPLY_ADD"
    add.inputs[1].default_value = 2.2
    L = nt.links.new
    b = nt.nodes["Principled BSDF"]
    old = b.inputs["Base Color"].links[0].from_socket
    L(tc.outputs["Object"], sep.inputs[0]); L(tc.outputs["Object"], nz.inputs["Vector"])
    L(nz.outputs[0], add.inputs[0]); L(sep.outputs[2], add.inputs[2])
    L(add.outputs[0], ramp.inputs[0])
    ramp.inputs[1].default_value, ramp.inputs[2].default_value = H * .62, H * .74
    mix.inputs[2].default_value = (.92, .95, 1, 1)
    L(ramp.outputs[0], mix.inputs[0]); L(old, mix.inputs[1]); L(mix.outputs[0], b.inputs["Base Color"])

    def bed(x, y):                             # V-shaped trench running away from the camera
        a = abs(x) - .5
        w = ease(min(1, max(0, a / 7.2)))
        return -D + (D - 2.0) * w ** .8 + .55 * K.ridge(x * .33, y * .33, 7) * (.25 + .9 * min(1, abs(x) / 5)) - .5
    B = K.terrain("bed", rockm, (30, 13), 240, bed)
    B.location = (0, 4.4, 0)
    fr = [v.co.copy() for v in B.data.vertices[:240]]        # the cut face: solid rock under the profile
    K.mesh("cutface", fr + [Vector((v.x, v.y, -16)) for v in fr], [(i, i + 240, i + 241, i + 1) for i in range(239)], rockm, smooth=False, loc=(0, 4.4, 0))

    def peak(x, y):
        r = math.hypot(x, y * 1.15)
        k = max(0, 1 - r / 4.3)
        h = k ** 1.25 * H * .93 + K.ridge(x * .55 + 3, y * .55, 1, 7) * .62 * min(1, r / 1.0) * min(1, k * 4)
        return h if r < 4.1 else h - 1.6 * (r - 4.1)
    M = K.terrain("everest", mt, (9.6, 9.6), 230, peak)
    K.keep(M, lambda c: math.hypot(c.x, c.y * 1.15) < 4.75)
    vs = M.data.vertices
    top = max(v.co.z for v in vs)
    for v in vs:
        v.co.z *= H / top
    sky = K.pbr("sky", (0, 0, 0), 1., emit=(.22, .55, .95), es=.9)
    sky.node_tree.nodes["Principled BSDF"].inputs["Specular IOR Level"].default_value = 0
    K.prim("plane", "sky", sky, None, loc=(0, 13, 12), rot=(math.pi / 2, 0, 0), scale=(40, 12, 1), size=2).visible_shadow = False
    sm = K.pbr("surf", (.02, .30, .45), .12, bump=.4, bscale=1.1)
    sf = K.prim("plane", "surf", sm, None, loc=(0, 6.0, 0), scale=(60, 8.3, 1), size=2)
    sf.visible_shadow = False
    K.light("SUN", (0, 0, 10), 4.2, (1, .96, .88), .05, (3.5, 5.5, 0))
    K.light("AREA", (-9, -9, -2), 1500, (.5, .8, 1), 8, (0, 1, -4))
    S.surf = sm
    drop = T.w(2, 3) - T.w(2, 0)               # it comes down on «أعلى جبال الأرض»
    lock = T.w(2, 7) - T.w(2, 0)               # fully covered on «كله»
    up = T.w(3, 0) - T.w(2, 0)

    def anim(t, lt, u):
        k = ease(seg(lt, .15, lock + .25))
        z = lerp(1.2, -D - .15, k)
        M.location = (0, 2.8, z + .06 * math.sin(max(0, lt - lock) * 14) * math.exp(-4 * max(0, lt - lock)))
        v = ease(seg(lt, up - .3, up + 1.5))
        a = lerp((1.5, -17.5, -.6), (.9, -9.2, .1), v)
        b = lerp((0, 1, -2.7), (0, 1, -.75), v)
        fog.range(lerp(9, 4, v), 17)
        K.cam((a[0] - lt * .12, a[1], a[2]), b, 30, None)
        g = seg(lt, up + .5, up + 1.1)
        return {"gap": g, "a": [0, 0, 0], "top": [0, 2.8, -D - .15 + H], "sur": [0, 2.8, 0]}
    return anim


def s_dark(S, T):
    K.world(BLUE, 1)
    fog = K.Fog(7, 30, BLUE, .5)
    sub = K.submarine()
    bm = K.head_beams(sub, 600, .5)
    sun = K.light("SUN", (0, 0, 10), 4, (.7, .95, 1), .3, (1.5, 3, 0))
    fill = K.light("AREA", (-4, -7, 1), 260, (.3, .7, 1), 5, (0, 0, 0))
    rm, rr = rays(11, strength=.6)
    pilot()
    lp = K.light("POINT", (.25, -1.12, .5), 16, (1, .8, .6), .08)
    S.pilot_parent(sub)
    off = T.w(4, 3) - T.w(4, 0)                # the light goes on «يختفي»

    def anim(t, lt, u):
        k = ease(seg(lt, .1, off + .9))
        c = lerp(BLUE, DEEP, min(1, k * 2)) if k < .5 else lerp(DEEP, BLACK, k * 2 - 1)
        K.world(c, 1)
        fog.col(c)
        sun.data.energy, fill.data.energy = 4 * (1 - k) ** 1.5, 260 * (1 - k) + 170
        K.beam_power(rm, (1 - k) ** 1.5)
        K.beam_power(bm[0], .35 + k)
        for o in rr:
            o.location.z = 5 + 3.4 * lt
        sub.rotation_euler = (.05 + .03 * math.sin(lt * 1.4), .05 * math.sin(lt * 1.2), -.95 + .06 * lt)
        spin(t)
        K.cam((1.3, -9.5 + .8 * u, 1.2 - .8 * u), (-.6, 0, -.1), 36, (0, -1, 0), 2.8)
        return {"depth": 200 + 800 * ease(seg(lt, .05, .95))}
    return anim


def s_black(S, T):
    K.world(BLACK, 1)
    K.Fog(14, 40, BLACK, .5)
    sub = K.submarine()
    K.head_beams(sub, 1500, .8, 13)
    K.light("AREA", (4, 3, 5), 700, (.15, .45, .9), 4, (0, 0, 0))
    K.light("AREA", (5, -7, 1), 120, (.12, .35, .7), 4, (0, 0, 0))

    def anim(t, lt, u):
        sub.location = (-1.2 + .3 * lt, 0, 1.0 - .42 * lt)
        sub.rotation_euler = (.30, 0, -.85 + .05 * lt)
        spin(t)
        K.cam((3.4, -9 - 7.5 * ease(u), 2.3 + .7 * u), (-1.6, -1.6, -.2), 32)
    return anim


def s_look(S, T):
    cockpit_set()
    for o in bpy.data.objects:
        if o.type == "LIGHT":
            o.data.energy *= .3
    rig = K.presenter()
    gl = K.light("AREA", (-.55, -1.8, 1.72), 0, (.15, .95, 1), .25, (0, 0, 1.66))
    on = T.w(6, 1) - T.w(6, 0)

    def anim(t, lt, u):
        k = ease(seg(lt, on - .15, on + .5))
        gl.data.energy = 24 * k * (.9 + .1 * math.sin(lt * 9))
        K.face(rig, brows=.2 + .8 * k, lids=.1 + .9 * k, jaw=.5 * ease(seg(lt, on + .2, on + .9)), yaw=lerp(.25, -.1, k), pitch=.02,
               blink=lt - .25)
        K.cam((-.08, -2.15 + .75 * ease(u), 1.67), (0, 0, 1.665), 50, (0, -.12, 1.68), 2.2)
    return anim


def angler_scene(glow=.5):
    K.world(BLACK, 1)
    K.Fog(9, 24, BLACK, glow)
    a = K.anglerfish()
    key = K.light("AREA", (-3.4, -3.6, 2.6), 0, (.35, .65, 1), 2.2, (-.3, 0, 0))
    rim = K.light("AREA", (2.6, 2.4, 2.8), 0, (.25, .45, 1), 2.5, (0, 0, .2))
    red = K.light("AREA", (-1.5, -3, -2.6), 0, (1, .35, .2), 2, (-.4, 0, 0))
    return a, key, rim, red


def bob(a, t, jaw=.05, sway=1.):
    a["root"].location = (0, 0, .05 * math.sin(t * 1.5))
    a["tail"].rotation_euler = (0, 0, .35 * math.sin(t * 2.4) * sway)
    for s in (-1, 1):
        bpy.data.objects["pec.%d" % s].rotation_euler = (0, .25 * math.sin(t * 3 + 1), s * .3 * math.sin(t * 3))
    a["lure"].rotation_euler = (.18 * math.sin(t * 2.1), .22 * math.sin(t * 1.7), 0)
    a["jaw"].rotation_euler = (0, -jaw, 0)
    a["light"].data.energy = 60 * (1 + .12 * math.sin(t * 5))


def s_reveal(S, T):
    a, key, rim, red = angler_scene()
    hit = T.w(7, 3) - T.w(7, 0)                # the teeth appear on the second «إنه»
    a["light"].data.use_shadow = True

    def anim(t, lt, u):
        k = ease(seg(lt, hit - .02, hit + .35))
        bob(a, t, .12 + .25 * k)
        a["light"].data.energy = lerp(.6, 95, k)
        key.data.energy, rim.data.energy, red.data.energy = 25 * k, 190 * k, 10 * k
        p = Vector((-2.05, 0, .72))
        K.cam((-7.4 + 1.2 * ease(seg(lt, 0, hit)) - .5 * k, -1.9, .35), lerp(tuple(p), (-1.2, 0, .3), ease(seg(lt, hit - .3, hit + .3))), 48, p if lt < hit else (-1.3, -.3, .3), 2.8)
    return anim


def s_angler(S, T):
    a, key, rim, red = angler_scene()
    key.data.energy, rim.data.energy, red.data.energy = 130, 260, 28
    up = T.w(8, 4) - T.w(8, 0)

    def anim(t, lt, u):
        bob(a, t, .10 + .08 * math.sin(lt * 1.4))
        w = ease(seg(lt, up - .3, up + .9))
        an = -1.05 - .55 * ease(u)
        r = 6.6 - 1.5 * w
        K.cam((-.6 + r * math.sin(an), -r * math.cos(an), .5 + .5 * w), lerp((-.2, 0, .1), (-1.15, 0, .72), w), 40, (-1.0, -.4, .4), 3.2)
    return anim


def s_bite(S, T):
    a, key, rim, red = angler_scene()
    key.data.energy, rim.data.energy, red.data.energy = 110, 240, 24
    f = K.fuse(K.small_fish())
    F = f[0].parent
    F.scale = (.30,) * 3
    F.rotation_euler = (0, 0, 0)
    end = T.w(10, 0) - T.w(9, 0)
    snap = end - .42

    def anim(t, lt, u):
        k = ease(seg(lt, 0, snap - .25))
        op = ease(seg(lt, snap - .8, snap - .15))
        cl = seg(lt, snap, snap + .10)
        lunge = ease(seg(lt, snap - .12, snap + .12))
        bob(a, t, lerp(.08 + .5 * op, .0, cl))
        a["root"].location.x = -1.05 * lunge
        F.location = (lerp(-4.9, -2.72, k), -.02, lerp(.35, .28, k) + .03 * math.sin(lt * 5))
        F.rotation_euler = (0, -.1 * math.sin(lt * 2), .06 * math.sin(lt * 4))
        f[0].hide_render = cl >= 1
        K.swim(f, -lt * 13, .2)
        sh = .05 * math.exp(-9 * max(0, lt - snap)) * (lt > snap)
        K.cam((-2.5 + .25 * u + sh * math.sin(lt * 90), -5.5 + .9 * ease(u), .5 + sh * math.cos(lt * 77)), (-1.75, 0, .22), 42, (-2.0, -.3, .4), 4.0)
    return anim


def s_lure(S, T):
    K.world(BLACK, 1)
    K.Fog(20, 40, BLACK, .4)
    gl = K.pbr("skinclear", (.12, .5, .6), .08, coat=1., alpha=.16, bump=.15, bscale=5)
    lu = K.asset("lure", gl)
    lu.scale = (2.4,) * 3
    for p in lu.data.polygons:
        p.use_smooth = True
    core = K.light("POINT", (0, 0, 0), 26, (.2, .95, 1), .35)
    K.light("AREA", (-3, -3, 3), 60, (.5, .8, 1), 1.2, (0, 0, 0))
    K.light("AREA", (3, 2, 1), 90, (.3, .5, 1), 1.5, (0, 0, 0))
    rnd = random.Random(8)
    ms = [K.pbr("bac%d" % i, c, .4, emit=c, es=e) for i, (c, e) in enumerate((((.02, .55, .9), .9), ((.05, .8, .45), .8), ((.02, .25, .9), 1.1)))]
    B = []
    while len(B) < 520:                        # rod-shaped bacteria, crowded inside the bulb
        p = Vector((rnd.uniform(-1, 1), rnd.uniform(-1, 1), rnd.uniform(-1, 1)))
        if p.length > .93:
            continue
        o = K.prim("uv_sphere", "b", rnd.choice(ms), None, loc=(p.x * .72, p.y * .72, p.z * .84), scale=(.0105, .0105, .038), segments=14, ring_count=10,
                   rot=(rnd.uniform(0, 3), rnd.uniform(0, 3), rnd.uniform(0, 6))) if not B else None
        if o is None:
            o = B[0][0].copy()
            o.data = B[0][0].data.copy()
            o.data.materials[0] = rnd.choice(ms)
            K.link(o)
            o.rotation_euler = (rnd.uniform(0, 3), rnd.uniform(0, 3), rnd.uniform(0, 6))
        B.append((o, Vector((p.x * .72, p.y * .72, p.z * .84)), rnd.uniform(0, 6.3), rnd.uniform(.5, 1.3)))
    inz = T.w(11, 1) - T.w(10, 0)              # push inside on «تصنعه البكتيريا»

    def anim(t, lt, u):
        for o, p, ph, sp in B:
            o.location = p + Vector((math.sin(lt * sp + ph), math.cos(lt * sp * 1.2 + ph), math.sin(lt * sp * .8 + ph * 2))) * .045
            o.rotation_euler.z = ph + lt * sp * .7
        k = ease(seg(lt, inz - .5, inz + 1.2))
        an = .5 - .22 * lt
        r = lerp(4.6, 1.75, k) - .06 * lt
        K.cam((r * math.sin(an), -r * math.cos(an), lerp(.35, .1, k)), (0, 0, lerp(.12, 0, k)), 44, r - lerp(.5, .55, k), lerp(4, 2.4, k))
        S.w = k
    return anim


def s_fall(S, T):
    K.world(BLACK, 1)
    fog = K.Fog(8, 46, (.0008, .006, .016), .5)
    rk = K.pbr("cliff", (.05, .055, .07), .8, bump=.8, bscale=.9, col2=(.10, .10, .12), cscale=.4)

    def wall(sx):
        o = K.terrain("wall", rk, (90, 26), 260, lambda x, y: 2.3 * K.ridge(x * .16, y * .16, sx * 5, 7) + .5 * K.fbm(x * .6, y * .6, sx))
        o.rotation_euler = (0, math.pi / 2, 0)
        o.location = (sx * 11.5, 4, -20)
        if sx > 0:
            o.rotation_euler = (0, -math.pi / 2, 0)
        return o
    wall(-1), wall(1)
    sub = K.submarine()
    bm = K.head_beams(sub, 9000, .45, 9)
    K.light("SUN", (0, 0, 10), 1.1, (.2, .5, 1), .2, (2.5, 5, 0))
    K.world((.004, .014, .03), 1)
    K.light("POINT", (0, -1.0, -1.9), 2600, (.55, .85, 1), .4, None, sub)

    def anim(t, lt, u):
        z = -1.1 * lt - .5 * lt * lt
        sub.location = (0, 1.5, z)
        sub.rotation_euler = (.62, 0, .12 * math.sin(lt))
        spin(t)
        K.cam((1.4 - .3 * lt, -7.2 - .5 * lt, z + 5.6 + 1.2 * ease(u)), (0, 2.2, z - 3.2 - 2 * ease(u)), 27)
        return {"fade": ease(seg(lt, T.we(13) - T.w(12, 0) + .1, T.we(13) - T.w(12, 0) + .6))}
    return anim


# ---------- sound ----------
def music_moves(T):
    snap = T.w(10, 0) - .42
    return [("muffle", T.w(4, 3), T.w(7, 3)), ("cut", T.w(6, 1) - .1, T.w(7, 0)), ("lift", T.w(7, 3), T.we(7) + .2),
            ("muffle", T.w(9, 0), snap), ("cut", snap - .5, snap), ("lift", T.w(11, 0), T.we(11))]


def sfx(T):
    snap = T.w(10, 0) - .42
    return [("bubble", .15), ("bubble", 2.2, -4), ("rumble", T.w(2, 3), 0), ("splash", T.w(2, 5)), ("thud", T.w(2, 7) + .25), ("riser", T.w(3, 0) - .9, -4),
            ("ding", T.w(3, 5)), ("boom", T.w(4, 3)), ("groan", T.w(5, 2), -5), ("ding", T.w(6, 1) - .05, -5), ("sting", T.w(7, 3)), ("boom", T.w(7, 3), -2),
            ("riser", snap - 1.9), ("clang", snap + .06, 4), ("boom", snap + .05), ("fizz", T.w(11, 1), -5), ("rumble", T.w(12, 0)), ("boom", T.we(13) + .1)]


# ---------- on-screen text (only words the narration says) + source tags ----------
SOURCES = [(2, 3, "NOAA"), (4, 4, "NOAA Ocean Service"), (10, 11, "Smithsonian Ocean")]
