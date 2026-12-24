"""Cast + sets of the film «من يطرق الباب؟»: Burghi the robot, the cabin, the glowing sea."""
import math
import random

import bpy
import kit as K
from mathutils import Vector

PI = math.pi


def robot():
    """Burghi («screw»): round enamel head with big eyes and a slotted screw on top. Faces -y, about 1.42 tall, origin at the floor."""
    R = K.empty("burghi")
    teal = K.pbr("b_teal", (.0, .36, .40), .25, coat=.8, bump=.02, bscale=4)
    cream = K.pbr("b_cream", (.90, .74, .46), .35, coat=.4)
    orange = K.pbr("b_or", (1., .22, .02), .3, coat=.6)
    brass = K.pbr("b_br", (.95, .60, .18), .22, 1.)
    dark = K.pbr("b_dk", (.012, .02, .03), .15, coat=1.)
    stl = K.pbr("b_st", (.5, .53, .56), .28, 1.)
    white = K.pbr("b_wh", (.95, .97, 1.), .08, coat=1., emit=(.7, .95, 1), es=.25)
    pup = K.pbr("b_pu", (.002, .003, .006), .03, coat=1.)
    mouthm = K.pbr("b_mo", (1, .55, .1), .4, emit=(1, .42, .06), es=2.2)
    K.prim("torus", "wheel", K.pbr("b_ru", (.03, .03, .035), .7), R, loc=(0, 0, .17), rot=(0, PI / 2, 0), major_radius=.13, minor_radius=.055, major_segments=48)
    K.prim("cylinder", "axle", brass, R, loc=(0, 0, .17), rot=(0, PI / 2, 0), radius=.05, depth=.17)
    for s in (-1, 1):
        K.prim("cube", "fork", stl, R, loc=(s * .10, 0, .30), scale=(.018, .05, .16), bevel=.01, size=2)
    B = K.empty("b_body", (0, 0, .42), R)
    K.prim("uv_sphere", "belly", teal, B, loc=(0, 0, .20), scale=(.27, .235, .27), segments=64, ring_count=40)
    K.prim("torus", "belt", cream, B, loc=(0, 0, .20), major_radius=.262, minor_radius=.026, major_segments=72).scale = (1, .88, 1)
    K.prim("cylinder", "dial", cream, B, loc=(0, -.222, .27), rot=(PI / 2 - .3, 0, 0), radius=.085, depth=.03, vertices=48, bevel=.008)
    K.prim("cube", "needle", orange, B, loc=(.015, -.243, .285), rot=(-.3, .6, 0), scale=(.006, .004, .05), size=2)
    for k in range(4):                               # spring neck
        K.prim("torus", "spr", stl, B, loc=(0, 0, .485 + k * .032), major_radius=.055, minor_radius=.013, major_segments=32)
    H = K.empty("b_head", (0, 0, .60), B)
    K.prim("uv_sphere", "head", teal, H, loc=(0, 0, .22), scale=(.33, .27, .25), segments=72, ring_count=48)
    K.prim("uv_sphere", "visor", dark, H, loc=(0, -.055, .235), scale=(.285, .235, .185), segments=64, ring_count=40)
    K.prim("torus", "vring", cream, H, loc=(0, -.155, .235), rot=(PI / 2, 0, 0), major_radius=.232, minor_radius=.02, major_segments=72).scale = (1.12, .72, 1)
    K.prim("cylinder", "screw", brass, H, loc=(0, 0, .50), radius=.085, depth=.055, vertices=48, bevel=.014)
    K.prim("cylinder", "shaft", brass, H, loc=(0, 0, .46), radius=.045, depth=.08, vertices=32)
    K.prim("cube", "slot", dark, H, loc=(0, 0, .528), scale=(.074, .011, .006), rot=(0, 0, .5), size=2)
    for s in (-1, 1):
        K.prim("cylinder", "ear", orange, H, loc=(s * .335, 0, .22), rot=(0, PI / 2, 0), radius=.075, depth=.05, vertices=40, bevel=.015)
        e = K.empty("b_eye.%d" % s, (s * .115, -.225, .27), H)
        K.prim("uv_sphere", "ew", white, e, scale=(.098, .055, .108), segments=48, ring_count=32)
        p = K.empty("b_pup.%d" % s, (0, -.045, 0), e)
        K.prim("uv_sphere", "ep", pup, p, scale=(.043, .018, .05), segments=32, ring_count=20)
        K.prim("uv_sphere", "eg", white, p, loc=(.014, -.015, .018), scale=(.012, .006, .012), segments=16, ring_count=10)
        K.prim("cube", "brow", orange, K.empty("b_brow.%d" % s, (0, -.045, .105), e), scale=(.052, .010, .009), bevel=.007, size=2)
        A = K.empty("b_arm.%d" % s, (s * .27, 0, .27), B)
        K.prim("uv_sphere", "sh", orange, A, scale=(.06,) * 3, segments=32, ring_count=20)
        K.tube("arm", [(0, 0, 0), (s * .11, -.02, -.10), (s * .13, -.05, -.24)], .024, stl, A)
        h = K.empty("b_hand.%d" % s, (s * .13, -.05, -.25), A)
        K.prim("uv_sphere", "pm", cream, h, scale=(.045,) * 3, segments=24, ring_count=16)
        for q in (-1, 1):
            K.tube("claw", [(q * .02, 0, -.02), (q * .06, -.01, -.07), (q * .02, -.01, -.12)], .014, orange, h)
    m = K.prim("cube", "b_mouth", mouthm, H, loc=(0, -.279, .128), rot=(-.25, 0, 0), scale=(.07, .006, .01), bevel=.004, size=2)
    return R


def act(t, amp=0., look=(0, 0), wide=0., brow=0., yaw=0., tilt=0., nod=0., arms=(0., 0.), blink=9., shake=0.):
    """Pose Burghi. look = pupils x,z (-1..1); wide 0..1 bigger eyes; brow -1 worried .. +1 cheeky; arms = raise angles."""
    O = bpy.data.objects
    q = shake * .02 * math.sin(t * 71)
    O["b_head"].rotation_euler = (nod, tilt + q, yaw)
    O["b_head"].location.z = .60 + .012 * math.sin(t * 2.6) + .03 * wide
    O["b_body"].rotation_euler = (0, q, yaw * .35)
    c = 1. if not 0 <= blink < .18 else max(.06, abs(1 - blink / .09))
    for s in (-1, 1):
        O["b_eye.%d" % s].scale = (1 + .16 * wide, 1, (1 + .26 * wide) * c)
        x, z = look[0] * .042, look[1] * .042                      # the pupil rides on the eyeball: it never sinks into it
        O["b_pup.%d" % s].location = (x, .010 - .055 * math.sqrt(max(.2, 1 - (x / .098) ** 2 - (z / .108) ** 2)), z)
        q_ = max(.62, 1 - .3 * wide)
        O["b_pup.%d" % s].scale = (q_, 1, q_)
        O["b_brow.%d" % s].rotation_euler = (0, s * .45 * -brow, 0)
        O["b_brow.%d" % s].location.z = .105 + .02 * wide + (.02 if brow < 0 else 0)
        O["b_arm.%d" % s].rotation_euler = (-arms[0 if s < 0 else 1], 0, 0)
    O["b_mouth"].scale = (.07 - .02 * amp, .006, .010 + .036 * amp)


def ziad(loc=(.42, 0, 0), rot=0.):
    r = K.presenter()
    r.location, r.rotation_euler = loc, (0, 0, rot)
    for o in bpy.data.objects:                             # a cream shirt: he must pop against the dark sea
        if o.type == "MESH" and "shirt" in o.name.lower():
            m = K.pbr("z_shirt", (.80, .74, .60), .8, bump=.07, bscale=90)
            for sl in o.material_slots:
                sl.material = m
            o.data.materials or o.data.materials.append(m)
    return r


def cabin(front=True):
    """Round cabin, floor z=0, radius 2.3. Big window at -y, the hatch (the DOOR) at +y."""
    K.world((.02, .012, .01), 1)
    K.Fog(40, 60, (0, 0, 0), .12)
    wall = K.pbr("c_wall", (.62, .17, .035), .45, bump=.12, bscale=3, coat=.25)
    pan = K.pbr("c_pan", (.015, .20, .22), .4, coat=.3)
    cream = K.pbr("c_cream", (.82, .66, .42), .45)
    brass = K.pbr("c_br", (.9, .55, .16), .25, 1.)
    stl = K.pbr("c_st", (.42, .45, .48), .32, 1., bump=.08, bscale=16)
    fl = K.pbr("c_fl", (.06, .045, .05), .4, bump=.3, bscale=30, coat=.3)
    rad = 2.3
    n = 96
    hs = [0, .5, .95, 1.4, 1.9, 2.35, 2.75, 3.0, 3.1]
    rs = [rad, rad, rad, rad, rad, rad * .96, rad * .8, rad * .45, .01]
    v = [(r * math.sin(2 * PI * i / n), r * math.cos(2 * PI * i / n), h) for h, r in zip(hs, rs) for i in range(n)]
    f = []
    for j in range(len(hs) - 1):
        for i in range(n):
            a = math.atan2(math.sin(2 * PI * (i + .5) / n), -math.cos(2 * PI * (i + .5) / n))
            zc = (hs[j] + hs[j + 1]) / 2
            if abs(a) < .44 and .9 < zc < 2.4:            # the window opening
                continue
            f.append((j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i))
    K.mesh("c_shell", v, f, wall)
    K.prim("cylinder", "c_floor", fl, None, loc=(0, 0, -.03), radius=rad + .1, depth=.06, vertices=96)
    for k in range(10):                                   # ribs
        a = (k + .5) * 2 * PI / 10
        if abs(math.atan2(math.sin(a), math.cos(a))) < .5 or abs(math.atan2(math.sin(a - PI), math.cos(a - PI))) < .5:
            continue
        s, c = math.sin(a), math.cos(a)
        K.tube("rib", [(rad * .985 * s, rad * .985 * c, 0), (rad * .985 * s, rad * .985 * c, 2.2), (rad * .8 * s, rad * .8 * c, 2.72), (.3 * s, .3 * c, 3.0)], .055, cream)
    wr = K.prim("torus", "c_wring", stl, None, loc=(0, -2.16, 1.66), rot=(PI / 2, 0, 0), major_radius=.92, minor_radius=.17, major_segments=96, minor_segments=24)
    for k in range(16):
        a = k * PI / 8
        K.prim("cylinder", "c_wb", brass, None, loc=(.92 * math.cos(a), -1.985, 1.66 + .92 * math.sin(a)), rot=(PI / 2, 0, 0), radius=.035, depth=.05, vertices=6)
        K.prim("cylinder", "c_wb", brass, None, loc=(.92 * math.cos(a), -2.335, 1.66 + .92 * math.sin(a)), rot=(PI / 2, 0, 0), radius=.035, depth=.05, vertices=6)
    wy = lambda x: -math.sqrt(2.20 ** 2 - x * x)          # the bezel follows the curve of the wall
    v = [(r * math.cos(PI * i / 48), wy(r * math.cos(PI * i / 48)), 1.66 + r * math.sin(PI * i / 48)) for r in (.93, 1.12, 1.30, 1.44) for i in range(96)]
    K.mesh("c_wplate", v, [(j * 96 + i, j * 96 + (i + 1) % 96, (j + 1) * 96 + (i + 1) % 96, (j + 1) * 96 + i) for j in range(3) for i in range(96)], pan)
    for k in range(24):
        a = (k + .5) * PI / 12
        K.prim("uv_sphere", "c_wr", brass, None, loc=(1.32 * math.cos(a), wy(1.32 * math.cos(a)) + .01, 1.66 + 1.32 * math.sin(a)), scale=(.03,) * 3, segments=12, ring_count=8)
    for z in (.52,):                                  # belts of rivets round the whole cabin
        K.prim("torus", "c_belt", cream, None, loc=(0, 0, z), major_radius=rad * (.985 if z < 2.4 else .93), minor_radius=.035, major_segments=128)
        for k in range(56):
            a = k * 2 * PI / 56
            q = rad * (.985 if z < 2.4 else .93) - .03
            K.prim("uv_sphere", "c_rv", brass, None, loc=(q * math.sin(a), q * math.cos(a), z), scale=(.022,) * 3, segments=10, ring_count=6)
    # the door
    D = K.empty("door", (0, 2.16, 1.45))
    K.prim("torus", "d_ring", stl, D, rot=(PI / 2, 0, 0), major_radius=.74, minor_radius=.09, major_segments=96, minor_segments=20)
    K.prim("uv_sphere", "d_pl", pan, D, scale=(.72, .12, .72), segments=72, ring_count=40)
    for k in range(12):
        a = (k + .5) * PI / 6
        K.prim("cylinder", "d_b", brass, D, loc=(.60 * math.cos(a), -.085, .60 * math.sin(a)), rot=(PI / 2, 0, 0), radius=.032, depth=.05, vertices=6)
    Wh = K.empty("d_wheel", (0, -.24, 0), D)
    red = K.pbr("c_red", (.85, .03, .02), .28, coat=.8)
    K.prim("torus", "w_r", red, Wh, rot=(PI / 2, 0, 0), major_radius=.30, minor_radius=.034, major_segments=72, minor_segments=20)
    K.prim("cylinder", "w_h", brass, Wh, rot=(PI / 2, 0, 0), radius=.07, depth=.10, vertices=40, bevel=.015)
    K.prim("cylinder", "w_s", stl, Wh, loc=(0, .1, 0), rot=(PI / 2, 0, 0), radius=.04, depth=.2)
    for k in range(3):
        a = k * 2 * PI / 3 + .3
        K.tube("w_k", [(0, 0, 0), (.3 * math.cos(a), 0, .3 * math.sin(a))], .024, red, Wh)
    rnd = random.Random(11)
    # pipes + dials + buttons
    for k, (a, col) in enumerate(((.62, (.0, .35, .4)), (.74, (.8, .5, .05)), (-.62, (.7, .05, .03)), (-.72, (.0, .35, .4)), (-.82, (.8, .5, .05)))):
        m = K.pbr("c_p%d" % k, col, .3, coat=.5)
        s, c = math.sin(a) * 2.18, math.cos(a) * 2.18
        K.tube("pipe", [(s, c, 0), (s, c, 2.3), (s * .85, c * .85, 2.7), (0, .2, 2.93)], .042, m)
    dialf = K.pbr("c_df", (.95, .9, .75), .4, emit=(1, .75, .35), es=.35)
    ndl = K.pbr("c_nd", (.8, .03, .02), .4)
    leds = [K.pbr("c_l%d" % i, c, .3, emit=c, es=4) for i, c in enumerate(((1, .35, .05), (.1, .9, .55), (.15, .55, 1), (1, .8, .1)))]
    for sx in (-1, 1):
        for a, z in ((1.05, 1.95), (1.05, 1.5), (1.35, 1.72), (1.35, 1.27), (1.62, 1.95), (1.62, 1.5), (2.2, 2.0), (2.2, 1.5), (2.2, 1.05), (1.92, 1.75), (1.92, 1.25)):
            s, c = math.sin(sx * a) * 2.2, math.cos(a) * 2.2
            E = K.empty("dial", (s, c, z))
            E.rotation_euler = (0, 0, -sx * a)
            r = rnd.choice((.13, .16, .19))
            K.prim("cylinder", "dr", brass, E, rot=(PI / 2, 0, 0), radius=r, depth=.08, vertices=48, bevel=.02)
            K.prim("cylinder", "df", dialf, E, loc=(0, -.045, 0), rot=(PI / 2, 0, 0), radius=r * .82, depth=.01, vertices=48)
            K.prim("cube", "dn", ndl, E, loc=(0, -.056, r * .2), rot=(0, rnd.uniform(-1, 1), 0), scale=(.007, .004, r * .5), size=2)
        E = K.empty("desk", (sx * 1.72, .35, .92))
        E.rotation_euler = (.45, 0, -sx * 1.2)
        K.prim("cube", "dk", pan, E, scale=(.62, .30, .05), bevel=.03, size=2)
        for i in range(9):
            for j in range(4):
                K.prim("cylinder", "bt", rnd.choice(leds) if rnd.random() < .5 else cream, E, loc=(-.48 + i * .12, -.19 + j * .125, .06), radius=.032, depth=.03, vertices=20)
    # hanging lamp
    Lp = K.empty("lamp", (0, .35, 2.95))
    K.tube("cord", [(0, 0, 0), (0, 0, -.42)], .012, stl, Lp)
    K.prim("cone", "shade", K.pbr("c_sh", (.0, .30, .32), .3, coat=.8), Lp, loc=(0, 0, -.48), radius1=.20, radius2=.05, depth=.16, vertices=48, end_fill_type="NOTHING")
    K.prim("uv_sphere", "bulb", K.pbr("c_bu", (1, .8, .5), .3, emit=(1, .70, .32), es=9), Lp, loc=(0, 0, -.55), scale=(.05,) * 3)
    key = K.light("POINT", (0, 0, -.62), 95, (1, .72, .42), .07, None, Lp)
    alarm = K.light("POINT", (.0, 1.75, 2.45), 0, (1, .05, .02), .06)
    amb = K.light("AREA", (0, -1.0, 2.7), 26, (1, .62, .36), 1.6, (0, .3, 0))
    sea = K.light("AREA", (0, -2.05, 1.7), 34, (.10, .62, 1), 1.3, (0, 0, 1.4))
    K.light("AREA", (-1.9, -.2, 2.2), 30, (.55, .8, 1), .9, (0, 0, 1.4))
    return dict(door=D, wheel=Wh, lamp=Lp, key=key, alarm=alarm, amb=amb, sea=sea)


def knock(C, t, hits, side=0):
    """Shake the door and the lamp at each knock time."""
    d = 0.
    for h in hits:
        if t >= h:
            d += math.exp(-11 * (t - h)) * math.cos((t - h) * 60)
    C["door"].location = (0, 2.16 - .05 * d, 1.45 + .012 * d)
    C["wheel"].rotation_euler = (0, .16 * d, 0)
    last = [t - h for h in hits if h <= t]
    k = math.exp(-1.1 * last[0]) if last else 0
    C["lamp"].rotation_euler = (.05 * math.sin(t * 1.4) + .30 * k * math.sin(t * 6), .04 * math.sin(t * 1.1) + .2 * k * math.sin(t * 5), 0)
    C["key"].data.energy = 95 * (1 - .55 * min(1, max(0, d)))
    return d


def jelly(name, col, size, seed, n=9):
    """Glowing jellyfish: ribbed bell + ruffled arms + thin tentacles. Returns (root, bell, arms)."""
    rnd = random.Random(seed)
    R = K.empty(name)
    m = K.pbr(name + "m", col, .15, emit=col, es=.55, alpha=.42, coat=1.)
    core = K.pbr(name + "c", col, .3, emit=tuple(min(1, c * 1.2 + .15) for c in col), es=2.6)
    tm = K.pbr(name + "t", col, .3, emit=col, es=1.3)
    N, J = 64, 14
    v, f = [], []
    for j in range(J + 1):
        u = j / J
        a = u * 1.9
        r, z = math.sin(min(a, PI / 2)) * (1 - .12 * max(0, a - PI / 2) / .33), math.cos(a) * .85
        for i in range(N):
            th = 2 * PI * i / N
            q = 1 + .05 * math.cos(16 * th) * u
            v.append((r * q * math.cos(th), r * q * math.sin(th), z - .05 * abs(math.sin(8 * th)) * (u > .9)))
    for j in range(J):
        for i in range(N):
            f.append((j * N + i, j * N + (i + 1) % N, (j + 1) * N + (i + 1) % N, (j + 1) * N + i))
    bell = K.mesh(name + "b", v, f, m, R)
    K.prim("uv_sphere", "core", core, bell, loc=(0, 0, .30), scale=(.36, .36, .26), segments=32, ring_count=20)
    for k in range(16):                                    # glowing meridians
        th = 2 * PI * k / 16
        K.tube("mer", [(math.sin(a) * 1.005 * math.cos(th), math.sin(a) * 1.005 * math.sin(th), math.cos(a) * .86) for a in (.35, .7, 1.05, 1.4, 1.6)], .012, core, bell)
    T = K.empty(name + "T", (0, 0, 0), R)
    for k in range(n):
        th = 2 * PI * k / n
        ph = rnd.uniform(0, 6)
        L = rnd.uniform(2.4, 4.2)
        K.tube("ten", [((.86 + .12 * math.sin(ph + q * 1.1)) * math.cos(th) + .16 * math.sin(ph + q * 1.7), (.86 + .1 * math.cos(ph + q)) * math.sin(th), -.12 - L * q / 6) for q in range(7)],
               .020, tm, T, (1, .9, .8, .7, .6, .4, .15))
    for k in range(4):
        th = PI / 2 * k + .4
        ph = rnd.uniform(0, 6)
        K.tube("oral", [(.2 * math.cos(th) + .10 * math.sin(ph + q * 2.1), .2 * math.sin(th) + .10 * math.cos(ph + q * 1.9), .1 - q * .33) for q in range(8)],
               .075, m, T, (1, 1.2, .9, 1.2, .8, 1, .6, .2))
    R.scale = (size,) * 3
    return R, bell, T


def pulse(j, t, ph, sp=2.2):
    s = math.sin(t * sp + ph)
    j[1].scale = (1 + .10 * s, 1 + .10 * s, 1 - .10 * s)
    j[2].scale = (1 + .07 * s, 1 + .07 * s, 1 - .05 * math.sin(t * sp + ph - .8))
    j[2].rotation_euler = (.06 * math.sin(t * 1.1 + ph), .06 * math.cos(t * .9 + ph), 0)


def lunch(parent=None, name=None):
    """Ziad's lunch: a white plastic bag with a glass bottle and a sandwich. About .5 wide, origin at its middle."""
    R = K.empty("lunch", (0, 0, 0), parent)
    pl = K.pbr("l_bag", (.95, .97, 1.), .22, coat=.5, bump=.08, bscale=4, alpha=.80, sss=.1)
    rnd = random.Random(4)
    from mathutils import noise
    o = K.prim("uv_sphere", "l_b", pl, R, segments=96, ring_count=64)
    for v in o.data.vertices:
        x, y, z = v.co
        k = 1 + .10 * noise.noise(v.co * 1.7) - .13 * abs(noise.noise(v.co * 3.1))
        w = 1 if z < .3 else 1 - .45 * (z - .3) / .7          # gathered at the top
        v.co = (x * .25 * k * w, y * .17 * k * w, z * .27 * k)
    for s in (-1, 1):
        K.tube("l_h", [(s * .10, -.03, .22), (s * .13, -.03, .36), (s * .05, .0, .43), (s * .02, .03, .24)], .012, pl, R)
    gl = K.pbr("l_glass", (.02, .45, .18), .05, coat=1., alpha=.55)
    cap = K.pbr("l_cap", (.95, .15, .05), .3, coat=.5)
    b = K.empty("l_bottle", (.07, .02, .10), R)
    b.rotation_euler = (.12, .32, 0)
    K.prim("cylinder", "bb", gl, b, radius=.052, depth=.24, vertices=40, bevel=.018)
    K.prim("cone", "bs", gl, b, loc=(0, 0, .155), radius1=.05, radius2=.02, depth=.08, vertices=40)
    K.prim("cylinder", "bn", gl, b, loc=(0, 0, .215), radius=.02, depth=.07, vertices=32)
    K.prim("cylinder", "bc", cap, b, loc=(0, 0, .255), radius=.026, depth=.03, vertices=24, bevel=.005)
    br = K.pbr("l_bread", (.80, .45, .16), .7, bump=.3, bscale=40)
    gr = K.pbr("l_salad", (.15, .6, .06), .5)
    s = K.empty("l_sand", (-.09, -.02, .02), R)
    s.rotation_euler = (.2, -.3, .4)
    for z, m, h in ((-.035, br, .025), (0, gr, .010), (.035, br, .025)):
        K.prim("cube", "ls", m, s, loc=(0, 0, z), scale=(.085, .075, h), bevel=.02, size=2)
    return R
