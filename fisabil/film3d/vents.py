"""The black city of film 2 «المدينة التي بناها لص»: chimneys, smoke, embers, the walking machine, the lead soldier."""
import math
import random

import bpy
import kit as K
import numpy as np
from mathutils import Matrix, Vector

PI = math.pi


def rock(name="vr", hot=.0, col=(.045, .032, .030), col2=(.30, .105, .022), gold=.0):
    """Sulfide rock: soot black with rust; hot = how much the cracks glow; gold = metal sparks."""
    m = K.pbr(name, col, .62, 0., bump=.9, bscale=5., col2=col2, cscale=1.7)
    nt = m.node_tree
    b = nt.nodes["Principled BSDF"]
    N, L = nt.nodes.new, nt.links.new
    tc = N("ShaderNodeTexCoord")
    if hot:
        v = N("ShaderNodeTexVoronoi")
        v.feature, v.inputs["Scale"].default_value = "DISTANCE_TO_EDGE", 4.2
        n = N("ShaderNodeTexNoise")
        n.inputs["Scale"].default_value = 1.1
        r, r2, mu, mul = N("ShaderNodeValToRGB"), N("ShaderNodeValToRGB"), N("ShaderNodeMath"), N("ShaderNodeMath")
        r.color_ramp.elements[0].color, r.color_ramp.elements[1].color = (1, 1, 1, 1), (0, 0, 0, 1)
        r.color_ramp.elements[0].position, r.color_ramp.elements[1].position = .0, .06
        r2.color_ramp.elements[0].position, r2.color_ramp.elements[1].position = .50, .66
        mu.operation = mul.operation = "MULTIPLY"
        mul.inputs[1].default_value = hot
        for a, c in ((tc.outputs["Object"], v.inputs["Vector"]), (tc.outputs["Object"], n.inputs["Vector"]), (v.outputs["Distance"], r.inputs[0]), (n.outputs[0], r2.inputs[0]),
                     (r.outputs[0], mu.inputs[0]), (r2.outputs[0], mu.inputs[1]), (mu.outputs[0], mul.inputs[0]), (mul.outputs[0], b.inputs["Emission Strength"])):
            L(a, c)
        b.inputs["Emission Color"].default_value = (1, .22, .02, 1)
    if gold:
        n = N("ShaderNodeTexVoronoi")
        n.inputs["Scale"].default_value = 14
        r = N("ShaderNodeValToRGB")
        r.color_ramp.elements[0].color, r.color_ramp.elements[1].color = (1, 1, 1, 1), (0, 0, 0, 1)
        r.color_ramp.elements[0].position, r.color_ramp.elements[1].position = gold, gold + .04
        mix = N("ShaderNodeMix")
        mix.data_type = "RGBA"
        old = b.inputs["Base Color"].links[0].from_socket
        L(tc.outputs["Object"], n.inputs["Vector"])
        L(n.outputs["Distance"], r.inputs[0])
        L(r.outputs[0], mix.inputs["Factor"])
        L(old, mix.inputs[6])
        mix.inputs[7].default_value = (1, .62, .14, 1)
        L(mix.outputs[2], b.inputs["Base Color"])
        L(r.outputs[0], b.inputs["Metallic"])
    return m


def tower(name, h, r, seed, mat, parent=None, loc=(0, 0, 0), spires=4, n=64, m=110, mouth=.35, flange=1.):
    """One chimney: a knobbly melted-candle column with ledges, side spires and an open mouth. Returns the mouths (world-local points)."""
    rnd = random.Random(seed)
    R = K.empty(name, loc, parent)
    mouths = []

    def column(cx, cy, z0, h, r, sd, n, m, bend):
        v = []
        for j in range(m + 1):
            q = j / m
            z = z0 + h * q
            base = r * ((1 - q) ** 1.5 * .95 + .42 + .55 * max(0, .10 - q) / .10)
            led = flange * .30 * r * max(0, K.fbm(q * h / r * .55, sd, 0, 2)) ** 1.2
            for i in range(n):
                a = 2 * PI * i / n
                ca, sa = math.cos(a), math.sin(a)
                d = K.fbm(ca * 1.3 + sd, sa * 1.3, z / r * .55, 5) * .34 + abs(K.fbm(ca * 3.3, sa * 3.3 + sd, z / r * 1.6, 3)) * .16
                x = base * (1 + d) + led * (1 + .7 * K.fbm(ca * 2 + sd, sa * 2, q * 9, 3))
                v.append((cx + bend[0] * q * q * h + x * ca, cy + bend[1] * q * q * h + x * sa, z + .10 * r * K.fbm(ca * 2, sa * 2, sd + q * 6, 2)))
        top = v[-n:]
        c = Vector((sum(p[0] for p in top) / n, sum(p[1] for p in top) / n, sum(p[2] for p in top) / n))
        for k, (f, dz) in enumerate(((mouth + .25, .02 * r), (mouth, -.25 * r), (mouth * .8, -1.2 * r))):
            for p in top:
                v.append((c.x + (p[0] - c.x) * f, c.y + (p[1] - c.y) * f, c.z + (p[2] - c.z) * f + dz))
        f = [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for j in range(m + 3) for i in range(n)]
        K.mesh(name + "_c", v, f, mat, R)
        mouths.append((c, r * .42))
    column(0, 0, -.3, h, r, seed * 1.7, n, m, (rnd.uniform(-.06, .06), rnd.uniform(-.03, .03)))
    for k in range(spires):
        a = rnd.uniform(0, 2 * PI)
        q = rnd.uniform(.75, 1.25)
        rr = r * rnd.uniform(.22, .42)
        z0 = -.3 if k % 2 else h * rnd.uniform(.12, .42)
        column(r * q * math.cos(a), r * q * math.sin(a), z0, h * rnd.uniform(.22, .55), rr, seed + 11 * k + 3, n // 2, m // 2, (.10 * math.cos(a), .10 * math.sin(a)))
    R["mouths"] = len(mouths)
    return R, mouths


def smoke(n, seed=1, col=(.012, .011, .013), rim=(.55, .16, .03), dens=.9):
    """Black smoke as a film cartoonist would build it: many soft lumps that swell as they rise. Place with smoke_move()."""
    rnd = random.Random(seed)
    m = bpy.data.materials.new("smk%d" % seed)
    m.use_nodes = True
    nt = m.node_tree
    nt.nodes.clear()
    N, L = nt.nodes.new, nt.links.new
    out, mix, tr, df, lw, inv, pw, mu = (N("ShaderNodeOutputMaterial"), N("ShaderNodeMixShader"), N("ShaderNodeBsdfTransparent"), N("ShaderNodeBsdfPrincipled"),
                                         N("ShaderNodeLayerWeight"), N("ShaderNodeMath"), N("ShaderNodeMath"), N("ShaderNodeMath"))
    df.inputs["Base Color"].default_value = (*col, 1)
    df.inputs["Roughness"].default_value = .8
    df.inputs["Sheen Weight"].default_value = .35
    df.inputs["Sheen Tint"].default_value = (*rim, 1)
    lw.inputs[0].default_value = .5
    inv.operation, inv.inputs[0].default_value = "SUBTRACT", 1.
    pw.operation, pw.inputs[1].default_value = "POWER", 1.3
    mu.operation, mu.inputs[1].default_value, mu.use_clamp = "MULTIPLY", dens * 1.6, True
    for a, b in ((lw.outputs["Facing"], inv.inputs[1]), (inv.outputs[0], pw.inputs[0]), (pw.outputs[0], mu.inputs[0]), (mu.outputs[0], mix.inputs[0]),
                 (tr.outputs[0], mix.inputs[1]), (df.outputs[0], mix.inputs[2]), (mix.outputs[0], out.inputs[0])):
        L(a, b)
    bpy.context.scene.cycles.transparent_max_bounces = 48
    shapes = []
    for k in range(5):                                       # five lumpy balls, shared by all the puffs
        o = K.prim("ico_sphere", "sm", m, None, subdivisions=4)
        for p in o.data.vertices:
            c = p.co
            p.co = c * (1 + .38 * K.fbm(c.x * 1.5 + k * 9 + seed, c.y * 1.5, c.z * 1.5, 4))
        shapes.append(o.data)
        bpy.data.objects.remove(o)
    P = []
    for i in range(n):
        o = K.link(bpy.data.objects.new("sm", shapes[i % 5]))
        P.append((o, (i + rnd.uniform(0, .8)) / n, rnd.uniform(0, 2 * PI), rnd.uniform(.3, 1), rnd.uniform(-1, 1)))
    return P


def smoke_move(P, at, t, r=.2, h=6., speed=.22, spread=1.6, wind=(0, 0), seed=0.):
    """A jet from the mouth `at` (radius r): fast and thin at first, billowing above."""
    for o, ph, a, w, s in P:
        q = (ph + t * speed) % 1.
        z = h * q ** .8
        g = r * (.62 + (spread * 2.4) * q ** 1.1)
        off = g * .50 * w
        sw = .35 * r * math.sin(3 * q * PI - t * 1.7 + seed) * (1 + 4 * q)
        o.location = (at[0] + off * math.cos(a + 2.2 * q) + sw + wind[0] * q * q * h, at[1] + off * math.sin(a + 2.2 * q) + wind[1] * q * q * h, at[2] + z)
        k = g * (.75 + .35 * w) * min(1, (1 - q) * 5) * min(1, .55 + q * 12)
        o.scale = (k, k, k * 1.12)
        o.rotation_euler = (a + s * t * .8, s * 2 + t * .6 * s, a * 2)


def embers(n, box, seed=1, col=(1, .32, .03), size=(.006, .02), es=9.):
    """Glowing mineral sparks. Returns [(object, place, phase, speed)]."""
    rnd = random.Random(seed)
    m = K.pbr("emb%d" % seed, col, .4, emit=col, es=es)
    b = K.prim("ico_sphere", "em", m, None, subdivisions=2)
    out = []
    for i in range(n):
        o = b if i == 0 else K.link(bpy.data.objects.new("em", b.data))
        s = rnd.uniform(*size)
        o.scale = (s,) * 3
        out.append((o, Vector([rnd.uniform(*q) for q in box]), rnd.uniform(0, 7), rnd.uniform(.5, 1.4)))
    return out


def ember_move(E, t, box, rise=.35, sway=.10):
    z0, z1 = box[2]
    for o, p, ph, v in E:
        z = z0 + (p.z - z0 + rise * v * t) % (z1 - z0)
        o.location = (p.x + sway * math.sin(t * v + ph), p.y + sway * math.cos(t * .8 * v + ph), z)


def ground(seed=3., size=(60, 60), n=230, col=(.040, .030, .030), col2=(.20, .07, .018), hot=0., amp=1., flat=0.):
    """Lava floor with rust and pebbly ridges."""
    m = rock("vg", hot, col, col2)

    def h(x, y):
        r = math.hypot(x, y)
        k = 1 if not flat else min(1, max(.12, (r - flat) / flat))
        return amp * k * (.55 * K.fbm(x * .16, y * .16, seed) + .16 * abs(K.fbm(x * .8, y * .8, seed + 2)) + .05 * K.fbm(x * 2.6, y * 2.6, seed + 5, 4))
    return K.terrain("vg", m, size, n, h), h


def soldier(s=1.):
    """A toy soldier of lead, 1 unit tall, standing on a round foot. Melt it with melt()."""
    R = K.empty("soldier")
    lead = K.pbr("lead", (.52, .54, .60), .16, 1., bump=.05, bscale=12)
    red, blue, brs, skin, blk = (K.pbr("so_r", (.75, .02, .02), .3, .55, coat=.6), K.pbr("so_b", (.02, .07, .40), .3, .55, coat=.6), K.pbr("so_g", (1, .66, .2), .2, 1.),
                                 K.pbr("so_s", (.85, .52, .36), .35, .2, coat=.4), K.pbr("so_k", (.012, .012, .016), .3, .2, coat=.6))
    P = lambda *a, **k: K.prim(*a, parent=R, **k)
    P("cylinder", "b", lead, loc=(0, 0, .03), radius=.20, depth=.06, vertices=64, bevel=.015)
    for q in (-1, 1):
        P("cylinder", "l", blue, loc=(q * .055, 0, .20), radius=.048, depth=.30, vertices=32)
        P("uv_sphere", "f", blk, loc=(q * .06, -.035, .075), scale=(.05, .085, .035), segments=32, ring_count=20)
        K.tube("ar", [(q * .115, 0, .60), (q * .165, -.02, .50), (q * .14, -.06, .39)], .035, red, R)
        P("uv_sphere", "h", skin, loc=(q * .135, -.07, .365), scale=(.036,) * 3, segments=24, ring_count=16)
        P("cylinder", "ep", brs, loc=(q * .115, 0, .635), radius=.05, depth=.025, vertices=32, bevel=.008)
        P("uv_sphere", "ey", blk, loc=(q * .036, -.088, .745), scale=(.012, .008, .017), segments=16, ring_count=12)
    P("uv_sphere", "t", red, loc=(0, 0, .48), scale=(.115, .085, .19), segments=48, ring_count=32)
    P("torus", "bl", brs, loc=(0, 0, .38), major_radius=.092, minor_radius=.014, major_segments=48)
    for k in range(4):
        P("uv_sphere", "bt", brs, loc=(0, -.088 + .006 * abs(k - 1), .44 + .055 * k), scale=(.011,) * 3, segments=16, ring_count=10)
    P("uv_sphere", "hd", skin, loc=(0, 0, .74), scale=(.088, .088, .095), segments=48, ring_count=32)
    P("cylinder", "cap", blk, loc=(0, 0, .885), radius=.082, depth=.17, vertices=48, bevel=.02)
    P("cylinder", "vs", blk, loc=(0, -.05, .81), radius=.075, depth=.012, vertices=40)
    P("uv_sphere", "pl", red, loc=(0, -.06, .985), scale=(.022, .022, .045), segments=24, ring_count=16)
    K.tube("ms", [(-.05, -.088, .712), (-.02, -.094, .722), (0, -.094, .716), (.02, -.094, .722), (.05, -.088, .712)], .009, blk, R)
    o, r = K.fuse(R)
    R.scale = (s,) * 3
    R["paint"] = [c for m in (red, blue, skin, blk, brs) for c in m.node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value[:3]]
    return R, o, r


def melt(so, k, t=0., only_head=False, side=.6):
    """k 0 whole .. 1 a puddle with a hat. The top goes soft first."""
    R, o, r = so
    p, g = list(R["paint"]), min(1, max(0, (k - .30) / .50))      # the paint burns off: bare metal shows
    for i, n in enumerate(("so_r", "so_b", "so_s", "so_k", "so_g")):
        b = bpy.data.materials[n].node_tree.nodes["Principled BSDF"].inputs
        b["Base Color"].default_value = (*[K.lerp(c, l, g * (.92 if n != "so_r" else .7)) for c, l in zip(p[3 * i:3 * i + 3], (.50, .52, .57))], 1)
        b["Metallic"].default_value, b["Roughness"].default_value = K.lerp(.4, 1, g), K.lerp(.3, .14, g)
    v = r.copy()
    z = r[:, 2]
    soft = np.clip((k * 1.9 - (1 - z)) / .75, 0, 1) if not only_head else np.clip((k * 1.5 - (1 - z) * 2.4), 0, 1)
    soft = soft * soft * (3 - 2 * soft)
    lean = np.cumsum(np.zeros(1))[0] + side * k * np.clip(z - .25, 0, 1) ** 1.8 * 1.1
    v[:, 0] += lean + .012 * np.sin(z * 22 + t * 3) * soft
    v[:, 1] -= .25 * k * np.clip(z - .35, 0, 1) ** 1.5
    v[:, 2] = z - soft * (z - .06) * (.62 if not only_head else .40) * k - .55 * k * np.clip(z - .45, 0, 1) ** 1.6
    w = 1 + soft * k * .75
    v[:, 0] = v[:, 0] + r[:, 0] * (w - 1)
    v[:, 1] = v[:, 1] + r[:, 1] * (w - 1)
    d = K.noise.noise
    q = np.array([d(Vector((a * 14, b * 14, c * 3 - t * .5))) for a, b, c in r[::1]]) if k > .02 and len(r) < 30000 else 0
    v[:, 2] -= .10 * soft * k * np.clip(q, 0, 1) if np.ndim(q) else 0
    o.data.vertices.foreach_set("co", v.astype(np.float32).ravel())
    o.data.update()


def drops(n, mat):
    """Falling beads of metal: [(object, delay)]."""
    return [(K.prim("uv_sphere", "dr", mat, None, segments=28, ring_count=20), i / n) for i in range(n)]


def drop_move(D, at, floor, t, period=1.6, size=.03, t0=0.):
    for o, ph in D:
        q = ((t - t0) / period - ph)
        o.hide_render = q < 0
        q %= 1.
        grow = min(1, q / .45)
        f = max(0, q - .45) / .55
        z = at[2] - .05 * grow - (at[2] - floor) * f ** 1.6
        o.location = (at[0] + .004 * math.sin(ph * 40), at[1], max(floor, z))
        s = size * grow
        o.scale = (s * (1 - .25 * min(1, f * 3)), s * (1 - .25 * min(1, f * 3)), s * (1.25 + .5 * min(1, f * 3)))


def walker(legs=6):
    """«السلطعون»: the walking machine. A round turquoise body with a glass dome, six brass legs and two lamps on stalks. Faces -y, dome centre at z 1.55."""
    R = K.empty("walker")
    B = K.empty("w_body", (0, 0, 1.15), R)
    tq, cr, brs, dk, red = (K.pbr("w_t", (.0, .42, .40), .28, coat=.8), K.pbr("w_c", (.92, .80, .55), .35, coat=.5), K.pbr("w_b", (.95, .58, .17), .22, 1.),
                            K.pbr("w_d", (.015, .02, .028), .35, coat=.5), K.pbr("w_r", (.85, .05, .02), .3, coat=.6))
    K.prim("uv_sphere", "hull", tq, B, loc=(0, 0, -.18), scale=(1.45, 1.25, .62), segments=96, ring_count=48)
    K.prim("torus", "rim", cr, B, loc=(0, 0, .06), major_radius=1.18, minor_radius=.10, major_segments=96, minor_segments=24).scale = (1.08, .95, 1)
    for k in range(18):
        a = 2 * PI * k / 18
        K.prim("cylinder", "rv", brs, B, loc=(1.28 * math.cos(a), 1.13 * math.sin(a), .10), rot=(0, 0, 0), radius=.035, depth=.08, vertices=6)
    g = K.pbr("w_g", (.75, .95, 1.), .02, coat=1., alpha=.10)
    d = K.prim("uv_sphere", "dome", g, B, loc=(0, 0, .10), scale=(1.12, 1.0, 1.25), segments=96, ring_count=64)
    K.keep(d, lambda c: c.z > -.05)
    d.visible_shadow = False
    K.prim("cylinder", "deck", K.pbr("w_f", (.16, .07, .03), .5, coat=.3), B, loc=(0, 0, .03), radius=1.08, depth=.05, vertices=72)
    L = []
    for k in range(legs):
        s = 1 if k < legs // 2 else -1
        i = k % (legs // 2)
        a = (-.75 + .75 * i)
        hip = K.empty("hip%d" % k, (s * 1.12, a, -.26), B)
        U = K.empty("ul%d" % k, (0, 0, 0), hip)
        K.prim("uv_sphere", "hj", dk, U, scale=(.15,) * 3, segments=32, ring_count=20)
        K.tube("up", [(0, 0, 0), (s * .45, 0, .30), (s * .95, 0, .28)], .085, tq, U, (1.2, 1, .8))
        F = K.empty("fl%d" % k, (s * .95, 0, .28), U)
        K.prim("uv_sphere", "kj", brs, F, scale=(.12,) * 3, segments=32, ring_count=20)
        K.tube("lo", [(0, 0, 0), (s * .28, 0, -.55), (s * .20, 0, -1.22)], .070, cr, F, (1.1, .8, .35))
        K.prim("uv_sphere", "ft", red, F, loc=(s * .20, 0, -1.20), scale=(.075, .075, .05), segments=24, ring_count=16)
        L.append((U, F, s, i))
    lamps = []
    for s in (-1, 1):
        K.tube("st", [(s * .55, -.95, .05), (s * .72, -1.25, .55), (s * .62, -1.35, .95)], .035, brs, B)
        E = K.empty("lamp%d" % s, (s * .62, -1.38, .98), B)
        K.prim("uv_sphere", "ls", red, E, scale=(.16, .15, .16), segments=40, ring_count=24)
        K.prim("uv_sphere", "le", K.pbr("w_l%d" % s, (1, .9, .7), .1, emit=(1, .82, .5), es=.7), E, loc=(0, -.07, 0), scale=(.125, .11, .125), segments=40, ring_count=24)
        sp = K.light("SPOT", (0, -.2, 0), 260, (1, .84, .6), .06, None, E, 46, .5)
        sp.rotation_euler = (PI / 2, 0, 0)
        sp.visible_camera = False
        lamps.append((E, sp))
    K.prim("cylinder", "dash", dk, B, loc=(0, -.62, .22), rot=(-.5, 0, 0), radius=.30, depth=.10, vertices=48, bevel=.02).scale = (1.5, .55, 1)
    return dict(root=R, body=B, legs=L, lamps=lamps, dome=d)


def walk(W, t, speed=1., crouch=0., lift=.42):
    """Six-legged gait; the body bobs and rolls a little."""
    for k, (U, F, s, i) in enumerate(W["legs"]):
        ph = 2 * PI * (t * speed * .9) + (PI if (i + (s > 0)) % 2 else 0)
        up = max(0, math.sin(ph)) if speed else 0
        fw = math.cos(ph) if speed else 0
        U.rotation_euler = (0, -s * (lift * up - .32 * crouch), s * .30 * fw + s * (-.35 + .35 * i))
        F.rotation_euler = (0, s * (.32 * up - .55 * crouch), 0)
    W["body"].location.z = 1.15 - .34 * crouch + (.035 * abs(math.sin(2 * PI * t * speed * .9)) if speed else .01 * math.sin(t * 1.7))
    W["body"].rotation_euler = ((.015 * math.sin(t * 3), .02 * math.sin(2 * PI * t * speed * .9), 0) if speed else (.006 * math.sin(t), .008 * math.sin(t * 1.3), 0))


def glow(name, col, strength, loc, scale):
    """A far soft light in the water: a round gradient on an unseen board that faces the camera side (-y)."""
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    nt = m.node_tree
    nt.nodes.clear()
    N, L = nt.nodes.new, nt.links.new
    out, add, tr, em, tc, gr, mr, mu = (N("ShaderNodeOutputMaterial"), N("ShaderNodeAddShader"), N("ShaderNodeBsdfTransparent"), N("ShaderNodeEmission"), N("ShaderNodeTexCoord"),
                                        N("ShaderNodeTexGradient"), N("ShaderNodeMapRange"), N("ShaderNodeMath"))
    em.inputs[0].default_value = (*col, 1)
    gr.gradient_type = "SPHERICAL"
    mr.interpolation_type = "SMOOTHERSTEP"
    mu.operation, mu.inputs[1].default_value = "MULTIPLY", strength
    for a, b in ((tc.outputs["Object"], gr.inputs[0]), (gr.outputs[1], mr.inputs[0]), (mr.outputs[0], mu.inputs[0]), (mu.outputs[0], em.inputs[1]),
                 (tr.outputs[0], add.inputs[0]), (em.outputs[0], add.inputs[1]), (add.outputs[0], out.inputs[0])):
        L(a, b)
    o = K.mesh(name, [(-1, 0, -1), (1, 0, -1), (1, 0, 1), (-1, 0, 1)], [(0, 1, 2, 3)], m, None, smooth=False, loc=loc)
    o.scale = (scale[0], 1, scale[2])
    return o


def stow(W):
    """Fold the lamps away for shots through the dome."""
    for o in W["body"].children_recursive:
        if o.name.startswith(("lamp", "ls", "le", "st")) or o.type == "LIGHT":
            o.hide_render = True
