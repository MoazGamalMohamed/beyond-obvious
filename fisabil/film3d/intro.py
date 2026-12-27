"""INTRO: the channel's introduction (pinned trailer). The viewer is the guest who knocks on Ziad and Burghi's door.

Lines: 0 B who is at the door, 1 Z our guest, 2 B does he bite, 3 Z he loves asking, like us, 4 Z welcome, 5 B I am Burghi, the prettiest, 6 Z you are now on the path of knowledge,
7 Z down to the bottom of the sea, 8 B there, dinner is you, [glimpses of the films], 9 Z riddles of the scientists, 15 Z with Proton and Electron we laugh and understand,
16 B and we escape from danger, 17 Z and we tell what really happened, 10 B what if, 18 Z from the lab, the newest research, 19 B I challenge you, who is the liar,
20 Z we build the highest towers, 21 Z and at the frontier of science, 22 B we smash the impossible, 11 Z every day we open the doors, 12 B and I close them, fast,
23 Z except this door, 24 Z behind it are our courses, from zero, 25 Z [the names of the courses], 26 Z and more to come, 27 B and I am the first of the class, 28 Z because you are alone in the class, 13 Z your place is here, come on, subscribe,
14 B the guest is here, so who is at the door?
Knocks: k[0] the guest, k[1] somebody else, k[2] the last one (cut to the end card: it was Proton and Electron).
The survey of the shows (s_films .. s_frontier) and of the courses (s_courses) is cut from finished films, shorts and lectures (intro_cut.py); everything else is drawn here.
"""
import math
import os
import random

try:
    import bpy
    import cast as C
    import kit as K
    import m001_knock as M
    from m001_knock import HANG, NOW, cam, hands, live
    from mathutils import Matrix, Vector
    seg, ease, lerp = K.seg, K.ease, K.lerp
    WIN = os.path.join(K.HERE, "jobs", "INTRO", "win")
    IMG = os.path.join(K.HERE, "img")
except ImportError:            # intro_cut.py reads the shot times outside Blender
    live, HANG = (lambda f: f), (0, 0)
PI = math.pi
TITLE = ""
SOURCES = []
R0 = .80                                                 # the round door's radius
ZC = 1.45                                                # height of its middle
COLS = {"teal": (.0, .30, .34), "orange": (.85, .20, .015), "yellow": (.95, .50, .03), "blue": (.015, .12, .50), "red": (.62, .035, .02)}
FULL = ("s_snap",)


def shots(T):
    w, k = T.w, T.k
    return [dict(t0=0, f=live(s_front)), dict(t0=w(3) - .22, f=live(s_ask)), dict(t0=w(4) - .25, f=live(s_hello)), dict(t0=w(6) - .28, f=live(s_through)),
            dict(t0=w(8) - .16, f=live(s_snap)), dict(t0=T.we(8) + .22, f=live(s_films)), dict(t0=w(9) - .18, f=live(s_cases)), dict(t0=w(15) - .16, f=live(s_pair)),
            dict(t0=w(16) - .16, f=live(s_danger)), dict(t0=w(17) - .16, f=live(s_true)), dict(t0=w(10) - .16, f=live(s_shorts)),
            dict(t0=w(18) - .16, f=live(s_lab)), dict(t0=w(19) - .16, f=live(s_riddle)), dict(t0=w(20) - .16, f=live(s_build)),
            dict(t0=w(21) - .16, f=live(s_frontier)),
            dict(t0=w(11) - .18, f=live(s_doors)), dict(t0=w(12) - .30, f=live(s_slam)),
            dict(t0=w(23) - .25, f=live(s_except)), dict(t0=w(25) - .16, f=live(s_courses)), dict(t0=w(27) - .22, f=live(s_class)), dict(t0=w(13) - .25, f=live(s_seat)),
            dict(t0=k[1][0] - .30, f=live(s_who)), dict(t0=k[2][0], f=live(s_end))]


# ---------- helpers ----------
def smile(z, s=1., wide=.5):
    """Mouth corners up (s 0..1) and apart."""
    for sd, q in (("L", 1), ("R", -1)):
        z.pose.bones["ACT-Lips_Corner." + sd].location = (-q * .012 * wide, .030 * s, 0)


def gaze(z, at, yaw=0., far=.42):
    """Ziad's eyes on a point of the world (the lens, mostly); never further than `far` from where the head points (else the pupils roll out of sight)."""
    bpy.context.view_layer.update()
    b = z.pose.bones["MSTR-TGT-Eyes"]
    eye = Vector((0, -.10, 1.63))
    d = (z.matrix_world.inverted() @ Vector(at) - eye).normalized()
    h = Vector((math.sin(1.5 * yaw), -math.cos(1.5 * yaw), 0))
    w = h.angle(d)
    if w > far:
        d = h.slerp(d, far / w)
    b.matrix = Matrix.Translation(eye + d * 1.1) @ b.matrix.to_3x3().to_4x4()


def lens():
    return bpy.context.scene.camera.location


def frame_pic(name, w, h, loc, es=1.5, turn=0.):
    """An upright screen that looks to +y and shines with a picture; returns (object, image)."""
    m = bpy.data.materials.new("scr")
    m.use_nodes = True
    N, L = m.node_tree.nodes, m.node_tree.links.new
    N.clear()
    o, e, t = N.new("ShaderNodeOutputMaterial"), N.new("ShaderNodeEmission"), N.new("ShaderNodeTexImage")
    t.image = bpy.data.images.load(name)
    t.extension = "EXTEND"
    e.inputs[1].default_value = es
    L(t.outputs[0], e.inputs[0])
    L(e.outputs[0], o.inputs[0])
    q = K.mesh("scr", [(w / 2, 0, -h / 2), (-w / 2, 0, -h / 2), (-w / 2, 0, h / 2), (w / 2, 0, h / 2)], [(0, 1, 2, 3)], m, None, False, loc)
    uv = q.data.uv_layers.new(name="UVMap")
    for i, c in enumerate(((0, 0), (1, 0), (1, 1), (0, 1))):
        uv.data[i].uv = c
    q.rotation_euler = (0, 0, turn)
    return q, t.image


def clip(im, name, t):
    """Show the picture of clip `name` for time t (12 pictures a second)."""
    n = len([f for f in os.listdir(WIN) if f.startswith(name + "_")])
    im.filepath = os.path.join(WIN, "%s_%03d.jpg" % (name, max(0, min(n - 1, int(t * 12)))))
    im.reload()


def tile(w, top, col, x=0., y=0.):
    """A piece of wall with a round hole for a door: w wide, from the floor to `top`."""
    hw = w / 2
    an = [i * PI / 48 for i in range(96)] + [math.atan2(top - ZC, hw), PI - math.atan2(top - ZC, hw), PI + math.atan2(ZC, hw), 2 * PI - math.atan2(ZC, hw)]
    an = sorted(set(round(a, 6) for a in an))
    v, n = [], len(an)
    for ring in range(4):
        for a in an:
            c, s = math.cos(a), math.sin(a)
            far = min(hw / abs(c) if abs(c) > 1e-6 else 99, ((top - ZC) if s > 0 else ZC) / abs(s) if abs(s) > 1e-6 else 99)
            r = lerp(R0, far, (0, .12, .5, 1)[ring])
            v.append((r * c, 0, ZC + r * s))
    f = [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for j in range(3) for i in range(n)]
    return K.mesh("tile", v, f, K.pbr("t_wall", col, .45, bump=.10, bscale=3, coat=.3), None, True, (x, y, 0))


def door(col, x=0., y=0.):
    """A round hatch that looks to +y and swings away from us (to -y), hinge on the left of the picture. A porthole at eye height."""
    R = K.empty("dr", (x, y, ZC))
    stl = K.pbr("d_st", (.42, .45, .48), .30, 1., bump=.06, bscale=16)
    brass = K.pbr("d_br", (.95, .60, .18), .24, 1.)
    paint = K.pbr("d_pt", col, .32, coat=.7, bump=.05, bscale=5)
    red = K.pbr("d_rd", (.85, .03, .02), .28, coat=.8)
    K.prim("torus", "d_ring", stl, R, loc=(0, .03, 0), rot=(PI / 2, 0, 0), major_radius=R0 + .05, minor_radius=.105, major_segments=128, minor_segments=24)
    for k in range(16):
        a = (k + .5) * PI / 8
        K.prim("cylinder", "d_bolt", brass, R, loc=((R0 + .05) * math.cos(a), .135, (R0 + .05) * math.sin(a)), rot=(PI / 2, 0, 0), radius=.034, depth=.05, vertices=6)
    H = K.empty("d_hinge", (R0 - .02, -.06, 0), R)
    P = K.empty("d_leaf", (-(R0 - .02), 0, 0), H)
    leaf = K.prim("cylinder", "d_plate", paint, P, rot=(PI / 2, 0, 0), radius=R0 - .05, depth=.10, vertices=128)
    cut = K.prim("cylinder", "d_cut", paint, P, loc=(0, 0, .22), rot=(PI / 2, 0, 0), radius=.25, depth=.6, vertices=96)
    b = leaf.modifiers.new("cut", "BOOLEAN")
    b.object, b.operation = cut, "DIFFERENCE"
    leaf.modifiers.move(len(leaf.modifiers) - 1, 0)
    cut.hide_render = True
    K.prim("torus", "d_rim", stl, P, loc=(0, .05, 0), rot=(PI / 2, 0, 0), major_radius=R0 - .09, minor_radius=.035, major_segments=128)
    K.prim("torus", "d_port", brass, P, loc=(0, .05, .22), rot=(PI / 2, 0, 0), major_radius=.262, minor_radius=.036, major_segments=96, minor_segments=20)
    K.prim("torus", "d_port2", brass, P, loc=(0, -.05, .22), rot=(PI / 2, 0, 0), major_radius=.262, minor_radius=.03, major_segments=96)
    for k in range(10):
        a = k * PI / 5
        K.prim("uv_sphere", "d_pb", stl, P, loc=(.262 * math.cos(a), .088, .22 + .262 * math.sin(a)), scale=(.016,) * 3, segments=12, ring_count=8)
    for k in range(20):
        a = (k + .5) * PI / 10
        K.prim("uv_sphere", "d_rv", brass, P, loc=(.635 * math.cos(a), .055, .635 * math.sin(a)), scale=(.024, .016, .024), segments=14, ring_count=8)
    W = K.empty("d_wheel2", (0, .16, -.34), P)
    K.prim("torus", "w_r", red, W, rot=(PI / 2, 0, 0), major_radius=.19, minor_radius=.026, major_segments=72, minor_segments=20)
    K.prim("cylinder", "w_h", brass, W, rot=(PI / 2, 0, 0), radius=.048, depth=.08, vertices=40, bevel=.012)
    K.prim("cylinder", "w_s", stl, W, loc=(0, -.07, 0), rot=(PI / 2, 0, 0), radius=.03, depth=.14)
    for k in range(3):
        a = k * 2 * PI / 3 + .3
        K.tube("w_k", [(0, 0, 0), (.19 * math.cos(a), 0, .19 * math.sin(a))], .018, red, W)
    return dict(root=R, hinge=H, leaf=P, wheel=W, y=y)


def bump(D, t, hits, amp=1.):
    """The leaf jumps a little at every knock."""
    d = sum(math.exp(-12 * (t - h)) * math.cos((t - h) * 60) for h in hits if t >= h) * amp
    D["root"].location.y = D["y"] - .022 * d
    D["root"].rotation_euler = (0, .006 * d, 0)
    return d


def sign(y=0.):
    """The brass sign over the door: the channel's name."""
    q, im = frame_pic(os.path.join(IMG, "intro_sign.png"), 2.20, .55, (0, y + .10, 2.78))
    m = q.data.materials[0]
    N, L = m.node_tree.nodes, m.node_tree.links.new
    p = N.new("ShaderNodeBsdfPrincipled")
    tx = next(n for n in N if n.type == "TEX_IMAGE")
    out = next(n for n in N if n.type == "OUTPUT_MATERIAL")
    L(tx.outputs[0], p.inputs["Base Color"])
    L(tx.outputs[0], p.inputs["Emission Color"])
    p.inputs["Emission Strength"].default_value = .32
    p.inputs["Roughness"].default_value = .62
    p.inputs["Specular IOR Level"].default_value = .25
    L(p.outputs[0], out.inputs[0])
    br = K.pbr("s_br", (.95, .60, .18), .25, 1.)
    K.prim("cube", "s_back", br, None, loc=(0, y + .045, 2.78), scale=(1.15, .04, .325), bevel=.03, size=2)
    for x in (-1.06, 1.06):
        K.prim("uv_sphere", "s_rv", br, None, loc=(x, y + .11, 2.78), scale=(.03, .02, .03), segments=16, ring_count=10)


def outside(D_col="teal", name=True):
    """The way to the door: an orange wall, coloured pipes, the sign, warm lamps. The guest stands on +y."""
    y = 2.36
    tile(9, 4.2, (.62, .17, .035), 0, y)
    D = door(COLS[D_col], 0, y)
    if name:
        sign(y)
    fl = K.pbr("o_fl", (.05, .06, .075), .28, bump=.12, bscale=20, coat=.5)
    K.prim("cube", "o_floor", fl, None, loc=(0, y + 4, -.05), scale=(5, 4, .05), size=2)
    cream = K.pbr("o_cr", (.82, .66, .42), .45)
    K.prim("cube", "o_skirt", cream, None, loc=(0, y + .04, .10), scale=(5, .05, .10), bevel=.02, size=2)
    for x, c in ((1.52, "teal"), (1.72, "yellow"), (1.92, "red"), (-1.52, "yellow"), (-1.72, "teal")):
        m = K.pbr("o_p", COLS[c], .3, coat=.5)
        K.tube("o_pipe", [(x, y + .10, .2), (x, y + .10, 3.0), (x * 1.04, y + .14, 4.3)], .062, m)
        for z in (.7, 2.2):
            K.prim("torus", "o_cl", cream, None, loc=(x, y + .10, z), major_radius=.066, minor_radius=.018, major_segments=32)
    bulb = K.pbr("o_bu", (1, .85, .6), .3, emit=(1, .74, .40), es=7)
    for x in (-1.22, 1.22):
        K.prim("cylinder", "o_lb", cream, None, loc=(x, y + .09, 2.02), rot=(PI / 2, 0, 0), radius=.10, depth=.10, vertices=40, bevel=.02)
        K.prim("uv_sphere", "o_l", bulb, None, loc=(x, y + .19, 2.02), scale=(.075,) * 3, segments=24, ring_count=16)
        K.light("POINT", (x, y + .42, 2.02), 16, (1, .74, .44), .08)
    K.light("AREA", (2.2, y + 3.6, 3.6), 170, (1, .90, .78), 1.8, (0, y, 1.6))
    K.light("AREA", (-2.8, y + 2.6, 1.6), 46, (.55, .78, 1), 1.5, (0, y, 1.4))
    return D


def open_wall():
    """Take the inner hatch and the wall behind it away: the new door stands there."""
    for o in list(bpy.data.objects["door"].children_recursive):
        o.hide_render = True
    K.keep(bpy.data.objects["c_shell"], lambda c: not (c.y > 0 and abs(c.x) < 1.1 and .40 < c.z < 2.6))
    K.prim("cylinder", "tun", K.pbr("tun", (.82, .66, .42), .4), None, loc=(0, 2.19, ZC), rot=(PI / 2, 0, 0), radius=R0, depth=.34, vertices=128, end_fill_type="NOTHING")


JC = [(1, .42, .05), (.05, .75, 1), (.10, 1, .62), (1, .62, .10), (.12, .42, 1)]


def sea(bright=1.):
    """The bright blue sea behind the round window: soft light from above and slow glowing jellyfish (amber, cyan, green, blue)."""
    K.world((.010, .085, .20), .9)
    K.Fog(7, 27, (.012 * bright, .115 * bright, .27 * bright), .45)
    rnd = random.Random(8)
    J = []
    for i, (p, s) in enumerate((((-.75, -5.4, 1.35), .20), ((.95, -6.6, 2.35), .27), ((.10, -9.5, 2.9), .42), ((-2.3, -9.0, 2.6), .40), ((2.6, -10.5, .8), .48), ((-1.4, -13, .6), .60), ((4.4, -14, 3.6), .70), ((-5.2, -15, 3.4), .8))):
        J.append((C.jelly("j%d" % i, JC[i % 5], s, i + 3), Vector(p), rnd.uniform(0, 6)))
    m = K.beam_mat("shaft", (.35, .80, 1), .30, 1.5)
    for x, y, r in ((-4, -13, 1.2), (.5, -15, 1.6), (4.5, -12, 1.1)):
        o = K.prim("cone", "sh", m, None, loc=(x, y, 4.5), rot=(.10, .22, 0), radius1=r * 1.7, radius2=r * .6, depth=16, vertices=48, end_fill_type="NOTHING")
        o.visible_shadow = o.visible_diffuse = o.visible_glossy = False
        o.modifiers.clear()
    return J


def swim(J, t):
    for j, p, ph in J:
        C.pulse(j, t, ph)
        j[0].location = p + Vector((.16 * math.sin(t * .5 + ph), 0, .10 * math.sin(t * .8 + ph) + .05 * t))
        j[0].rotation_euler = (.16 * math.sin(t * .6 + ph), .20 * math.cos(t * .5 + ph), 0)


def room():
    """The cabin seen from the door: the round window with the blue sea is behind our heroes."""
    c = C.cabin()
    c["sea"].data.energy, c["sea"].data.color = 60, (.25, .72, 1)
    J = sea()
    K.light("AREA", (1.35, 1.75, 2.35), 62, (1, .87, .72), .9, (0, .1, 1.45))
    K.light("AREA", (-1.5, 1.5, 1.7), 20, (.75, .88, 1), .8, (0, .1, 1.35))
    return c, J


def heroes(zx=.36, bx=-.44, zy=-.10, by=.05, zr=0., br=0.):
    """Both look to the door (+y). In the picture Ziad is on the left when zx > 0."""
    z = C.ziad((zx, zy, 0), PI + zr)
    b = C.robot()
    b.location, b.rotation_euler, b.scale = (bx, by, .02), (0, 0, PI + br), (.88,) * 3
    return z, b


def palm(z, L=(0., None), R=(0., None), chest=0.):
    """Call after hands(): turn a palm round its own fingers, (how much, angle): K.arms alone only knows palms that look down.
    chest 0..1: the left hand lies on the heart, fingers up and across."""
    P = z.pose.bones
    for sd, k, (u, a) in (("L", 1, L), ("R", -1, R)):
        b = P["IK-MSTR-Wrist." + sd]
        M0, Ti = K.WREST[sd]
        if u > 0:
            M = b.matrix.copy()
            A = M @ (Ti @ M0).inverted()                   # where the T-pose hand has gone
            b.matrix = A @ Matrix.Rotation(a * u, 4, "X") @ Ti @ M0
            bpy.context.view_layer.update()
        if chest > 0 and sd == "L":
            f = Vector((-.76, -.06, .65)).normalized()     # fingers; the back of the hand looks at the guest
            n = Vector((-.05, -1, .12))
            n = (n - f * n.dot(f)).normalized()
            m = n.cross(f)
            Q = Matrix(((f.x, m.x, n.x), (f.y, m.y, n.y), (f.z, m.z, n.z)))
            A = b.matrix @ (Ti @ M0).inverted()
            q = A.to_quaternion().slerp(Q.to_quaternion(), chest)
            b.matrix = Matrix.Translation(A.to_translation().lerp(Vector(ONHEART), chest)) @ q.to_matrix().to_4x4() @ Ti @ M0
            bpy.context.view_layer.update()


REST = HANG
ONHEART = (.17, -.235, 1.20)
WAVE = ((.46, -.30, 1.66, -1.35, .15), REST[1])
HEART = ((.09, -.25, 1.28, .10, 1.45), REST[1])
OPEN = ((.52, -.34, 1.16, .05, .75), (-.52, -.34, 1.16, .05, .75))
SEAT = ((.32, -.48, 1.10, .30, 1.15), REST[1])
CALM = ((.40, -.42, 1.24, .05, 1.0), REST[1])
UP = ((.36, -.30, 1.40, -1.1, .3), (-.36, -.30, 1.40, -1.1, .3))


# ---------- shots ----------
def s_front(S, T):
    """Three knocks. Two big eyes rise in the porthole; the wheel spins, the door swings open, we glide in and Burghi inspects us."""
    c, J = room()
    open_wall()
    D = outside()
    z, b = heroes(.62, 0, -.55, 1.97, -.20)             # Ziad on the left of the picture, as in every later shot
    peep = K.light("POINT", (.0, 2.12, 2.02), 5, (1, .86, .66), .06)
    w = T.w
    up = w(0) - .10
    op = T.we(1) - .10
    into = w(2) - .55

    def anim(t, lt, u):
        swim(J, t)
        bump(D, t, T.k[0])
        rise = ease(seg(t, up - .45, up))
        down = ease(seg(t, op - .15, op + .12))
        near = ease(seg(t, into, into + .55))
        amp = T.amp(t, "B")
        if t < op + .15:                                  # behind the closed door, on tiptoe
            b.location = (0, 1.96, lerp(.02, .515, rise * (1 - down)))
            q = ease(seg(t, w(1) - .05, w(1) + .25)) * (1 - ease(seg(t, op - .5, op - .2)))
            dart = .8 * math.sin((t - up) * 5.5) * seg(t, up, up + .1) * (1 - ease(seg(t, w(0) + .4, w(0) + .7)))
            C.act(t, amp, look=(lerp(dart, .9, q), .1), wide=lerp(.9, .25, q), brow=-1, yaw=.55 * q, blink=t - up - .35, shake=1 - q)
        else:                                             # face to face with the guest
            b.location = (.02, lerp(1.02, 1.20, near), .02)
            sn = math.sin((t - into) * 3.1)
            C.act(t, amp, look=(.35 * sn * near, .35), wide=lerp(.5, 1, near), brow=lerp(-.2, -.7, near), yaw=-.10 * sn, tilt=.24 * math.sin((t - into) * 2.2) * near, nod=-.10 * near, arms=(.35, .35), blink=t - w(2) - .55)
        hands(z, REST, REST)
        K.face(z, brows=.5, lids=.1, jaw=T.amp(t, "Z"), yaw=.10, pitch=-.02, blink=t - op - 1.)
        smile(z, .8, .6)
        spin = ease(seg(t, op - .75, op + .05))
        D["wheel"].rotation_euler = (0, 6.5 * spin, 0)
        s = seg(t, op, op + .75)
        D["hinge"].rotation_euler = (0, 0, 1.95 * (1 - (1 - s) ** 3) + .05 * math.sin(s * 9) * (1 - s) * (s > 0))
        a = ease(seg(t, 0, op))
        g = ease(seg(t, op + .10, into + .45))
        x = lerp(lerp(-.55, -.12, a), .0, g)
        y = lerp(lerp(5.95, 4.75, a), 2.30, g)
        zc = lerp(lerp(1.62, 1.66, a), 1.40, g)
        cam((x, y, zc), (lerp(0, .02, g), lerp(2.3, 1.0, g), lerp(lerp(1.93, 1.80, a), 1.19, g)), lerp(lerp(26, 28, a), 27, g))
        gaze(z, lens())
    return anim


def s_ask(S, T):
    """No! He loves questions. Like us."""
    c, J = room()
    z, b = heroes(.26, -.52, -.05, .05)
    like = T.w(3, -1)

    def anim(t, lt, u):
        swim(J, t)
        C.knock(c, t, [])
        k = ease(seg(t, like - .25, like + .1))
        e = ease(seg(lt, .0, .46))
        no = math.sin(lt * 13) * math.exp(-3.2 * lt) * .16
        C.act(t, 0, look=(lerp(-.9, -.1, k), .45 - .2 * k), wide=.45 * (1 - k) + .15, brow=lerp(-.6, -.25, k), yaw=lerp(-.42, -.06, k), nod=-.05, arms=(.2, .2), blink=lt - 1.1)
        hands(z, REST, CALM, e * (1 - .3 * k))
        yw = lerp(.42, .0, ease(seg(lt, .35, .75))) + no
        K.face(z, brows=.35 + .35 * k, lids=.05, jaw=T.amp(t, "Z"), yaw=yw, pitch=.05 * (1 - e), tilt=.05 * k, blink=lt - .55)
        smile(z, .55 + .45 * k, .6)
        cam((-.42 + .20 * ease(u), 1.78 - .12 * u, 1.46), (-.06, -.1, 1.40), 27)
        gaze(z, lerp(tuple(b.location + Vector((0, .9, 1.25))), tuple(lens()), ease(seg(lt, .30, .60))), yw)
    return anim


def s_hello(S, T):
    """Welcome! I am Ziad. And I am Burghi, the prettiest: he jumps in front and strikes a pose."""
    c, J = room()
    z, b = heroes(.30, -.58, .02, -.10)
    b0, me = T.w(5) - T.w(4) + .25, T.w(4, 2) - T.w(4) + .25
    top = T.w(5, -1) - T.w(4) + .25

    def anim(t, lt, u):
        swim(J, t)
        C.knock(c, t, [])
        j = ease(seg(lt, b0 - .28, b0 + .10))
        hop = math.sin(PI * seg(lt, b0 - .28, b0 + .10)) * .16 + math.sin(PI * seg(lt, top - .05, top + .32)) * .10
        b.location = (lerp(-.58, -.34, j), lerp(-.10, .52, j), .02 + hop)
        p = ease(seg(lt, top - .12, top + .12))
        C.act(t, T.amp(t, "B"), look=(.1 * (1 - j), .25), wide=.5, brow=lerp(-.25, .45, j), yaw=lerp(-.25, -.02, j) - .34 * p, tilt=.10 * math.sin(lt * 4) * j * (1 - p) - .20 * p, nod=-.06 * j - .08 * p,
              arms=(lerp(.15, .7, j) + 1.7 * p, lerp(.15, .7, j) + 1.7 * p), blink=lt - .6)
        a = ease(seg(lt, -.12, .55))                     # an arm needs half a second to come up
        q = ease(seg(lt, me - .15, me + .20))
        r = ease(seg(lt, b0 - .05, b0 + .35))
        wv = tuple(tuple(x + (.055 * math.sin(lt * 11) if i == 0 and k == 0 else 0) - (.16 * math.sin(lt * 11) if i == 3 and k == 0 else 0) for i, x in enumerate(h)) for k, h in enumerate(WAVE))
        base = tuple(K.mixp(m, n, a) for m, n in zip(REST, wv))
        base = tuple(K.mixp(m, n, q) for m, n in zip(base, HEART))
        hands(z, base, REST, r)
        palm(z, chest=q * (1 - r))
        K.face(z, brows=.65 + .35 * r, lids=.08, jaw=T.amp(t, "Z"), yaw=lerp(.0, .34, r), pitch=.02 + .10 * r, tilt=.06 * math.sin(lt * 2), blink=lt - 1.25)
        smile(z, 1, .8 - .5 * r)
        cam((.10 - .16 * u, 1.86 - .10 * ease(u), 1.50 - .06 * u), (-.05, 0, 1.36), 26)
        gaze(z, lerp(tuple(lens()), tuple(b.location + Vector((0, .5, 1.25))), r), .34 * r)
    return anim


def s_through(S, T):
    """You are on the path of knowledge now: arms open; the camera flies between them, out of the round window, and the little yellow submarine dives past."""
    c, J = room()
    z, b = heroes(.56, -.62, -.05, -.05, .10, -.10)
    sub = K.submarine()
    sub.scale = (.62,) * 3
    K.head_beams(sub, 900, .35, 8)
    K.light("POINT", (0, -.9, .4), 40, (1, .7, .4), .2, None, sub)
    K.light("AREA", (2, -5, 9), 900, (.55, .85, 1), 6, (0, -9, 0))
    go = T.we(6) + .02 - (T.w(6) - .28)
    out = T.w(7) - (T.w(6) - .28)
    end = T.w(8) - .16 - (T.w(6) - .28)

    def anim(t, lt, u):
        swim(J, t)
        C.knock(c, t, [])
        g = seg(lt, go, out + .35)
        g = g * g * (3 - 2 * g)
        a = ease(seg(lt, .05, .55))
        C.act(t, 0, look=(lerp(.0, -.7, g), .3), wide=.5, brow=-.25, yaw=lerp(-.05, -.9, ease(seg(lt, go - .1, go + .4))), arms=(1.7 * a, 1.7 * a + .3 * math.sin(lt * 9) * a), blink=lt - 1.2)
        hands(z, REST, OPEN, a)
        palm(z, (a, -1.25), (a, -1.25))
        K.face(z, brows=.8, lids=.10, jaw=T.amp(t, "Z"), yaw=lerp(.04, .55, ease(seg(lt, go, go + .5))), pitch=-.03, blink=lt - .9)
        smile(z, 1, .9)
        d = seg(lt, out - .35, end)
        sub.location = (lerp(1.55, -.35, ease(d)), lerp(-7.6, -8.6, d), lerp(3.1, .35, d))
        sub.rotation_euler = (.38 - .1 * d, .06 * math.sin(t * 1.4), -.95 + .25 * d)
        for s_ in "LR":
            bpy.data.objects["prop." + s_].rotation_euler = (0, t * 9, 0)
        y = lerp(1.88 - .16 * lt, -2.9, g) - .30 * max(0, lt - out)
        zc = lerp(1.52, 1.66, ease(seg(g, 0, .6))) - .55 * ease(seg(lt, out, end))
        cam((0, y, zc), (lerp(0, .12, g), y - 3.2, lerp(1.50, 1.50 - .55 * ease(seg(lt, out, end)), g)), lerp(24, 27, g))
        gaze(z, lens())
    return anim


def s_snap(S, T):
    """There, dinner is you: a toothy grin comes out of the blue behind a little lamp... and swallows the lens."""
    K.world((.004, .02, .05), 1)
    K.Fog(6, 20, (.004, .040, .085), .5)
    a = K.anglerfish()
    a["light"].data.energy = 90
    K.light("AREA", (-4.5, -3.2, 2.6), 260, (.25, .85, 1), 2., (-.6, 0, 0))
    K.light("AREA", (-3.0, 3.0, 1.0), 330, (1, .50, .12), 2., (-.6, 0, 0))
    K.light("AREA", (-4, 0, -2.6), 60, (.15, .55, 1), 2, (-.8, 0, 0))
    J = [(C.jelly("sj%d" % i, JC[c], z_, i + 2), Vector(p_), i * 1.7) for i, (p_, z_, c) in enumerate((((6.5, 3.9, 1.5), .42, 1), ((8.5, -4.6, 2.1), .5, 0), ((9.5, 1.9, 3.2), .45, 2), ((7.5, -2.9, -1.7), .36, 1), ((9, 5.4, -1.3), .45, 0)))]
    snap = T.w(8, -1) - T.w(8) + .16 + .10

    def anim(t, lt, u):
        swim(J, t)
        k, g = ease(seg(lt, 0, snap)), seg(lt, snap, snap + .26)
        op = ease(seg(lt, snap - .30, snap + .06))
        M.flap(a, t, lerp(lerp(.10, .22, k), .74, op))
        a["root"].location.x = lerp(lerp(1.1, -.75, k), -4.75, g * g)
        a["root"].location.y = .30 * math.sin(lt * 2.0 - .6) * (1 - g)
        a["root"].rotation_euler = (.05 * math.sin(lt * 9), 0, .22 * math.cos(lt * 2.0 - .6) * (1 - g) + .03 * math.sin(lt * 14))
        cam((-6.4, -.40 + .25 * u, .02), (0, 0, lerp(.24, .05, g)), 36)
    return anim


def s_cases(S, T):
    return lambda t, lt, u: cam((0, 9, 1), (0, 0, 1))


s_courses = s_films = s_pair = s_danger = s_true = s_shorts = s_lab = s_riddle = s_build = s_frontier = s_cases

ROW = [(-4.6, "red", "d1"), (-2.3, "yellow", "d6"), (0., "teal", "d3"), (2.3, "blue", "d4"), (4.6, "orange", "d5")]


def corridor(row):
    """A long wall with a door every 2.3 m; every door hides a film."""
    K.world((.05, .05, .06), 1)
    fl = K.pbr("o_fl", (.05, .06, .075), .22, bump=.10, bscale=20, coat=.6)
    K.prim("cube", "o_floor", fl, None, loc=(0, 4, -.05), scale=(12, 4.2, .05), size=2)
    cream = K.pbr("o_cr", (.82, .66, .42), .45)
    K.prim("cube", "o_skirt", cream, None, loc=(0, .04, .10), scale=(12, .05, .10), bevel=.02, size=2)
    K.tube("o_pipe", [(-12, .14, 2.78), (12, .14, 2.78)], .06, K.pbr("o_p", COLS["yellow"], .3, coat=.5))
    K.tube("o_pipe", [(-12, .14, 2.96), (12, .14, 2.96)], .06, K.pbr("o_p2", COLS["teal"], .3, coat=.5))
    out = []
    for x, c, name in row:
        tile(2.3, 4.0, (.62, .17, .035) if c != "orange" else (.0, .26, .29), x, 0)
        D = door(COLS[c], x, 0)
        q, im = frame_pic(os.path.join(WIN, name + "_000.jpg"), 2.5, 2.5, (x, -1.0, ZC), 1.15)
        K.prim("cylinder", "tun", K.pbr("tun", (.10, .09, .08), .5), None, loc=(x, -.45, ZC), rot=(PI / 2, 0, 0), radius=R0 + .32, depth=1.0, vertices=96, end_fill_type="NOTHING")
        g = K.light("AREA", (x, -.20, ZC), 0, (.85, .93, 1), 1.1, (x, 4, ZC - .5))
        out.append((D, im, name, g))
    lo, hi = min(r[0] for r in row), max(r[0] for r in row)
    for x, c in ((lo - 2.3, "yellow"), (hi + 2.3, "blue")):     # the corridor goes on: closed doors past both ends
        tile(2.3, 4.0, (.62, .17, .035), x, 0)
        door(COLS[c], x, 0)
    for x in (-5.5, 0, 5.5):
        K.light("AREA", (x, 4.6, 3.9), 190, (1, .90, .78), 2.2, (x, 0, 1.4))
    return out


def swing(D, s, a=1.9):
    D["hinge"].rotation_euler = (0, 0, a * (1 - (1 - s) ** 3))


def s_doors(S, T):
    """Every day we open a new door: one after the other they fly open, a film shines out of each."""
    row = corridor(ROW)

    def anim(t, lt, u):
        for i, (D, im, name, g) in enumerate(row):
            o = seg(lt, .02 + .34 * i, .02 + .34 * i + .55)
            swing(D, o)
            D["wheel"].rotation_euler = (0, 5 * ease(seg(lt, -.4 + .34 * i, .2 + .34 * i)), 0)
            clip(im, name, lt)
            g.data.energy = 26 * o
        x = lerp(-3.7, 3.2, ease(seg(u, -.12, 1.04)))
        cam((x - .75, 4.15 - .35 * u, 1.62), (x + .25, 0, 1.47), 25)
    return anim


def s_slam(S, T):
    """And I close it! Burghi throws the door shut on a big mouth full of teeth and leans against it; it bumps behind his back."""
    row = corridor([(-2.3, "yellow", "d2"), (0., "teal", "bite"), (2.3, "blue", "d4")])
    b = C.robot()
    b.scale = (.88,) * 3
    K.light("AREA", (1.2, 3.0, 2.4), 60, (1, .9, .8), 1., (0, .7, 1))
    t0 = T.w(12) - .30
    hit = T.w(12, 1) - t0 + .25
    fear = T.w(12, 2) - t0

    def anim(t, lt, u):
        for i, (D, im, name, g) in enumerate(row):
            o = 1. if i != 1 else 1 - seg(lt, hit - .26, hit) ** 2
            swing(D, 1. if i != 1 else 1 - (1 - o) ** 1, 1.9)
            if i == 1:
                D["hinge"].rotation_euler = (0, 0, 1.9 * o)
                bump(D, lt, [hit, fear + .05, fear + .55], 1.6)
            clip(im, name, lt + (1.2 if i != 1 else 0))
            g.data.energy = 26 * o
        k = ease(seg(lt, hit - .45, hit))
        q = ease(seg(lt, hit + .02, hit + .28))
        kick = sum(math.exp(-9 * (lt - h)) for h in (fear + .05, fear + .55) if lt >= h)
        b.location = (lerp(lerp(.95, .55, k), .02, q), lerp(.95, .62, k) - .10 * q + .10 * kick, .02 + .05 * kick)
        b.rotation_euler = (0, 0, PI + lerp(lerp(.9, 1.35, k), 0, q))
        C.act(t, T.amp(t, "B"), look=(.55 * math.sin(lt * 7) * q, .05), wide=lerp(.6, 1, q), brow=-1, yaw=.12 * math.sin(lt * 6) * q, nod=-.04 * q, arms=(lerp(1.5 * k, 1.05, q), lerp(1.5 * k, 1.05, q)), shake=.4 + 1.4 * q, blink=lt - hit - .05)
        cam((-.55 + .45 * ease(u), 3.05 - .55 * ease(u), 1.18 + .10 * u), (lerp(.18, .02, q), 0, 1.20), 27)
    return anim


def plaque(name, w, h, loc):
    """A brass-framed sign with the picture IMG/name."""
    q, im = frame_pic(os.path.join(IMG, name), w, h, loc)
    m = q.data.materials[0]
    N, L = m.node_tree.nodes, m.node_tree.links.new
    p = N.new("ShaderNodeBsdfPrincipled")
    tx = next(n for n in N if n.type == "TEX_IMAGE")
    L(tx.outputs[0], p.inputs["Base Color"])
    L(tx.outputs[0], p.inputs["Emission Color"])
    p.inputs["Emission Strength"].default_value = .32
    p.inputs["Roughness"].default_value = .62
    p.inputs["Specular IOR Level"].default_value = .25
    L(p.outputs[0], next(n for n in N if n.type == "OUTPUT_MATERIAL").inputs[0])
    K.prim("cube", "pl_b", K.pbr("s_br", (.95, .60, .18), .25, 1.), None, loc=(loc[0], loc[1] - .055, loc[2]), scale=(w / 2 + .05, .04, h / 2 + .05), bevel=.03, size=2)
    return q


def s_except(S, T):
    """Burghi, drunk with closing doors, storms at one more; Ziad's open hand stops him: except this one! Then the hand turns to the door and we go in."""
    row = corridor([(-2.3, "yellow", "d6"), (0., "orange", "d7"), (2.3, "red", "d1")])
    for o in list(bpy.data.objects):                      # nothing hangs before the sign
        if o.name.startswith("o_pipe"):
            o.location.z += .42
    plaque("intro_courses.png", 1.90, .475, (0, .13, 2.68))
    z = C.ziad((1.04, .62, 0), PI + .30)
    b = C.robot()
    b.scale = (.88,) * 3
    K.light("AREA", (.9, 3.4, 2.5), 64, (1, .9, .8), 1.1, (.3, .5, 1.2))
    t0 = T.w(23) - .25
    stop = .30
    turn = T.w(24) - t0 - .22
    into = T.w(25) - .16 - t0 - .62

    def anim(t, lt, u):
        for i, (D, im, name, g) in enumerate(row):
            o = 1. if i == 1 else .0
            swing(D, 1. if i == 1 else 0.)
            clip(im, name, 0)
            g.data.energy = 26 * o
        r = ease(seg(lt, -.35, stop))                     # he brakes so hard that he tips forward
        tip = math.exp(-7 * max(0, lt - stop)) * math.sin(max(0, lt - stop) * 13) * (lt > stop)
        b.location = (lerp(-2.05, -.90, r) - .08 * ease(seg(lt, stop + .1, stop + .7)), .72, .02)
        b.rotation_euler = (.10 * tip, .16 * (1 - r) + .22 * tip, PI - lerp(1.25, .62, ease(seg(lt, stop, stop + .5))))
        k = ease(seg(lt, turn, turn + .35))
        C.act(t, 0, look=(lerp(.75, .55, k), lerp(.25, .30, k)), wide=lerp(.55, 1, ease(seg(lt, stop - .05, stop + .1))) - .35 * k, brow=lerp(.6, -.7, r) + .45 * k, yaw=lerp(.0, .22, k), arms=(lerp(1.5, .35, ease(seg(lt, stop + .1, stop + .55))),) * 2, shake=.5 * (1 - k) * (lt > stop), blink=lt - stop - .55)
        a = ease(seg(lt, -.10, .20))                      # the palm that says stop
        L = tuple(K.mixp(REST[0], (.50, -.40, 1.32, -1.35, .40), a))
        L = tuple(K.mixp(L, (.60, -.16, 1.17, .05, .30), k))
        hands(z, REST, (L, REST[1]), 1.)
        palm(z, (k, -1.25))
        K.face(z, brows=lerp(.25, .8, k), lids=lerp(-.05, .06, k), jaw=T.amp(t, "Z"), yaw=lerp(.34, -.20, k), pitch=.02, tilt=.05 * k, blink=lt - turn - .1)
        smile(z, lerp(.35, 1, k), .6)
        q = seg(lt, into, into + .62)
        q = q * q
        e = ease(seg(lt, turn - .2, into + .3))
        cam((lerp(lerp(.10, .16, e), 0, q), lerp(lerp(4.05, 3.75, e), .55, q), lerp(1.58, ZC, q)), (lerp(lerp(.02, .10, e), 0, q), 0, lerp(1.50, ZC, q)), 27)
        gaze(z, (lerp(b.location.x, lens().x, k), lerp(b.location.y, lens().y, k), lerp(1.2, lens().z, k)), lerp(.34, -.20, k))
    return anim


def cap():
    """A graduation cap on Burghi's screw; returns the tassel."""
    H = bpy.data.objects["b_head"]
    navy, gold = K.pbr("cp_n", (.008, .02, .07), .55, bump=.05, bscale=30), K.pbr("cp_g", (.95, .52, .03), .45)
    R = K.empty("cap", (0, .02, .475), H)
    R.rotation_euler = (-.10, .10, .0)
    K.prim("cylinder", "cp_s", navy, R, loc=(0, 0, .0), radius=.205, depth=.12, vertices=64, bevel=.02)
    K.prim("cube", "cp_b", navy, R, loc=(0, 0, .072), rot=(0, 0, PI / 4), scale=(.27, .27, .011), bevel=.008, size=2)
    K.prim("uv_sphere", "cp_k", gold, R, loc=(0, 0, .09), scale=(.022, .022, .014), segments=20, ring_count=12)
    P = K.empty("cp_t", (.285, -.10, .088), R)
    K.tube("cp_c", [(0, 0, .092), (.15, -.05, .092), (.285, -.10, .088)], .0065, gold, R)
    K.tube("cp_h", [(0, 0, 0), (.004, 0, -.10)], .0065, gold, P)
    K.prim("cone", "cp_q", gold, P, loc=(.004, 0, -.155), radius1=.026, radius2=.010, depth=.11, vertices=24)
    return P


def classroom():
    """The class behind the door: a big blackboard with the lectures' own formulas, brass lamps, two round windows, yellow seats in rows."""
    K.world((.035, .045, .055), 1)
    wall = K.pbr("k_w", (.62, .17, .035), .45, bump=.10, bscale=3, coat=.3)
    K.prim("cube", "k_wall", wall, None, loc=(0, -.12, 2.1), scale=(7, .1, 2.2), size=2)
    K.prim("cube", "k_floor", K.pbr("k_f", (.05, .06, .075), .26, bump=.10, bscale=20, coat=.6), None, loc=(0, 5, -.05), scale=(8, 6, .05), size=2)
    cream, brass = K.pbr("k_c", (.82, .66, .42), .45), K.pbr("k_b", (.95, .60, .18), .24, 1.)
    K.prim("cube", "k_skirt", cream, None, loc=(0, .02, .10), scale=(7, .05, .10), bevel=.02, size=2)
    for zz, c in ((3.22, "yellow"), (3.40, "teal")):
        K.tube("k_pipe", [(-7, .12, zz), (7, .12, zz)], .06, K.pbr("k_p" + c, COLS[c], .3, coat=.5))
    q = plaque("intro_board.png", 3.60, 1.80, (0, .06, 1.92))
    q.data.materials[0].node_tree.nodes["Principled BSDF"].inputs["Emission Strength"].default_value = .55
    K.prim("cube", "k_tray", brass, None, loc=(0, .12, .985), scale=(1.84, .07, .018), bevel=.01, size=2)
    for i, x in enumerate((-1.2, -1.05, 1.1)):
        K.prim("cylinder", "k_ch", K.pbr("k_ch%d" % i, ((.95, .93, .86), (1, .78, .25), (.35, .85, .85))[i], .8), None, loc=(x, .13, 1.018), rot=(0, PI / 2, .2 * i), radius=.014, depth=.11, vertices=20)
    bulb = K.pbr("k_bu", (1, .85, .6), .3, emit=(1, .74, .40), es=7)
    for s in (-1, 1):
        x = 2.62 * s                                      # a porthole with the sea behind it
        K.prim("torus", "k_ring", K.pbr("k_st", (.42, .45, .48), .30, 1.), None, loc=(x, .0, 1.92), rot=(PI / 2, 0, 0), major_radius=.44, minor_radius=.075, major_segments=96, minor_segments=20)
        K.prim("cylinder", "k_sea", K.pbr("k_sea", (.01, .10, .20), .2, emit=(.02, .30, .62), es=1.6, coat=1.), None, loc=(x, -.01, 1.92), rot=(PI / 2, 0, 0), radius=.43, depth=.03, vertices=96)
        for k in range(10):
            a = k * PI / 5
            K.prim("uv_sphere", "k_rv", brass, None, loc=(x + .44 * math.cos(a), .075, 1.92 + .44 * math.sin(a)), scale=(.024, .016, .024), segments=14, ring_count=8)
        K.prim("cylinder", "k_lb", cream, None, loc=(2.02 * s, .04, 2.62), rot=(PI / 2, 0, 0), radius=.09, depth=.10, vertices=40, bevel=.02)
        K.prim("uv_sphere", "k_l", bulb, None, loc=(2.02 * s, .15, 2.62), scale=(.07,) * 3, segments=24, ring_count=16)
        K.light("POINT", (2.02 * s, .40, 2.62), 14, (1, .74, .44), .08)
        K.light("POINT", (x, .35, 1.92), 5, (.25, .72, 1), .2)
    K.light("AREA", (1.6, 5.2, 3.9), 290, (1, .91, .80), 2.4, (0, .6, 1.3))
    K.light("AREA", (-3.0, 3.6, 2.4), 46, (.60, .80, 1), 1.6, (0, .8, 1.1))


def seat(x, y, turn=0.):
    R = K.empty("seat", (x, y, 0))
    br, ye = K.pbr("st_b", (.95, .60, .18), .25, 1.), K.pbr("st_y", (.78, .27, .008), .62, bump=.10, bscale=14)
    K.prim("cylinder", "st_p", br, R, loc=(0, 0, .30), radius=.035, depth=.60, vertices=32)
    K.prim("cylinder", "st_f", br, R, loc=(0, 0, .02), radius=.19, depth=.03, vertices=64, bevel=.01)
    K.prim("cylinder", "st_s", ye, R, loc=(0, 0, .64), radius=.20, depth=.10, vertices=72, bevel=.045)
    K.prim("torus", "st_r", br, R, loc=(0, 0, .605), major_radius=.195, minor_radius=.014, major_segments=72)
    return R


def s_class(S, T):
    """The best of the class, says Burghi under his graduation cap. Because you are the only one: we draw back, and every other seat is empty."""
    classroom()
    z = C.ziad((.82, .62, 0), PI + .14)
    b = C.robot()
    b.scale = (.88,) * 3
    P = cap()
    seats = [seat(x + (.42 if j % 2 else 0), 2.15 + .92 * j) for j in range(3) for x in (-2.1, -1.26, -.42, .42, 1.26, 2.1) if not (j == 2 and abs(x) < .5)]
    t0 = T.w(27) - .22
    joy = T.w(27, 1) - t0
    fall = T.w(28) - t0
    alone = T.w(28, 1) - t0

    def anim(t, lt, u):
        h = seg(lt, joy - .10, joy + .34)
        hop = .22 * 4 * h * (1 - h)
        k = ease(seg(lt, joy - .16, joy + .04)) * (1 - ease(seg(lt, fall + .05, fall + .45)))     # both arms up
        sad = ease(seg(lt, alone - .05, alone + .30))
        dart = math.sin((lt - alone) * 8.5) * seg(lt, alone + .02, alone + .12) * (1 - ease(seg(lt, alone + .80, alone + .95)))
        b.location = (-.42, .98, .02 + hop)
        b.rotation_euler = (0, 0, PI - .06)
        C.act(t, T.amp(t, "B"), look=(.95 * dart - .35 * (1 - ease(seg(lt, fall - .1, fall + .1))) * 0, .15 - .35 * ease(seg(lt, alone + .95, alone + 1.15))), wide=.45 + .55 * sad, brow=lerp(-.15, -1, sad), yaw=.30 * dart, nod=lerp(-.10 * k, .16, ease(seg(lt, alone + .95, alone + 1.25))), arms=(lerp(.15, 2.5, k) + .10 * math.sin(lt * 16) * k, lerp(.15, 2.5, k) - .10 * math.sin(lt * 16) * k), blink=lt - alone - .92)
        P.rotation_euler = (0, .55 * math.sin(lt * 9) * math.exp(-1.6 * max(0, lt - joy - .3)) * (lt > joy - .1) - .5 * dart, 0)
        n = ease(seg(lt, fall - .20, fall + .10))
        w = ease(seg(lt, alone + .45, alone + .75))
        o = ease(seg(lt, fall + .02, fall + .40))         # an open hand to the empty rows
        hands(z, REST, (K.mixp(REST[0], (.50, -.36, 1.14, .05, .85), o), REST[1]), 1.)
        palm(z, (o, -1.25))
        K.face(z, brows=lerp(.55, .75, n), lids=lerp(.10, .22, n) * (1 - .6 * w), jaw=T.amp(t, "Z"), yaw=lerp(-.10, .34, n) - .42 * w * n, pitch=.03 * n, tilt=.07 * n, blink=lt - fall - .55)
        smile(z, lerp(.8, 1, n), .7)
        back = ease(seg(lt, fall - .05, alone + 1.0))
        cam((lerp(.22 - .05 * u, .50, back), lerp(3.55, 6.55, back), lerp(1.46, 2.34, back)), (lerp(.14, .06, back), .2, lerp(1.30, 1.10, back)), 28)
        L = lens()
        y = lerp(-.10, .34, n) - .42 * w * n
        gaze(z, tuple(lerp(p, q, w * 1. if n > .5 else 1.) for p, q in zip((-.42, .98, 1.25), L)) if n > .5 else L, y)
    return anim


def stool():
    """The guest's seat, under its own little light."""
    R = K.empty("stool", (-.02, .50, 0))
    br, ye = K.pbr("st_b", (.95, .60, .18), .25, 1.), K.pbr("st_y", (.78, .27, .008), .62, bump=.10, bscale=14)
    K.prim("cylinder", "st_p", br, R, loc=(0, 0, .42), radius=.035, depth=.84, vertices=32)
    K.prim("cylinder", "st_f", br, R, loc=(0, 0, .02), radius=.19, depth=.03, vertices=64, bevel=.01)
    K.prim("cylinder", "st_s", ye, R, loc=(0, 0, .88), radius=.20, depth=.10, vertices=72, bevel=.045)
    K.prim("torus", "st_r", br, R, loc=(0, 0, .845), major_radius=.195, minor_radius=.014, major_segments=72)
    K.light("SPOT", (0, .9, 3.0), 7, (1, .88, .62), .05, (-.02, .50, .9), None, 17, .5)
    return R


def s_seat(S, T):
    """Your place is here; come on, subscribe: a yellow seat between them, Burghi dusts it, Ziad offers it."""
    c, J = room()
    open_wall()                                           # the guest stands in the doorway
    z, b = heroes(.50, -.50, .06, .28, .06, -.35)
    st = stool()
    t0 = T.w(13) - .25
    here = T.w(13) + .12 - t0
    ask = T.w(13, 2) - t0

    def anim(t, lt, u):
        swim(J, t)
        C.knock(c, t, [])
        k = ease(seg(lt, here - .30, here + .10))
        a = ease(seg(lt, ask - .20, ask + .25))           # "come on, subscribe!": both look up at the guest
        k *= 1 - a
        rub = math.sin(lt * 15) * k
        C.act(t, 0, look=(lerp(-.1, -.5, k), lerp(.25, -.55, k)), wide=.3 + .3 * a, brow=-.2 - .1 * a, yaw=lerp(-.05, -.22, k), nod=.24 * k, arms=(.15 + (.95 + .16 * rub) * k + 1.5 * a, .15 + 1.5 * a), blink=lt - .8)
        st.rotation_euler = (0, 0, .10 * rub)
        k = ease(seg(lt, here - .30, here + .10))
        hands(z, tuple(K.mixp(m, n, k) for m, n in zip(REST, SEAT)), OPEN, a)
        palm(z, (k, -1.25), (a, -1.25))
        K.face(z, brows=.6 + .3 * a, lids=.06, jaw=T.amp(t, "Z"), yaw=lerp(.0, .16, k * (1 - a)), pitch=.02 + .05 * k * (1 - a), tilt=-.05 * k + .08 * a, blink=lt - .45)
        smile(z, 1, .8)
        cam((.10 - .10 * u, 2.24 - .10 * ease(u), 1.74 - .05 * u), (.0, .12, 1.12), 24)
        gaze(z, lens())
    return anim


def s_who(S, T):
    """Knock, knock, knock: behind our back. Two smiles die; both look past us."""
    c, J = room()
    z, b = heroes(.40, -.40, .02, .12)
    K.light("AREA", (.0, 1.9, .9), 0, (1, .25, .10), .6, (0, 0, 1.3))
    t0 = T.k[1][0]

    def anim(t, lt, u):
        swim(J, t)
        d = C.knock(c, t, T.k[1])
        c["alarm"].data.energy = 0
        k = ease(seg(t, t0 + .02, t0 + .24))
        g = ease(seg(t, T.w(14, 1) - .15, T.w(14, 1) + .10)) * (1 - ease(seg(t, T.w(14, 3) - .30, T.w(14, 3))))   # "the guest is here": he points at us
        q = ease(seg(t, T.w(14) - .10, T.w(14) + .15)) * (1 - g)
        C.act(t, T.amp(t, "B"), look=(lerp(.0, -.45, q), lerp(.2, .75, k * (1 - g) * (1 - .6 * q))), wide=.4 + .6 * k, brow=lerp(-.2, -1, k), yaw=-.30 * q, nod=-.10 * k * (1 - g), arms=(.15, .15 + 1.15 * g), shake=.9 * k, blink=t - T.w(14, 3) + .45)
        hands(z, REST, UP, .75 * k * (1 - .5 * ease(seg(t, t0 + 1.4, t0 + 2.2))), .6 * k)
        K.face(z, brows=lerp(.6, 1, k), lids=lerp(.05, .85, k), jaw=.10 + .16 * k * (1 - ease(seg(t, t0 + .9, t0 + 1.5))), yaw=lerp(0, -.10, q), pitch=-.10 * k, lean=-.03 * k, blink=t - T.w(14, 1) - .1)
        smile(z, 1 - 1.25 * k, .6 - .6 * k)
        s = .010 * abs(d)
        cam((.0 + s * math.sin(t * 80), 1.88 - .46 * ease(u), 1.52 + s), (0, 0, 1.38), 25)
        L = lens()
        gaze(z, lerp(tuple(L), (L.x - .5, L.y + 2.5, L.z + .75), k))
    return anim


def s_end(S, T):
    """The end card. Who was it? Proton and Electron: they turn round, wave and point at the button; Burghi peeps through the porthole. The left of the picture is free for the name."""
    import atoms as A
    D = outside(name=False)
    K.world((.02, .012, .01), 1)
    K.Fog(40, 60, (0, 0, 0), .42)
    b = C.robot()
    b.location, b.rotation_euler, b.scale = (0, 1.96, .02), (0, 0, PI), (.88,) * 3
    K.light("POINT", (.0, 2.12, 2.02), 5, (1, .86, .66), .06)
    K.light("AREA", (.6, 6.6, 2.6), 60, (1, .93, .84), 1.2, (0, 3.2, .6))
    p, e = A.atom("P", (.60, 3.22, 0), 0, .36), A.atom("E", (-.44, 3.34, 0), 0, .33)
    up, down = Vector((0, -.1, 1)), Vector((0, -.1, -1))

    def anim(t, lt, u):
        bump(D, lt, [.0], 1.8)
        r = ease(seg(lt, .75, 1.15))
        b.location.z = lerp(.02, .515, r)
        C.act(t, 0, look=(lerp(-.5, .0, ease(seg(lt, 2.3, 2.7))), lerp(-.8, .1, ease(seg(lt, 2.3, 2.7)))), wide=.45, brow=.0, yaw=0, blink=(lt - 1.5) if lt < 2.6 else lt - 3.6)
        # Proton: the fist is still on the door; he turns, lifts a hand, then points at the button
        k = ease(seg(lt, .34, .66))
        p.rotation_euler = (0, 0, lerp(-.35, -PI + .10, k))
        fist = Vector((lerp(.42, .55, seg(lt, 0, .12)), lerp(-1.62, -1.25, ease(seg(lt, 0, .16))), .35))
        rest, hi, pt = Vector(A.REST[1]), Vector((1.02, -.40, .72 + .05 * math.sin(lt * 9))), Vector((-1.50, -.55, .22 + .04 * math.sin(lt * 6)))
        h1 = fist.lerp(rest, ease(seg(lt, .20, .55))).lerp(hi, ease(seg(lt, .75, 1.0)) * (1 - ease(seg(lt, 1.55, 1.85))))
        q = ease(seg(lt, 1.35, 1.65))
        h0 = Vector(A.REST[0]).lerp(pt, q)
        A.pose("P", t, hands=(h0, h1), look=(lerp(0, -.8, q * (1 - ease(seg(lt, 2.7, 2.9)))), 0), lid=lerp(.06, .40, ease(seg(lt, .9, 1.2))), brow=.12, lift=.5 * (1 - ease(seg(lt, .9, 1.2))), grin=0,
               lean=-.10 * q, point=((-1, -.1, .05) if q > .5 else None, (.15 * math.sin(lt * 9), -.15, 1) if lt > .75 and lt < 1.7 else None))
        # Electron: jumps round with a start, then cannot stop waving
        k = ease(seg(lt, .46, .78))
        e.rotation_euler = (0, 0, lerp(.30, PI - .06, k))
        jump = lambda a, d, h: h * 4 * seg(lt, a, a + d) * (1 - seg(lt, a, a + d))
        j = jump(.46, .34, .55) + jump(1.02, .36, .8) + jump(1.42, .34, .6) + jump(1.9, .32, .45) + jump(3.0, .34, .5) + jump(4.1, .34, .5)
        sq = -.10 * sum(math.exp(-((lt - a) / .06) ** 2) for a in (.80, 1.38, 1.76, 2.22, 3.34, 4.44))
        s1 = ease(seg(lt, .50, .62)) * (1 - ease(seg(lt, .90, 1.0)))
        joy = ease(seg(lt, .92, 1.06))
        wv = .16 * math.sin(lt * 13)
        a0 = Vector(A.REST[0]).lerp(Vector((-.62, -.98, -.30)), s1).lerp(Vector((-1.12 + wv, -.30, 1.0)), joy)
        a1 = Vector(A.REST[1]).lerp(Vector((.62, -.98, -.30)), s1).lerp(Vector((1.12 + wv, -.30, 1.0)), joy)
        A.pose("E", t, hands=(a0, a1), look=(-.35 * ease(seg(lt, 1.6, 1.8)) * (1 - ease(seg(lt, 2.6, 2.8))), .05), wide=1. * s1 + .25, lift=1. * s1 + .4, brow=.30 * s1 + .12, grin=.95 * joy, hop=j, squash=sq,
               point=((wv * 2 - .2, -.15, 1), (wv * 2 + .2, -.15, 1)) if joy > .5 else None)
        cam((1.02 - .10 * u, 6.95 - .30 * ease(u), 1.28), (1.16, 2.3, 1.15), 27)
    return anim


# ---------- sound (mix.py reads these) ----------
def opens(T):
    """the moment the door swings open"""
    return T.we(1) - .10


def music_moves(T):
    """One track: heard through the door until it opens, holds its breath before the wall bursts, leaves the joke in the class alone, stops dead at the second knocks, comes back with the last one."""
    return [("cut", -.1, T.k[0][0] + .02), ("muffle", 0, opens(T) + .10), ("lift", T.w(6), T.we(6) + .8), ("cut", T.w(8) - .20, T.we(8) + .22), ("lift", T.we(8) + .22, T.w(9) - .1), ("cut", T.w(22) - .10, T.w(22, 1) + .44), ("lift", T.w(22, 1) + .44, T.w(11) - .2),
            ("lift", T.we(11) - .3, T.we(11) + .2), ("cut", T.w(12, 1) - .05, T.w(12, 2)), ("lift", T.w(25) - .7, T.w(25) - .1), ("lift", T.we(26), T.w(27) - .2), ("cut", T.w(27, 3) - .04, T.w(13) - .25), ("cut", T.k[1][0] - .12, T.k[2][0] + .04),
            ("lift", T.k[2][0], T.dur)]


def sfx(T):
    w, op, out = T.w, opens(T), []
    for g in T.k:
        for q in g:
            out += [("thud", q, 7), ("clang", q, -9)]
    b0, snap = w(5), w(8, -1) + .10
    out += [("boing", w(0) - .42, -9), ("tick", op - .62, 2), ("tick", op - .46, 2), ("tick", op - .30, 2), ("tick", op - .14, 2), ("clang", op - .02, -4), ("air", op, -2), ("whoosh", w(2) - .45, 2), ("tick", w(2) - .02, -2)]
    out += [("boing", b0 - .26, -5), ("ding", w(5, -1), -8), ("pop", w(6, 2) - .06, -1), ("pop", w(6, 3) - .06, -1), ("pop", w(6, 4) - .06, 1), ("whoosh", T.we(6) + .08, 4), ("splash", w(7) - .12, -6), ("bubble", w(7) + .3, -3), ("bubble", w(7) + 1.2, -5)]
    out += [("rumble", w(8) - .1, 1), ("riser", snap - 1.75, -10), ("boom", snap + .12, 0), ("clang", snap + .22, 0)]
    f0, f1 = T.we(8) + .22, w(9) - .18                    # five films
    out += [("boom", f0 + .30, -3)] + [("whoosh", f0 + (f1 - f0) * i / 5, 3) for i in range(1, 5)] + [("pop", f0 + (f1 - f0) * i / 5 + .10, -2) for i in range(5)]
    out += [("thud", f1 + .16, -4), ("thud", w(9) + .24, -4), ("thud", w(9, 1) + .31, -3)]
    e = w(15, 2)                                          # Proton strolls in, Electron storms in
    out += [("pop", w(15, 1) + .06, 0), ("whoosh", e - .36, -2), ("boing", e + .04, -7), ("pop", e + .08, -3), ("pop", e + .46, -2), ("pop", e + .62, -2), ("ding", w(15, 3), -5)]
    g0, g = w(16) - .16, (w(17) - w(16)) / 4              # fire, water, current, away
    out += [("splash", g0 + g, -12), ("bubble", g0 + g + .15, -11), ("fizz", g0 + 2 * g, -8), ("boing", g0 + 3 * g + .10, -6)]
    out += [("air", w(17) - .10, 2), ("boom", w(17, 2) + .22, 1)]
    out += [("tick", w(10) + .1, -5), ("tick", w(10) + .35, -5), ("tick", w(10) + .6, -5), ("whoosh", w(10, 1) - .02, 4), ("pop", w(10, 1) + .28, 0)]
    out += [("pop", w(18) + .02, -1), ("stamp", w(18, 2) + .08, 1), ("pop", w(18, 2) + .32, -3), ("whoosh", w(19, 2) - .20, -5), ("pop", w(19, 2) + .18, -7), ("sting", T.we(19) - .12, -8)]
    b1 = w(20) - .16
    out += [("thud", b1 + .10, -3), ("thud", b1 + .32, -2), ("riser", w(20, 1) - .62, -16), ("thud", w(20, 1) + .16, -5), ("clang", w(20, 1) + .16, -13)]
    q, hit = w(22) - .16, w(22, 1) - .02                  # the camera chases the electron; the wall cracks, bursts, he jumps out
    out += [("whoosh", w(21) + .10, -4), ("tick", w(21) + .14, 3), ("tick", w(21) + .60, 3), ("boing", w(21, 2) + .02, -9), ("rumble", q + .02, -17), ("stamp", hit, 2), ("clang", hit + .10, -10), ("boom", hit + .46, 3), ("thud", hit + .80, -5), ("thud", hit + 1.02, -7), ("ding", hit + .95, -8)]
    d = w(11) - .18
    out += [("clang", d + .04 + .34 * i, -9) for i in range(5)] + [("air", d + .10 + .34 * i, -11) for i in range(5)]
    hit, fear = w(12, 1) - .05, w(12, 2) - .30
    out += [("boom", hit + .30 - .30, 1), ("clang", hit, 1), ("thud", fear + .35, 3), ("thud", fear + .85, 3), ("groan", fear + .30, -10)]
    d = w(23) - .25                                       # he brakes before the door; the door shines, we fly in
    out += [("whoosh", d - .10, -3), ("boing", d + .36, -7), ("thud", d + .30, -6), ("ding", w(24) + .02, -7), ("whoosh", w(25) - .16 - .52, 0)]
    out += [("whoosh", w(25, i) - .16, -8) for i in (0, 2, 4)] + [("pop", w(25, i) + .16, -2) for i in (0, 2, 4)]
    d = w(26) - .12                                       # the three cards move over, the fourth one and the address arrive
    out += [("whoosh", d - .02, -6), ("pop", d + .40, -7), ("ding", d + .62, -9)]
    out += [("boing", w(27, 1) - .10, -6), ("pop", w(27, 1) - .06, -4), ("thud", w(27, 1) + .34, -9), ("boing", w(28, 1) + .98, -9)]
    out += [("dig", w(13) + .15, -9), ("dig", w(13) + .50, -9), ("pop", w(13, 2) - .02, -2), ("tick", w(13, 3) + .30, 5), ("ding", w(13, 3) + .32, -5)]
    e = T.k[2][0]
    out += [("boom", e, 3), ("pop", e + .25, -1), ("pop", e + .47, -1), ("pop", e + .60, -1), ("pop", e + .73, 0), ("whoosh", e + .38, -1), ("boing", e + .50, -6), ("boing", e + 1.06, -7), ("ding", e + 1.55, -6)]
    return out
