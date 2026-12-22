"""FS-M001 «من على الباب؟», scene 11: this part is not from the film.

Lines: 0 Z this is not from the film | 1 Z this really happened | 2 Z in the 1990s the Japanese robot Kaiko went down into this trench | 3 Z and found a plastic bag | 4 B how deep | 5 Z near eleven thousand metres |
6 B and who came after it | 7 Z in 2022 the oceanographer Dawn Wright went to the deepest point, and saw a bottle | 8 B so the one who knocked was here before us | 9 Z we have seen only a speck of the deep floor | 10 Z but our bags got there first | 11 B I will take this one too.
"""
import math
import os
import random

try:
    import bpy
    import cast as C
    import kit as K
    import m001_knock as A
    import m002_button as B2
    import numpy as np
    import sea4 as Z4
    from mathutils import Matrix, Vector, noise
    from m001_knock import GLASS, GUARD, HANG, INK, MOUTH, UP, cam, hands, live, pair
    from m005_lights import dark, eyes_glow, specks, window_out
    from m006_press import grip
    from m007_fish import bottle_mesh
    from m010_bag import swim
    seg, ease, lerp = K.seg, K.ease, K.lerp
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
FULL = ()
CRT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "img", "crt.png")


def shots(T):
    w = T.w
    return [dict(t0=0, f=live(s_stop)), dict(t0=w(1) - .5, f=live(s_studio)), dict(t0=w(2) - .3, f=live(s_tv)), dict(t0=w(2, 4) - .1, f=live(s_kaiko)), dict(t0=w(3) - .5, f=live(s_found)), dict(t0=w(4) - .5, f=live(s_tape)),
            dict(t0=w(5) - .25, f=live(s_fall)), dict(t0=w(6) - .5, f=live(s_next)), dict(t0=w(7) - .3, f=live(s_white)), dict(t0=w(7, 10) - .25, f=live(s_brown)), dict(t0=w(8) - .8, f=live(s_here)),
            dict(t0=w(9) - .4, f=live(s_speck)), dict(t0=w(10) - .3, f=live(s_rain)), dict(t0=w(11) - .9, f=live(s_take))]


def old_bag(parent=None, col=(.72, .70, .58)):
    """An empty bag that has been down there for years."""
    R = C.lunch(parent)
    for n in ("l_bottle", "l_sand"):
        for o in bpy.data.objects[n].children_recursive:
            o.hide_render = True
    m = bpy.data.materials["l_bag"].node_tree.nodes["Principled BSDF"].inputs
    m["Base Color"].default_value = (*col, 1)
    m["Roughness"].default_value = .55
    m["Alpha"].default_value = 1
    return R


def s_stop(S, T):
    """The lamp is the only thing left on. Ziad stops acting and looks at us."""
    c = C.cabin()
    dark(c, 8)
    z, b = pair(c, .0, -.95, zy=-.35, by=.70)
    K.light("AREA", (-1.0, -1.7, 2.0), 26, (1, .95, .88), .6, (0, -.4, 1.5))
    K.light("AREA", (1.3, .4, 2.2), 12, (.4, .6, 1), .5, (0, -.3, 1.6))

    def anim(t, lt, u):
        C.knock(c, t, [])
        c["key"].data.energy = lerp(46, 5, ease(seg(lt, .3, .45)))
        k = ease(seg(lt, .55, 1.0))
        hands(z, HANG, HANG)
        K.face(z, brows=lerp(.6, .1, k), lids=lerp(.4, .05, k), jaw=T.amp(t, "Z"), yaw=lerp(-.55, .02, k), pitch=.02, blink=lt - .5)
        C.act(t, 0, look=(.4, .1), wide=.3, brow=-.8, yaw=.3, blink=lt - 1.5)
        cam((lerp(.40, .02, ease(u)), lerp(-1.95, -1.36, ease(u)), lerp(1.42, 1.54, u)), (.0, -.35, lerp(1.45, 1.54, u)), 30, roll=lerp(.05, .0, u))
        return {"depth": 10935}
    return anim


def s_studio(S, T):
    """Back, back, back: the submarine is a set in an empty studio. This part is real."""
    c = C.cabin()
    z, b = pair(c, .15, -.50, zy=-.35, by=.10)
    K.world((.030, .034, .050), 1)
    fl = K.pbr("sfl", (.16, .17, .20), .28, coat=.5, bump=.05, bscale=2)
    K.prim("cube", "sfl", fl, None, loc=(0, -5, -.16), scale=(30, 30, .05), size=2)
    wd, dk, stl = K.pbr("ply", (.62, .40, .20), .7, bump=.2, bscale=5), K.pbr("sdk", (.02, .022, .028), .5, coat=.3), K.pbr("sst", (.5, .52, .56), .25, 1.)
    n = 72                                                    # the raw edge of the set: plywood and struts
    v = []
    for i in range(n + 1):
        a = -PI * .06 + PI * 1.12 * i / n
        for r in (2.5, 3.0):
            v.append((r * math.cos(a), -1.75, 1.1 + r * math.sin(a) * .92))
    K.mesh("ply", v, [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(n)], wd)
    for s in (-1, 1):
        K.tube("st", [(s * 2.8, -1.7, 2.0), (s * 4.3, -1.2, -.1)], .05, wd)
        K.tube("st", [(s * 2.2, -1.7, 3.1), (s * 4.6, .4, -.1)], .05, wd)
    lens = K.pbr("sln", (1, 1, 1), .2, emit=(1, .90, .72), es=7)
    for x, y, h, e in ((-4.6, -5.2, 4.0, 900), (4.9, -4.4, 4.4, 900), (-3.4, -8.6, 3.0, 420), (3.0, -9.4, 3.6, 420)):   # film lamps on stands
        H = K.empty("lp", (x, y, h))
        H.rotation_euler = (Vector((0, -.5, 1.4)) - Vector((x, y, h))).to_track_quat("-Y", "Z").to_euler()
        K.prim("cylinder", "lb", dk, H, rot=(PI / 2, 0, 0), radius=.36, depth=.55, vertices=48, bevel=.05)
        K.prim("cylinder", "lf", lens, H, loc=(0, -.285, 0), rot=(PI / 2, 0, 0), radius=.31, depth=.02, vertices=48)
        for k in range(4):
            a = PI / 2 * k
            K.prim("cube", "bd", dk, H, loc=(.40 * math.cos(a), -.42, .40 * math.sin(a)), rot=(0, -a, 0), scale=(.012, .16, .26), size=2)
        K.prim("cylinder", "ls", stl, None, loc=(x, y, h / 2 - .1), radius=.03, depth=h, vertices=16)
        for k in range(3):
            a = 2 * PI * k / 3
            K.tube("lt", [(x, y, .7), (x + .7 * math.cos(a), y + .7 * math.sin(a), -.1)], .022, stl)
        K.light("SPOT", (x, y - .0, h), e, (1, .90, .74), .2, (0, -.5, 1.2), None, 44, .6)
    K.light("AREA", (-7, -11, 7.5), 2600, (1, .90, .75), 3, (0, -1, 1.4))
    K.light("AREA", (8, -9, 7), 1700, (.55, .72, 1), 3, (0, -1, 1.4))
    K.light("AREA", (0, 5, 8), 900, (.9, .4, .25), 5, (0, 6, 0))
    cy = K.pbr("cyc", (.10, .13, .20), .9)
    K.prim("cube", "cyc", cy, None, loc=(0, 9, 5), scale=(30, .05, 8), size=2)
    # a camera on rails
    CM = K.empty("cm", (1.35, -5.8, 1.45))
    CM.rotation_euler = (0, 0, .22)
    K.prim("cube", "c1", dk, CM, scale=(.20, .42, .24), bevel=.04, size=2)
    K.prim("cylinder", "c2", dk, CM, loc=(0, .58, 0), rot=(PI / 2, 0, 0), radius=.13, depth=.40, vertices=40, bevel=.02)
    for y in (-.22, .22):
        K.prim("cylinder", "c3", dk, CM, loc=(0, y - .1, .44), rot=(0, PI / 2, 0), radius=.24, depth=.12, vertices=48, bevel=.02)
    K.prim("uv_sphere", "c4", K.pbr("rec", (1, 0, 0), .3, emit=(1, .02, .02), es=9), CM, loc=(.15, -.43, .15), scale=(.025,) * 3)
    for k in range(3):
        a = 2 * PI * k / 3 + .3
        K.tube("ct", [(1.35, -5.8, 1.2), (1.35 + .8 * math.cos(a), -5.8 + .8 * math.sin(a), -.05)], .035, stl)
    for s in (-1, 1):
        K.prim("cube", "ra", stl, None, loc=(1.35 + s * .5, -7.5, -.07), scale=(.03, 4, .03), size=2)

    def anim(t, lt, u):
        C.knock(c, t, [])
        hands(z, HANG, HANG)
        K.face(z, brows=.1, lids=.05, jaw=T.amp(t, "Z"), yaw=0, pitch=0, blink=lt - 1.2)
        C.act(t, 0, look=(lerp(.2, -.2, u), .0), wide=.2, brow=-.6, yaw=.1, blink=lt - .9)
        e = ease(u)
        cam((lerp(.05, -2.6, e), lerp(-1.75, -15.5, e ** 1.15), lerp(1.55, 2.6, e)), (lerp(.12, .0, e), -.4, lerp(1.50, 1.75, e)), 30, roll=0)
        return {}
    return anim


def s_tv(S, T):
    """The nineties: a desk, a fat grey television, and something blue on it. We go in."""
    K.world((.02, .015, .02), 1)
    gr = K.pbr("bei", (.60, .55, .44), .5, bump=.08, bscale=60)
    dk = K.pbr("tdk", (.02, .02, .025), .3, coat=.6)
    wd = K.pbr("twd", (.33, .15, .05), .4, coat=.4, bump=.15, bscale=6)
    K.prim("cube", "ds", wd, None, loc=(0, .2, -.62), scale=(3.4, 1.4, .06), bevel=.02, size=2)
    K.prim("cube", "wl", K.pbr("twl", (.10, .13, .16), .8), None, loc=(0, 2.4, 1), scale=(7, .05, 4), size=2)

    def tv(x, y, s, rz):
        E = K.empty("tv", (x, y, -.55 + .62 * s))
        E.scale, E.rotation_euler = (s,) * 3, (0, 0, rz)
        K.prim("cube", "t1", gr, E, loc=(0, .1, 0), scale=(.80, .16, .62), bevel=.07, size=2)
        K.prim("cube", "t2", gr, E, loc=(0, .60, .02), scale=(.56, .45, .44), bevel=.12, size=2)
        K.prim("cube", "t3", dk, E, loc=(-.10, -.05, .04), scale=(.60, .03, .47), bevel=.06, size=2)
        n, v, uv = 24, [], []                                  # a bulging glass tube with the picture on it
        for a in range(n + 1):
            for q in range(n + 1):
                p, r = 2 * q / n - 1, 2 * a / n - 1
                v.append((-.10 + .52 * p * (1 - .03 * r * r), -.085 - .05 * (1 - .5 * p * p - .5 * r * r), .04 + .40 * r * (1 - .03 * p * p)))
                uv.append((q / n, a / n))
        F = [(a * (n + 1) + q, a * (n + 1) + q + 1, (a + 1) * (n + 1) + q + 1, (a + 1) * (n + 1) + q) for a in range(n) for q in range(n)]
        m = bpy.data.materials.get("crt")
        if m is None:
            m = bpy.data.materials.new("crt")
            m.use_nodes = True
            im = m.node_tree.nodes.new("ShaderNodeTexImage")
            im.image = bpy.data.images.load(CRT)
            b = m.node_tree.nodes["Principled BSDF"].inputs
            b["Base Color"].default_value, b["Roughness"].default_value, b["Coat Weight"].default_value, b["Emission Strength"].default_value = (.01, .01, .012, 1), .12, 1., 1.5
            m.node_tree.links.new(im.outputs[0], b["Emission Color"])
        o = K.mesh("scr", v, F, m, E)
        ul = o.data.uv_layers.new()
        for lp in o.data.loops:
            ul.data[lp.index].uv = uv[lp.vertex_index]
        for k in range(3):
            K.prim("cylinder", "kn", dk, E, loc=(.63, -.08, .34 - .20 * k), rot=(PI / 2, 0, 0), radius=.055, depth=.06, vertices=28, bevel=.01)
        for k in range(6):
            K.prim("cube", "gr", dk, E, loc=(.63, -.065, -.26 - .035 * k), scale=(.075, .008, .008), size=2)
        return E
    M = tv(0, .1, 1.15, 0)
    tv(-2.0, .45, .85, .35)
    tv(2.05, .45, .85, -.35)
    tape = [K.prim("cube", "vh", dk, None, loc=(1.05 + .02 * i, -.55, -.50 + .062 * i), rot=(0, 0, .2 + .13 * i), scale=(.26, .15, .03), bevel=.01, size=2) for i in range(4)]
    mug = K.prim("cylinder", "mg", K.pbr("mg", (.85, .10, .05), .25, coat=.8), None, loc=(-1.1, -.62, -.44), radius=.095, depth=.23, vertices=40, bevel=.015)
    K.light("AREA", (-2.6, -2.8, 2.6), 45, (1, .72, .42), 1, (0, 0, 0))
    scl = K.light("AREA", (-.1, -.9, .1), 18, (.25, .6, 1), .9, (0, -3, -.2))
    K.light("AREA", (3.2, -1.5, 2.2), 20, (.4, .6, 1), 1, (0, 0, 0))

    def anim(t, lt, u):
        scl.data.energy = 18 + 5 * math.sin(t * 31) * math.sin(t * 13)
        e = ease(u) ** 1.7
        cam((lerp(1.9, -.115, e), lerp(-4.3, -.78, e), lerp(1.1, .14, e)), (lerp(.0, -.115, e), 0, lerp(.02, .14, e)), 30, roll=lerp(-.07, 0, e))
        return {}
    return anim


def kaiko():
    """A box of floats, pipes and lamps on a very long cable (no names, no logos)."""
    R = K.empty("kai")
    ye, wh, dk, stl = K.pbr("ky", (.95, .50, .02), .35, coat=.4), K.pbr("kw", (.90, .90, .86), .4, coat=.3), K.pbr("kd", (.03, .035, .045), .4), K.pbr("ks", (.55, .58, .62), .25, 1.)
    K.prim("cube", "k1", ye, R, loc=(0, 0, .42), scale=(.72, 1.0, .24), bevel=.10, size=2)
    K.prim("cube", "k2", wh, R, loc=(0, 0, .10), scale=(.70, .98, .08), bevel=.03, size=2)
    for x in (-.62, .62):
        for y in (-.88, 0, .88):
            K.prim("cylinder", "k3", stl, R, loc=(x, y, -.32), radius=.035, depth=.80, vertices=20)
        K.prim("cylinder", "k4", stl, R, loc=(x, 0, -.72), rot=(PI / 2, 0, 0), radius=.05, depth=2.1, vertices=24, bevel=.02)
    K.prim("cube", "k5", dk, R, loc=(0, .1, -.26), scale=(.46, .62, .24), bevel=.05, size=2)
    for x in (-.30, .30):
        K.prim("cylinder", "k6", stl, R, loc=(x, .0, -.30), rot=(PI / 2, 0, 0), radius=.13, depth=1.5, vertices=32, bevel=.04)
    lm = K.pbr("kl", (1, 1, 1), .2, emit=(1, .97, .85), es=8)
    for x in (-.50, -.17, .17, .50):
        K.prim("cylinder", "k7", dk, R, loc=(x, -1.02, .02), rot=(PI / 2, 0, 0), radius=.09, depth=.18, vertices=32, bevel=.02)
        K.prim("cylinder", "k8", lm, R, loc=(x, -1.115, .02), rot=(PI / 2, 0, 0), radius=.07, depth=.015, vertices=32)
    ca = K.prim("cylinder", "k9", dk, R, loc=(0, -.98, -.26), rot=(PI / 2, 0, 0), radius=.12, depth=.26, vertices=40, bevel=.03)
    K.prim("uv_sphere", "ka", K.pbr("kg", (.02, .05, .10), .02, coat=1.), R, loc=(0, -1.10, -.26), scale=(.10, .05, .10))
    for s in (-1, 1):
        d = K.empty("kt", (s * .86, .45, .2), R)
        K.prim("torus", "kb", wh, d, rot=(PI / 2, 0, 0), major_radius=.21, minor_radius=.05, major_segments=48)
        p = K.empty("kp%d" % s, (0, 0, 0), d)
        for k in range(3):
            K.prim("cube", "kc", stl, p, loc=(.09 * math.cos(2 * PI * k / 3), 0, .09 * math.sin(2 * PI * k / 3)), rot=(.5, -2 * PI * k / 3, 0), scale=(.09, .01, .03), size=2)
    K.tube("tet", [(0, .1, .62), (.05, .15, 3), (.5, .4, 9), (.2, .8, 26)], .022, K.pbr("tt", (.95, .75, .05), .4), R)
    return R


def s_kaiko(S, T):
    """A robot on a string, going down a wall of rock that has no end."""
    K.world((.004, .018, .07), 1)
    K.Fog(9, 44, (.008, .035, .13), .65)
    rock = K.pbr("rk", (.10, .10, .15), .9, bump=.8, bscale=3, col2=(.17, .14, .17), cscale=.6)
    w = K.terrain("wall", rock, (30, 60), 260, lambda x, y: 2.2 * K.ridge(x * .13, y * .13, 4.) + .5 * K.fbm(x * .5, y * .5, 8.))
    w.rotation_euler = (PI / 2, 0, 0)
    w.location = (0, 6.2, 0)
    R = kaiko()
    bm = [K.prim("cone", "bm", K.beam_mat("kbm", (.75, .9, 1), .32, 2.0), R, loc=(x, -4.1, -.55), rot=(-PI / 2 + .12, 0, 0), radius1=1.3, radius2=.07, depth=6, vertices=48, end_fill_type="NOTHING") for x in (-.34, .34)]
    for o in bm:
        o.modifiers.clear()
        o.visible_shadow = False
    K.light("SPOT", (0, -1.2, 0), 900, (.85, .95, 1), .08, (0, -6, -1.2), R, 60, .6)
    K.light("AREA", (-3.5, -4, 4), 420, (1, .93, .82), 1.6, (0, 0, 0))
    K.light("AREA", (3, 3.8, 3), 520, (.25, .5, 1), 2.4, (0, 0, 0))
    st = specks(150, ((-7, 7), (-5, 5), (-6, 6)), 91, ((.8, .9, 1),), (.006, .02), 1.4)

    def anim(t, lt, u):
        for o, p, ph, v in st:
            o.location = (p.x, p.y, (p.z + 3.2 * lt + 6) % 12 - 6)
        w.location.z = (3.2 * lt) - 6
        R.rotation_euler = (.05 * math.sin(t * 1.7), .06 * math.sin(t * 1.3), .55 + .25 * math.sin(t * .6))
        R.location = (.10 * math.sin(t), 0, .06 * math.sin(t * 1.6))
        for s in (-1, 1):
            bpy.data.objects["kp%d" % s].rotation_euler = (0, t * 22 * s, 0)
        cam((lerp(-3.6, 1.6, ease(u)), lerp(-5.0, -5.6, u), lerp(3.0, -1.5, ease(u))), (0, 0, lerp(.5, .0, u)), 29, roll=lerp(-.12, .08, u))
        return {"depth": int(lerp(6200, 10600, u) // 10 * 10)}
    return anim


def s_found(S, T):
    """What the robot sees: grey floor, its own lamp, and a shape that does not belong."""
    K.world((.002, .005, .014), 1)
    K.Fog(3.5, 16, (.008, .020, .045), .7)
    Z4.ooze((.46, .43, .36), (.36, .34, .30), seed=31., n=260, size=(50, 50))
    R = old_bag(None, (.86, .87, .84))
    R.scale, R.rotation_euler = (1.35, 1.5, 1.0), (.30, .22, .5)
    R.location = (.1, 0, .17)
    mud = K.pbr("md", (.40, .37, .31), .95, bump=.5, bscale=9)
    for x, y, r in ((-.28, .14, .32), (.34, .12, .26), (.06, -.26, .18)):
        K.prim("ico_sphere", "md", mud, None, loc=(x, y, -.05), scale=(r, r * .9, r * .40), subdivisions=5)
    sp = K.light("SPOT", (-1.0, -4.6, 1.9), 620, (.9, .97, 1), .07, (.1, 0, .1), None, 40, .7)
    s2 = K.light("SPOT", (1.4, -4.4, 1.7), 300, (.9, .97, 1), .07, (.1, 0, .1), None, 34, .7)
    st = specks(150, ((-3, 3), (-4, 4), (0, 2.6)), 93, ((.9, .97, 1),), (.003, .010), 1.6)
    P = Z4.puffs(26, 9, (.55, .52, .45))

    def anim(t, lt, u):
        for o, p, ph, v in st:
            o.location = p + Vector((.25 * lt + .05 * math.sin(t * v + ph), 0, .05 * math.cos(t * v + ph)))
        sp.location.x = -1.0 + .3 * math.sin(t * 1.2)
        R.rotation_euler = (.30 + .02 * math.sin(t * 1.4), .22, .5)
        Z4.puff_move(P, (-.9, -.8, -.05), .5 + lt * .5, .9, .2)
        e = ease(u)
        cam((lerp(-1.5, .25, e) + .015 * math.sin(t * 7), lerp(-4.9, -2.15, e), lerp(1.35, .62, e) + .01 * math.sin(t * 9)), (lerp(.5, .06, e), 0, lerp(.35, .22, e)), 30, roll=lerp(.10, -.02, e) + .008 * math.sin(t * 5))
        return {"depth": 10898}
    return anim


def tape(z0=-60, z1=30):
    """A tailor's tape measure hanging down into the sea: marks, no numbers."""
    ye, bk, rd = K.pbr("tpy", (1, .72, .05), .55, sss=.1), K.pbr("tpb", (.02, .02, .03), .6), K.pbr("tpr", (.85, .05, .03), .6)
    E = K.empty("tape")
    K.prim("cube", "tp", ye, E, loc=(0, 0, (z0 + z1) / 2), scale=(.42, .012, (z1 - z0) / 2), size=2).modifiers.clear()
    n = int((z1 - z0) / .25)
    for i in range(n):
        big = i % 4 == 0
        K.prim("cube", "tm", rd if i % 20 == 0 else bk, E, loc=(-.42 + (.20 if big else .11), -.014, z0 + i * .25), scale=(.20 if big else .11, .004, .014 if big else .008), size=2).modifiers.clear()
    return E


def s_tape(S, T):
    """How deep? Burghi hangs on a tape measure and looks down between his arms."""
    K.world((.01, .05, .16), 1)
    K.Fog(8, 40, (.012, .06, .20), .55)
    tape(-40, 12)
    b = C.robot()
    b.location, b.scale, b.rotation_euler = (.02, -.42, -1.15), (.92,) * 3, (0, 0, .12)
    K.light("AREA", (-2.6, -3.6, 2.8), 210, (1, .93, .82), 1.2, (0, 0, 0))
    K.light("AREA", (3, 2.6, 1), 320, (.2, .6, 1), 1.6, (0, 0, 0))
    K.light("AREA", (0, -2, -4), 60, (.2, .4, 1), 2, (0, 0, 0))
    st = specks(110, ((-5, 5), (-3, 9), (-6, 5)), 95, ((.8, .9, 1),), (.006, .02), 1.5)

    def anim(t, lt, u):
        swim(st, t)
        k = ease(seg(lt, .1, .4))
        sw = .10 * math.sin(t * 2.1)
        b.rotation_euler = (0, sw, .12)
        b.location.x = .02 + .25 * sw
        C.act(t, T.amp(t, "B"), look=(.1, lerp(.0, -1, k)), wide=.5, brow=-.8, yaw=.12, nod=lerp(.0, .26, k), arms=(3.0, 3.0), blink=lt - 1.0)
        cam((lerp(-1.9, .9, ease(u)), lerp(-3.3, -2.7, u), lerp(1.4, .6, u)), (0, -.2, lerp(-.2, .1, u)), 27, roll=.12 - .16 * u)
        return {"depth": 10898}
    return anim


def s_fall(S, T):
    """The camera falls along the tape, through everything we met, down to the bag."""
    fog = K.Fog(7, 36, (.02, .2, .5), .55)
    tape(-46, 14)
    Z = -44
    Z4.ooze((.46, .43, .36), (.36, .34, .30), z=Z, seed=33., n=120, size=(40, 40))
    R = old_bag(None, (.86, .87, .84))
    R.location, R.scale, R.rotation_euler = (.75, -.5, Z + .22), (1.6,) * 3, (.2, .1, .4)
    js = [(C.jelly("fj%d" % i, A.COLS[i % 5], .7, i + 3), Vector((((-1) ** i) * 1.9, 1.2 + .5 * i, -9 - 7 * i)), i) for i in range(4)]
    key = K.light("AREA", (-2.6, -5, 0), 330, (1, .95, .86), 2, (0, 0, 0))
    K.light("SPOT", (-1.6, -4, Z + 4.4), 900, (.9, .96, 1), .1, (.7, -.5, Z), None, 40, .6)
    cols = [(.02, .34, .70), (.01, .12, .42), (.006, .04, .18), (.004, .014, .06)]

    def anim(t, lt, u):
        e = ease(min(1, u * 1.12)) ** 1.15
        q = min(2.999, e * 3)
        i = int(q)
        col = [lerp(a, b, q - i) for a, b in zip(cols[i], cols[i + 1])]
        K.world(col, 1)
        fog.col(col)
        z = lerp(5, Z + 1.35, e)
        key.location.z = z + 2
        key.data.energy = lerp(360, 60, e)
        for j, p, ph in js:
            C.pulse(j, t, ph)
            j[0].location = p
        cam((lerp(-1.8, .1, e), lerp(-3.7, -4.3, e), z), (lerp(.0, .55, e), -.2, lerp(z - 2.6, Z + .45, e)), 25, roll=lerp(-.20, .03, e))
        return {"depth": int(lerp(200, 10898, e) // 10 * 10) if e < .995 else 10898}
    return anim


def s_next(S, T):
    """Burghi, very still, with the blue of the window on his face."""
    c = C.cabin()
    dark(c, 9)
    z, b = pair(c, .92, .0, zy=.55, by=-.55)
    K.light("AREA", (-1.4, -1.7, 1.5), 30, (.30, .62, 1), .8, (0, -.5, 1.2))
    K.light("AREA", (1.2, -.3, 2.1), 14, (1, .72, .42), .5, (0, -.5, 1.2))

    def anim(t, lt, u):
        C.knock(c, t, [])
        c["key"].data.energy = 9
        C.act(t, T.amp(t, "B"), look=(lerp(-.5, .5, ease(seg(lt, .4, .9))), .1), wide=.25, brow=-.8, yaw=lerp(-.4, .15, ease(seg(lt, .4, 1.0))), tilt=.06, arms=(.2, .2), blink=lt - 1.3)
        hands(z, HANG, HANG)
        K.face(z, brows=.1, yaw=-.5, pitch=.04, blink=lt - .8)
        cam((lerp(-1.15, -.45, ease(u)), lerp(-1.9, -2.0, u), lerp(1.10, 1.25, u)), (.02, -.5, 1.20), 25, roll=-.05 + .07 * u)
        return {"depth": 10935}
    return anim


def white_sub():
    """A tall white submersible, flat like a suitcase, with a small round window low down."""
    R = K.empty("wsu")
    wh, dk, stl = K.pbr("ww", (.93, .94, .95), .25, coat=.8), K.pbr("wk", (.03, .035, .045), .35, coat=.4), K.pbr("wt", (.55, .58, .62), .22, 1.)
    K.prim("cube", "w1", wh, R, loc=(0, 0, .55), scale=(.55, 1.45, 1.05), bevel=.34, size=2)
    K.prim("cube", "w2", dk, R, loc=(0, 0, -.62), scale=(.40, 1.1, .22), bevel=.08, size=2)
    K.prim("uv_sphere", "w3", K.pbr("wti", (.50, .52, .55), .3, 1.), R, loc=(0, -.62, -.52), scale=(.60,) * 3, segments=64, ring_count=40)
    K.prim("torus", "w4", stl, R, loc=(0, -1.17, -.60), rot=(PI / 2 - .15, 0, 0), major_radius=.19, minor_radius=.05, major_segments=48)
    K.prim("uv_sphere", "w5", K.pbr("wgl", (1, .7, .35), .05, coat=1., emit=(1, .62, .25), es=1.4), R, loc=(0, -1.13, -.59), scale=(.17, .06, .17))
    lm = K.pbr("wl", (1, 1, 1), .2, emit=(1, .98, .9), es=9)
    for x in (-.42, .42):
        for z in (-.08, .30):
            K.prim("cylinder", "w6", dk, R, loc=(x, -1.42, z), rot=(PI / 2, 0, 0), radius=.10, depth=.22, vertices=32, bevel=.02)
            K.prim("cylinder", "w7", lm, R, loc=(x, -1.535, z), rot=(PI / 2, 0, 0), radius=.08, depth=.015, vertices=32)
    for s in (-1, 1):
        for y, z in ((-.7, 1.1), (.8, 1.1), (.9, .1)):
            K.prim("torus", "w8", dk, R, loc=(s * .66, y, z), rot=(0, PI / 2, 0), major_radius=.20, minor_radius=.045, major_segments=40)
            for k in range(3):
                K.prim("cube", "w9", stl, R, loc=(s * .66, y + .09 * math.cos(2 * PI * k / 3), z + .09 * math.sin(2 * PI * k / 3)), rot=(2 * PI * k / 3, 0, 0), scale=(.01, .09, .03), size=2)
        K.prim("cylinder", "wa", stl, R, loc=(s * .38, 0, -.98), rot=(PI / 2, 0, 0), radius=.05, depth=2.2, vertices=24, bevel=.02)
    return R


def s_white(S, T):
    """A white submersible falls slowly past us, one warm window in all that dark."""
    K.world((.003, .014, .055), 1)
    K.Fog(9, 44, (.006, .028, .10), .7)
    R = white_sub()
    for x in (-.42, .42):
        o = K.prim("cone", "bm", K.beam_mat("wbm", (.85, .95, 1), .34, 2.0), R, loc=(x, -4.9, -.75), rot=(-PI / 2 + .25, 0, 0), radius1=1.6, radius2=.08, depth=7, vertices=48, end_fill_type="NOTHING")
        o.modifiers.clear()
        o.visible_shadow = False
    K.light("AREA", (-4, -4.5, 4), 330, (.85, .93, 1), 2, (0, 0, 0))
    K.light("AREA", (4, 3.5, 2), 620, (.15, .45, 1), 2.4, (0, 0, 0))
    K.light("POINT", (0, -1.5, -.6), 24, (1, .65, .3), .1, None, R)
    st = specks(170, ((-8, 8), (-6, 12), (-6, 6)), 97, ((.8, .9, 1),), (.006, .022), 1.5)

    def anim(t, lt, u):
        for o, p, ph, v in st:
            o.location = (p.x, p.y, (p.z + 1.3 * lt + 6) % 12 - 6)
        R.rotation_euler = (.03 * math.sin(t * 1.1), .04 * math.sin(t * .9), lerp(-.95, .75, ease(u)))
        R.location = (0, 0, lerp(1.5, -.4, u))
        cam((lerp(1.8, -1.6, ease(u)), lerp(-7.6, -5.0, ease(u)), lerp(-1.5, .5, u)), (0, 0, lerp(.7, -.35, u)), 28, roll=lerp(.09, -.06, u))
        return {"depth": int(lerp(9300, 10880, u) // 10 * 10)}
    return anim


def s_brown(S, T):
    """The deepest point on Earth. Somebody had a drink."""
    K.world((.003, .009, .03), 1)
    K.Fog(6, 26, (.010, .026, .07), .7)
    Z4.ooze((.60, .52, .38), (.48, .40, .30), seed=35., n=220, size=(50, 50))
    B = K.empty("beer", (.0, .0, -.05))
    B.rotation_euler = (.0, .22, .3)
    gl = K.pbr("bgr", (.16, .055, .008), .06, coat=1., alpha=.82)
    prof = [(0, 0), (.165, 0), (.18, .02), (.18, .52), (.17, .60), (.11, .74), (.068, .84), (.062, .98), (.075, .985), (.075, 1.02), (.06, 1.03)]
    n = 64
    v = [(r * math.cos(2 * PI * i / n), r * math.sin(2 * PI * i / n), z) for r, z in prof for i in range(n)]
    K.mesh("bb", v, [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for j in range(len(prof) - 1) for i in range(n)], gl, B)
    lab = K.pbr("lbl", (.80, .74, .60), .8, bump=.3, bscale=14)
    K.mesh("lb", [(.183 * math.cos(-PI * .98 + PI * .96 * i / 40), .183 * math.sin(-PI * .98 + PI * .96 * i / 40), z) for z in (.16, .42) for i in range(41)], [(i, i + 1, 42 + i, 41 + i) for i in range(40)], lab, B)
    R = white_sub()
    R.location, R.rotation_euler = (3.6, 8.2, 2.1), (0, 0, -.42)
    sp = K.light("SPOT", (2.9, 6.2, 2.3), 1500, (1, .96, .88), .10, (0, 0, .3), None, 20, .6)
    K.light("AREA", (-2.6, -3.0, 2.0), 120, (.6, .8, 1), 1, (0, 0, .4))
    K.light("AREA", (2.0, -2.4, .9), 60, (1, .75, .45), .7, (0, 0, .4))
    st = specks(130, ((-5, 6), (-2.4, 10), (0, 4)), 99, ((.9, .95, 1),), (.004, .013), 1.5)
    b0 = T.w(7, 13) - T.w(7, 10) + .1

    def anim(t, lt, u):
        swim(st, t)
        sp.data.energy = lerp(120, 1700, ease(seg(lt, b0 - .5, b0 + .1)))
        R.location = (3.6 - .10 * lt, 8.2 - .25 * lt, 2.1 + .05 * math.sin(t))
        e = ease(u)
        cam((lerp(-3.0, -.55, e), lerp(-3.6, -2.5, e), lerp(.35, .52, e)), (lerp(1.6, .32, e), lerp(3, 0, e), lerp(1.2, .58, e)), 28, roll=lerp(-.07, .04, u))
        return {"depth": 10925}
    return anim


def s_here(S, T):
    """The guest was at home. We are the ones who knocked."""
    c, b = window_out(.0)
    b.scale = (1.0,) * 3
    z = C.ziad((.62, -.95, 0), .1)
    z.location.y = -.6
    R = old_bag(None, (.80, .79, .70))
    R.scale = (1.25,) * 3
    K.light("AREA", (-2.0, -4.8, 3.0), 50, (.9, .95, 1), 1.2, (0, -2.5, 1.5))
    K.light("AREA", (2.2, -3.8, .8), 26, (.25, .5, 1), 1, (0, -2.5, 1.5))
    st = specks(60, ((-2.5, 2.5), (-5, -2.6), (.2, 3)), 101, ((.8, .9, 1),), (.002, .007), 1.5)

    def anim(t, lt, u):
        swim(st, t, .05)
        c["key"].data.energy = 24
        C.act(t, T.amp(t, "B"), look=(lerp(-.7, .3, ease(seg(lt, 1.0, 2.6))), -.3), wide=.3, brow=-1, yaw=lerp(-.35, .20, ease(seg(lt, 1.0, 2.6))), nod=.10, tilt=.08, arms=(.3, .3), blink=lt - 1.7)
        hands(z, HANG, HANG)
        K.face(z, brows=.2, yaw=-.15, pitch=.10, blink=lt - 2.2)
        e = ease(seg(lt, .2, 3.6))
        R.location = (lerp(-1.25, .95, e), -3.2, 1.35 + .10 * math.sin(t * 1.1))
        R.rotation_euler = (.15 * math.sin(t * .9), .22 * math.sin(t * .8), .5 * t)
        cam((lerp(-.8, .6, ease(u)), lerp(-5.0, -4.6, u), lerp(1.4, 1.6, u)), (lerp(-.1, .12, u), -2.2, 1.56), 33, roll=lerp(.05, -.04, u))
        return {"depth": 10935}
    return anim


def s_speck(S, T):
    """One lit speck. The camera pulls back, and the rest of the planet is dark."""
    K.world((.0015, .002, .006), 1)
    K.Fog(400, 900, (0, 0, 0), .75)
    r0 = 10.
    m = K.pbr("glo", (.035, .055, .12), .75, bump=.6, bscale=2.2, col2=(.06, .08, .15), cscale=.35)
    G = K.prim("ico_sphere", "glo", m, None, subdivisions=7)
    for v in G.data.vertices:
        n = v.co.normalized()
        v.co = n * (r0 + .55 * (K.ridge(n.x * 2.2, n.y * 2.2, n.z * 2.2) - 1) + .10 * K.fbm(n.x * 9, n.y * 9, n.z * 9))
    G.data.update()
    d = Vector((.10, -1, .16)).normalized()
    p = d * r0 * 1.0
    hit, loc, nor, _ = G.ray_cast(d * 20, -d)
    p = loc if hit else p
    lp = K.light("SPOT", p + d * .75, 9, (1, .86, .55), .01, p, None, 40, .9)
    dot = K.prim("uv_sphere", "dt", K.pbr("dt", (1, .9, .6), .3, emit=(1, .82, .42), es=30), None, loc=p + d * .035, scale=(.035,) * 3)
    big = K.prim("uv_sphere", "hal", K.beam_mat("hal", (1, .75, .35), 1.3, 2.2), None, loc=p + d * .05, scale=(.16,) * 3, segments=32, ring_count=20)
    K.light("SUN", (-20, 4, 12), 3.6, (.35, .5, 1), .1, (0, 0, 0))
    K.light("SUN", (-3, -20, 6), .55, (.30, .42, 1), .3, (0, 0, 0))
    K.light("SUN", (16, 12, -4), 1.6, (.4, .3, .9), .1, (0, 0, 0))
    rnd = random.Random(4)
    sm = K.pbr("str", (1, 1, 1), .5, emit=(.8, .88, 1), es=3)
    for _ in range(260):
        a, q = rnd.uniform(0, 2 * PI), rnd.uniform(-1, 1)
        v = Vector((math.cos(a), abs(math.sin(a)) * .8 + .2, q)).normalized() * rnd.uniform(70, 110)
        K.prim("ico_sphere", "s", sm, None, loc=v, scale=(rnd.uniform(.05, .16),) * 3, subdivisions=1).modifiers.clear()
    g0 = T.w(9, 7) - T.w(9) + .4

    def anim(t, lt, u):
        e = ease(seg(lt, .1, g0 + .5))
        r = r0 + lerp(1.3, 24, e ** 2.3)
        a = lerp(-.42, .06, e)
        big.scale = (lerp(.16, .32, e) * (1 + .08 * math.sin(t * 6)),) * 3
        dot.scale = (lerp(.02, .09, e),) * 3
        cam((r * math.sin(a + .10), -r * math.cos(a + .10), lerp(2.6, 5.5, e)), tuple(p * lerp(1, .0, e)), lerp(30, 36, e), roll=lerp(-.12, .05, u))
        return {}
    return anim


def s_rain(S, T):
    """They are almost beautiful. They come down like jellyfish, one after the other."""
    K.world((.01, .08, .26), 1)
    K.Fog(7, 38, (.012, .10, .30), .7)
    R = old_bag(None, (.93, .95, .97))
    parts = [o for o in R.children if o.type in ("MESH", "CURVE")]
    m = bpy.data.materials["l_bag"].node_tree.nodes["Principled BSDF"].inputs
    m["Alpha"].default_value = .55
    m["Emission Color"].default_value = (.55, .75, 1, 1)
    m["Emission Strength"].default_value = .10
    tint = []
    for c in ((.95, .25, .30), (.98, .72, .15), (.20, .70, .95), (.35, .85, .45)):
        q = bpy.data.materials["l_bag"].copy()
        q.node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value = (*c, 1)
        tint.append(q)
    rnd = random.Random(12)
    B = []
    for i in range(120):
        E = K.empty("bg%d" % i)
        for o in parts:
            q = o.copy()
            bpy.context.scene.collection.objects.link(q)
            q.parent = E
            if i % 3 == 0:
                q.material_slots[0].link = "OBJECT"
                q.material_slots[0].material = tint[(i // 3) % 4]
        B.append((E, rnd.uniform(-9, 9), rnd.uniform(-1.5, 22), rnd.uniform(0, 16), rnd.uniform(.55, .95), rnd.uniform(0, 6), rnd.uniform(1.3, 2.4)))
    for o in parts:
        o.hide_render = True
    sub = K.submarine()
    sub.scale, sub.location = (.42,) * 3, (.3, 5.5, -.6)
    K.head_beams(sub, 700, .6, 8)
    K.light("SUN", (3, -6, 12), 2.4, (.75, .92, 1), .1, (0, 0, 0))
    K.light("AREA", (-6, -6, -5), 700, (.25, .4, 1), 5, (0, 4, 0))
    K.light("AREA", (6, 12, 6), 1500, (.4, .8, 1), 6, (0, 4, 0))

    def anim(t, lt, u):
        for E, x, y, z, v, ph, s in B:
            q = t * 1.9 + ph
            E.location = (x + .35 * math.sin(q * .5), y, (z - v * lt * 1.3) % 16 - 7)
            E.rotation_euler = (.25 * math.sin(q * .6), .30 * math.sin(q * .5), ph + .4 * lt)
            k = .10 * math.sin(q)
            E.scale = (s * (1 + k), s * (1 + k), s * 1.28 * (1 - 1.2 * k))
        sub.rotation_euler = (0, .05 * math.sin(t), lerp(.5, -.3, u))
        cam((lerp(-1.8, 1.5, ease(u)), lerp(-6.6, -4.2, u), lerp(-3.0, .6, ease(u))), (0, 5, lerp(2.6, .2, ease(u))), 25, roll=lerp(.10, -.06, u))
        return {}
    return anim


def s_take(S, T):
    """Very gently, the arm lifts it out of the mud. Underneath: clean ground, and one small knight."""
    K.world((.006, .02, .06), 1)
    K.Fog(6, 28, (.014, .045, .13), .6)
    Z4.ooze((.60, .52, .38), (.48, .40, .30), seed=37., n=160)
    R = old_bag(None, (.80, .79, .70))
    R.scale = (1.7,) * 3
    M = Z4.arm("arm", .95)
    N = Z4.knight()
    N["root"].scale, N["root"].rotation_euler = (.26,) * 3, (0, 0, 1.0)
    P = Z4.puffs(26, 11)
    K.light("AREA", (-3, -3.8, 3.4), 230, (1, .94, .82), 1.4, (0, 0, .5))
    K.light("AREA", (3.4, 3, 2.4), 430, (.2, .6, 1), 1.8, (0, 0, .5))
    K.light("AREA", (2.6, -3, .8), 40, (1, .6, .4), 1, (0, 0, .4))
    st = specks(100, ((-5, 5), (-2.5, 9), (0, 5)), 103, ((.9, .95, 1),), (.004, .014), 1.5)
    k0 = 1.0

    def anim(t, lt, u):
        swim(st, t)
        k = ease(seg(lt, k0, k0 + 2.0))
        d = 1 - ease(seg(lt, .0, k0 - .15))
        R.location = (0, 0, .30 + 1.25 * k)
        R.rotation_euler = (.30 * (1 - k), .10 * math.sin(t * 2) * k, .5 + .3 * k)
        M["root"].location, M["root"].rotation_euler = (2.35, .15, 1.72 + 1.25 * k + .5 * d), (0, 0, PI)
        Z4.arm_pose(M, (.12, .38, .45), 1.3, lerp(.12, .9, d))
        Z4.puff_move(P, (0, 0, -.05), max(0, lt - k0 - .1), 1.1, .25)
        N["root"].location = (-.10, -.12, .0)
        Z4.knight_move(N, t, .2, .4 * k, (0, .6 * k), 0, .5, lt - k0 - 1.4)
        cam((lerp(-2.4, -.4, ease(u)), lerp(-3.8, -4.4, u), lerp(.45, 1.0, u)), (lerp(.0, .15, u), 0, lerp(.5, 1.05, u)), 29, roll=lerp(-.06, .04, u))
        return {"depth": 10935}
    return anim


TITLE = None
SOURCES = [(2, 2, "JAMSTEC, Chiba et al., Marine Policy (2018)"), (3, 5, "Marine Policy (2018)"), (7, 7, "Dawn Wright, Challenger Deep (2022)"), (9, 9, "Science Advances (2025)")]


# ---------- sound ----------
def music_moves(T):
    return [("cut", 0, T.w(2) - .3), ("cut", T.w(3) - .4, T.we(3) + .4), ("lift", T.w(5), T.we(5)), ("cut", T.w(8) - .5, T.we(8) + .2), ("lift", T.w(10) - .2, T.we(10) + .5)]


def sfx(T):
    return [("clang", .35, -10), ("whoosh", T.w(1) - .4, -8), ("whoosh", T.w(2, 4) - .5, -8), ("rumble", T.w(2, 4), -8), ("bubble", T.w(2, 7), -4), ("boom", T.w(3, 1) - .1, -9), ("whoosh", T.w(5) - .1, -5), ("thud", T.we(5) - .1, -2),
            ("ding", T.w(7, 13) + .1, -9), ("rumble", T.w(9), -8), ("bubble", T.w(11) + .2, 0)]
