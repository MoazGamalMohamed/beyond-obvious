"""FILM 4, scene 9: the hit. The toys are over; this is the real thing.

Lines: (silence) 0 Z it fell in the sea, by Mexico | (the court hides its eyes) 1 Z ten minutes later a wave stood in the sea, higher than all our towers | 2 B this is no wave, this is a mountain of water | 3 Z in two days the waves reached most coasts of the world |
4 B and the hole? | 5 Z a hundred kilometres wide! | 6 B so that is how they died. in a moment | 7 Z no | 8 B no?! | 9 Z many lived through the hit. the real weapon was smaller. much smaller
"""
import math
import random

try:
    import bpy
    import numpy as np
    import cast as C
    import court as Q
    import kit as K
    import space3 as S3
    from f402_crowd import place
    from f403_accused import Smoke, stand
    from f404_charge import eiffel
    from f406_line import warm
    from f408_play import costume, earth, night
    from mathutils import Matrix, Vector
    from m001_knock import HANG, cam, hands, live
    seg, ease, lerp = K.seg, K.ease, K.lerp
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
FULL = ("s_coming", "s_dome")
SOURCES = [(0, 5, "University of Michigan (2022)")]
SKY = dict(top=(.02, .008, .02), mid=(.20, .03, .03), low=(.75, .16, .03), sun=None, k=.8)


def shots(T):
    w = T.w
    return [dict(t0=0, f=live(s_coming)), dict(t0=w(0) - .25, f=live(s_dome)), dict(t0=T.we(0) + .2, f=live(s_claws)), dict(t0=w(1) - .3, f=live(s_wave)), dict(t0=w(2) - .3, f=live(s_raft)),
            dict(t0=w(3) - .3, f=live(s_coasts)), dict(t0=w(4) - .3, f=live(s_edge)), dict(t0=w(5) - .3, f=live(s_crater)), dict(t0=w(6) - .3, f=live(s_candle)), dict(t0=w(7) - .3, f=live(s_no)),
            dict(t0=w(8) - .3, f=live(s_what)), dict(t0=w(9) - .3, f=live(s_after))]


def fire(k, i=0):
    c = ((1, .030, .002), (1, .10, .006), (1, .30, .03), (1, .80, .40))[i]
    return K.pbr("fre%d" % i, (.3, .05, .01), .6, emit=c, es=k * (.85 if i < 3 else 1), bump=1., bscale=3)


def vapour(name, col=(.85, .88, .95), k=.30):
    """Soft puffs: a ball that is thick in the middle and gone at its edge."""
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    nt = m.node_tree
    N, L = nt.nodes.new, nt.links.new
    lw, iv, pw, mu = N("ShaderNodeLayerWeight"), N("ShaderNodeMath"), N("ShaderNodeMath"), N("ShaderNodeMath")
    lw.inputs[0].default_value = .5
    iv.operation, iv.inputs[0].default_value = "SUBTRACT", 1.
    pw.operation, pw.inputs[1].default_value = "POWER", 2.2
    mu.operation, mu.inputs[1].default_value = "MULTIPLY", k
    L(lw.outputs[1], iv.inputs[1])
    L(iv.outputs[0], pw.inputs[0])
    L(pw.outputs[0], mu.inputs[0])
    p = nt.nodes["Principled BSDF"].inputs
    p["Base Color"].default_value, p["Roughness"].default_value = (*col, 1), 1.
    p["Emission Color"].default_value, p["Emission Strength"].default_value = (*col, 1), .12
    L(mu.outputs[0], p["Alpha"])
    return m


def lumps(ms, n=5):
    """Rough cloud lumps (not balls), a few shapes for every material; share them between many objects."""
    out = []
    for j, m in enumerate(ms):
        for i in range(n):
            o = K.prim("ico_sphere", "lmp", m, None, subdivisions=4, radius=1.)
            for w in o.data.vertices:
                d = w.co.normalized()
                w.co = d * (1 + .55 * K.fbm(d.x * 2.1 + 5 * i + j, d.y * 2.1, d.z * 2.1, 5))
            o.hide_render = True
            out.append(o.data)
    return out


def inst(data, par=None):
    o = bpy.data.objects.new("li", data)
    bpy.context.scene.collection.objects.link(o)
    o.parent = par
    return o


def s_coming(S, T):
    """A quiet beach. One small one looks up from a shell. Then a second sun."""
    dm = Q.dusk(top=(.01, .08, .22), mid=(.10, .32, .42), low=(1., .62, .30), sun=None)
    K.terrain("sd", K.pbr("sdm", (.80, .56, .32), .9, bump=.4, bscale=14, col2=(.66, .42, .22), cscale=2), (40, 12), 120, lambda x, y: .05 * K.fbm(x * .7, y * .7, 2, 4) - .06 * max(0, y - 1.6)).location.y = .4
    W = K.terrain("se", K.pbr("sem", (.0, .16, .26), .05, coat=1., bump=.6, bscale=2.2, col2=(.0, .26, .34), cscale=.6), (90, 60), 150, lambda x, y: .06 * math.sin(y * 1.4 + x * .2) + .03 * K.fbm(x, y, 1, 3))
    W.location = (0, 32, -.14)
    R, e = Q.baby((-.55, .0, .02), .5, 1.05)
    P = Q.plants([(-3.2, 1.0, 0, 1.0, "t"), (3.6, 1.4, 0, 1.1, "t")], 6)
    M = K.empty("mt")
    o = K.prim("ico_sphere", "m0", K.pbr("mtc", (.04, .025, .02), .9, bump=1., bscale=4, emit=(1, .10, .01), es=.10), M, subdivisions=6, radius=1.)
    for w in o.data.vertices:
        w.co *= 1 + .32 * K.fbm(w.co.x * 1.6, w.co.y * 1.6, w.co.z * 1.6, 5)
    r = random.Random(2)
    fm = [fire(1.0, 0), fire(1.6, 1), fire(2.6, 2)]
    LU = lumps(fm)
    FL = [(inst(LU[(i % 3) * 5 + i % 5]), r.uniform(0, 6.28), r.uniform(.3, 1.0), r.uniform(0, 1), r.uniform(.6, 1.2)) for i in range(150)]
    sun = K.light("SUN", (0, 0, 0), 1.2, (1, .62, .32), .03, (0, -.6, -.6))
    K.light("AREA", (-3, -4, 4), 320, (1, .86, .72), 2.5, (0, 0, .8))
    fl = K.light("AREA", (0, 6, 4), 0, (1, .85, .65), 6., (0, 0, .5))
    wh = K.prim("uv_sphere", "wh", K.pbr("whm", (1, 1, 1), 1., emit=(1, .96, .88), es=14.), None, segments=40, ring_count=24)
    e1 = T.w(0) - .25

    def anim(t, lt, u):
        Q.sway(P, t, 1 + 3 * u)
        k = seg(lt, .25, e1 - .12)
        q = k ** 1.7
        A, B = Vector((9.5, 60, 34)), Vector((1.2, 42, .5))
        M.location = A.lerp(B, q)
        d = (A - B).normalized()
        s = 3.1
        M.scale = (s,) * 3
        M.rotation_euler = (lt * 2, lt, 0)
        for o, a, rr, p, z in FL:
            h = (lt * 3 + p) % 1
            up = d.cross(Vector((0, 1, 0))).normalized()
            vv = d.cross(up)
            o.location = M.location + (up * math.cos(a) + vv * math.sin(a)) * rr * s * (1.05 - .8 * h) + d * (s * -.7 + 15 * h * (.3 + .7 * q))
            o.scale = (1.5 * z * (1 - h) + .01,) * 3
        sun.data.energy = 1.2 + 9 * q
        a = seg(lt, .45, .75)
        R.rotation_euler = (lerp(.25, -.30, ease(a)), 0, lerp(.5, 2.7, ease(a)))
        z = seg(lt, e1 - .13, e1)
        wh.location, wh.scale = B, (max(1e-3, 60 * z ** 2),) * 3
        sh = .05 * q * math.sin(lt * 50)
        cam((lerp(-.9, -.2, u), lerp(-3.6, -3.2, u), lerp(.75, .95, u) + sh), (lerp(.25, .5, q), 4, lerp(2.0, 1.75, q) + sh), 23, roll=lerp(.05, -.04, u) + .02 * sh)
        return {}
    return anim


def s_dome(S, T):
    """No sound up here. On the blue ball, a light opens like an eye."""
    night()
    G = earth(6.)
    G.location, G.rotation_euler = (0, 0, 0), (.25, 0, -.5)
    d = Vector((.10, -.80, .60)).normalized()                                          # the place of the hit
    E = K.empty("hit", d * 6.0)
    E.rotation_euler = d.to_track_quat("Z", "Y").to_euler()
    core = K.prim("uv_sphere", "c0", K.pbr("cr0", (1, 1, 1), .8, emit=(1, .82, .50), es=9.), E, segments=60, ring_count=40)
    r = random.Random(4)
    ms = [fire(.9, 0), fire(1.6, 1), fire(2.6, 2), K.pbr("smk", (.16, .10, .08), .95, col2=(.30, .18, .12), cscale=3)]
    P = []
    LU = lumps(ms)
    for i in range(520):
        a, el = r.uniform(0, 2 * PI), r.uniform(.12, 1.45) ** 1.0
        P.append((inst(LU[(0, 1, 3, 1, 0, 3, 2)[i % 7] * 5 + i % 5], E), a, el, r.uniform(.55, 1.15), r.uniform(.07, .20)))
    RG = [K.prim("torus", "rg", K.pbr("rgm", (1, .9, .8), .5, emit=(1, .60, .30), es=e), E, major_radius=1., minor_radius=.012, major_segments=100) for e in (3., 1.5)]
    JT = [(K.prim("cone", "jt", ms[1 + i % 2], E, radius1=.035, radius2=.002, depth=1., vertices=10), r.uniform(0, 2 * PI), r.uniform(.5, 1.25), r.uniform(.8, 1.6)) for i in range(60)]
    K.light("SUN", (0, 0, 0), 3.0, (1, .95, .88), .01, (.75, .45, -.45))
    lp = K.light("POINT", tuple(d * 8.0), 0, (1, .55, .22), .8)

    def anim(t, lt, u):
        k = 1 - math.exp(-1.5 * lt)
        G.rotation_euler.z = -.5 + lt * .01
        core.scale = (.10 + .95 * k, .10 + .95 * k, .08 + .70 * k)
        core.location.z = -.05
        for o, a, el, s, z in P:
            R = (.25 + 1.75 * k) * s
            o.location = (R * math.cos(a) * math.cos(el), R * math.sin(a) * math.cos(el), R * math.sin(el) * .95 - .12 * R * R * .4)
            q = z * (.5 + 1.7 * k)
            o.scale = (q, q, q)
        for i, o in enumerate(RG):
            R = 5.2 * (1 - math.exp(-(.55 - .18 * i) * lt))
            o.location.z = math.sqrt(max(0, 6.6 ** 2 - min(6.4, R) ** 2)) - 6.0 - .42
            o.scale = (R, R, 1 + 2 * R)
        for o, a, el, s in JT:
            R = .4 + 3.4 * k * s
            v = Vector((math.cos(a) * math.cos(el), math.sin(a) * math.cos(el), math.sin(el)))
            o.location = v * R
            o.rotation_euler = v.to_track_quat("Z", "Y").to_euler()
            o.scale = (1, 1, 1.1 * s * (1 - .3 * k))
        lp.data.energy = 5200 * k
        cam(tuple(d * lerp(17.5, 15.2, ease(u)) + Vector((lerp(-6.5, -4.0, u), 0, lerp(-3.5, -1.6, u)))), tuple(d * 5.6 + Vector((.3, 0, -.6))), 27, roll=lerp(.12, -.08, u))
        return {}
    return anim


def redcourt(seed, n=36, k=.8):
    h, P = Q.jungle(seed, n=n, r0=6.5, **SKY)
    return h, P


def s_claws(S, T):
    """Everybody hides behind their hands. The judge tries too. They do not reach."""
    h, P = redcourt(91, 40)
    Q.bench()
    J = Q.Rex()
    J.R.location = (0, 1.02, 2.85)
    B = [Q.baby((x, y, 0), a, 1.1) for x, y, a in ((-1.45, -.95, .1), (1.5, -.95, -.1))]
    b = Q.burghi(True)
    z = Q.ziad((.62, -1.15, 0), 0)
    gl = K.light("AREA", (0, -6, 3.4), 700, (1, .48, .18), 3., (0, 0, 1.6))
    K.light("AREA", (5, 1, 5), 260, (.5, .3, 1), 3., (0, 0, 1.6))

    def anim(t, lt, u):
        Q.sway(P, t, 3.)
        f = .75 + .25 * math.sin(lt * 21) * math.sin(lt * 13)
        gl.data.energy = 900 * f
        tr = math.sin(lt * 9)
        J.pose(t, look=(0, 0), lids=.02 if (lt % .9) > .12 else 1, wide=.6, pitch=.05, roll=.03 * tr, jaw=.25, arms=(1.5 + .15 * tr, 1.5 - .15 * tr))
        J.R.location.x = .01 * math.sin(lt * 40)
        place(b, -.45, -1.30, 0, 0)
        C.act(t, 0, look=(0, 0), wide=.9, brow=1, arms=(2.6, 2.6), nod=.08, blink=lt - .8)
        hands(z, ((.10, -.27, 1.72, .1, 1.2), (-.10, -.27, 1.72, .1, 1.2)), ((.17, -.27, 1.70, .1, 1.2), (-.10, -.27, 1.72, .1, 1.2)), ease(seg(lt, .7, .95)))
        K.face(z, brows=.8, lids=.15, jaw=.2, yaw=0, pitch=0, blink=9)
        cam((lerp(-1.1, .3, ease(u)), lerp(-4.6, -5.2, u), lerp(1.2, 1.7, u)), (0, 0, 1.78), 27, roll=lerp(-.05, .05, u))
        return {}
    return anim


def water(name="wv", c=(.005, .10, .12), c2=(.01, .24, .24)):
    return K.pbr(name, c, .08, coat=1., bump=.7, bscale=3.2, col2=c2, cscale=.8)


def wave_wall(H=9., w=60., n=170, m=70, seed=3):
    """A standing wall of sea with a curling white lip; its foot at z=0, it leans to -y."""
    v = []
    for j in range(m + 1):
        q = j / m
        for i in range(n + 1):
            x = -w / 2 + w * i / n
            hh = H * (1 + .10 * K.fbm(x * .10 + seed, 0, 1, 3)) * math.exp(-(x / (w * .55)) ** 2)
            z = hh * q
            y = 7.0 * (1 - q) ** 2.4 * -1 + 1.8 * math.sin(PI * q) - 2.6 * max(0, q - .72) ** 1.3 * 6
            y += .55 * K.fbm(x * .35, q * 5 + seed, 2, 4)
            v.append((x, y + 7 * 0, z))
    f = [(j * (n + 1) + i, j * (n + 1) + i + 1, (j + 1) * (n + 1) + i + 1, (j + 1) * (n + 1) + i) for j in range(m) for i in range(n)]
    return v, f


def foam(par, H, w, n=420, seed=5):
    r = random.Random(seed)
    m = K.pbr("fom", (.92, .97, .98), .9, sss=.2, bump=.6, bscale=8)
    pr = K.prim("ico_sphere", "fp", m, None, subdivisions=3, radius=1.)
    for q in pr.data.vertices:
        q.co *= 1 + .35 * K.fbm(q.co.x * 2, q.co.y * 2, q.co.z * 2, 3)
    pr.hide_render = True
    O = []
    for i in range(n):
        x = r.uniform(-w * .48, w * .48)
        o = bpy.data.objects.new("fo", pr.data)
        bpy.context.scene.collection.objects.link(o)
        o.parent = par
        hh = H * math.exp(-(x / (w * .55)) ** 2)
        O.append((o, x, hh, r.uniform(0, 1), r.uniform(.10, .42), r.uniform(-1, 1)))
    return O


def move_foam(O, t):
    for o, x, hh, p, s, y in O:
        q = (t * .22 + p) % 1
        o.location = (x, -3.0 - 2.0 * q + .5 * y, hh * (1.03 - .20 * q * q) + .3 * y)
        k = s * (.5 + 1.2 * q) * min(1, 6 * (1 - q)) + 1e-3
        o.scale = (k, k, k * .8)


def s_wave(S, T):
    """Our proudest towers stand in a row, like chess pieces on the beach."""
    Q.dusk(top=(.03, .02, .05), mid=(.25, .10, .10), low=(.95, .40, .14), sun=None, k=.9)
    W = K.terrain("se", water("sea"), (120, 60), 150, lambda x, y: .10 * K.fbm(x * .5, y * .5, 1, 4))
    W.location = (0, 14, 0)
    A = K.empty("wa", (0, 26, 0))
    v, f = wave_wall(H=17., w=80.)
    K.mesh("wv", v, f, water(), A)
    F = foam(A, 17., 80.)
    K.terrain("sd", K.pbr("sdm", (.62, .42, .26), .9, bump=.4, bscale=14), (50, 9), 90, lambda x, y: .05 * K.fbm(x * .7, y * .7, 2, 4)).location = (0, -1.5, .10)
    eiffel((-2.7, 1.0, .1), 1.0)
    gm = K.pbr("twg", (.55, .66, .74), .12, .9, coat=1.)
    # a needle of glass steps, a clock tower, a skyscraper with a mast
    N = K.empty("bk", (.10, 1.0, .1))
    for i in range(9):
        K.prim("cylinder", "n0", gm, N, loc=(.05 * math.sin(i * 2.1), .05 * math.cos(i * 2.1), .22 + .40 * i), radius=.36 * (1 - i / 10) + .02, depth=.44, vertices=9, bevel=.01)
    K.prim("cone", "n1", gm, N, loc=(0, 0, 4.05), radius1=.05, radius2=.004, depth=.95, vertices=12)
    Z = K.empty("clk", (2.75, 1.0, .1))
    br = K.pbr("clb", (.72, .52, .28), .8, bump=.4, bscale=18)
    K.prim("cube", "k0", br, Z, loc=(0, 0, .95), scale=(.27, .27, .95), bevel=.02, size=2)
    K.prim("cube", "k1", br, Z, loc=(0, 0, 2.05), scale=(.33, .33, .22), bevel=.02, size=2)
    K.prim("cylinder", "k2", K.pbr("clf", (1, .95, .8), .5, emit=(1, .7, .35), es=.8), Z, loc=(0, -.34, 2.05), rot=(PI / 2, 0, 0), radius=.18, depth=.03, vertices=48)
    for a, l in ((.6, .13), (-1.2, .09)):
        K.prim("cube", "k3", K.pbr("clh", (.02, .02, .03), .5), Z, loc=(l / 2 * math.sin(a), -.365, 2.05 + l / 2 * math.cos(a)), rot=(0, a, 0), scale=(.010, .006, l / 2), size=2)
    K.prim("cone", "k4", K.pbr("clr", (.10, .22, .20), .5), Z, loc=(0, 0, 2.70), rot=(0, 0, PI / 4), radius1=.46, radius2=.01, depth=.95, vertices=4)
    K.light("SUN", (0, 0, 0), 2.6, (1, .62, .36), .03, (.35, .75, -.40))
    K.light("AREA", (-3, -6, 5), 700, (1, .80, .62), 3., (0, 1, 1.6))

    def anim(t, lt, u):
        g = ease(seg(u, .02, .85))
        A.scale.z = lerp(.03, 1, g)
        A.location.y = lerp(33, 24, u)
        move_foam(F, lt)
        cam((lerp(-1.9, .7, ease(u)), lerp(-6.4, -7.6, u), lerp(.8, 1.2, u)), (0, 2, lerp(1.9, 4.6, ease(seg(u, .15, .85)))), 23, roll=lerp(.09, -.05, u))
        return {}
    return anim


def s_raft(S, T):
    """A surfer looks at his board. Then up. Then up. Then up."""
    Q.dusk(top=(.02, .03, .06), mid=(.10, .14, .18), low=(.60, .40, .26), sun=None, k=.9)
    W = K.terrain("se", water("sea", (.005, .13, .15), (.01, .30, .28)), (60, 30), 150, lambda x, y: .08 * K.fbm(x * .8, y * .8, 1, 4))
    W.location = (0, 8, 0)
    A = K.empty("wa", (0, 15, 0))
    v, f = wave_wall(H=19., w=70., seed=8)
    K.mesh("wv", v, f, water("wv2", (.005, .12, .13), (.01, .30, .27)), A)
    F = foam(A, 19., 70., seed=9)
    D = K.empty("brd")
    n = 40
    pts = [(.24 * math.sin(2 * PI * i / n) * (1 - .25 * math.cos(2 * PI * i / n)), .85 * math.cos(2 * PI * i / n)) for i in range(n)]
    m = K.pbr("bdm", (.98, .80, .12), .2, coat=1., col2=(.98, .30, .08), cscale=1.2)
    K.mesh("b0", [(x, y, z) for z in (0, .05) for x, y in pts], [tuple(range(n - 1, -1, -1)), tuple(range(n, 2 * n))] + [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)], m, D, smooth=False)
    b = Q.burghi(False)
    fl = K.pbr("rng", (.98, .22, .30), .35, coat=.6)
    K.prim("torus", "rn", fl, b, loc=(0, 0, .62), major_radius=.34, minor_radius=.10, major_segments=60, minor_segments=20)
    for k in range(6):
        K.prim("torus", "rs", K.pbr("rnw", (.98, .97, .95), .4), b, loc=(.34 * math.cos(k * PI / 3), .34 * math.sin(k * PI / 3), .62), rot=(PI / 2, 0, k * PI / 3), major_radius=.088, minor_radius=.022, major_segments=24)
    K.light("SUN", (0, 0, 0), 2.0, (1, .76, .52), .03, (.4, .6, -.5))
    K.light("AREA", (-2, -4, 4), 260, (1, .86, .72), 2., (0, 0, 1))

    def anim(t, lt, u):
        bob = .06 * math.sin(lt * 2.6)
        D.location, D.rotation_euler = (0, 0, .10 + bob), (.08 * math.sin(lt * 2.2), .08 * math.sin(lt * 1.7), .25)
        k = ease(seg(u, .35, .85))
        place(b, 0, 0, .16 + bob, lerp(0, .35, k))
        C.act(t, T.amp(t, "B"), look=(.2 * k, lerp(0, 1, k)), wide=.3 + .6 * k, brow=1, nod=-.42 * k, yaw=.2 * k, arms=(1.2 + .2 * math.sin(lt * 5), 1.2 - .2 * math.sin(lt * 5)), blink=lt - .6)
        A.location.y = lerp(16.5, 13.5, u)
        move_foam(F, lt + 3)
        z = ease(seg(u, .30, .95))
        cam((lerp(-1.1, .5, ease(u)), lerp(-2.7, -4.4, z), lerp(1.1, .45, z)), (0, 1, lerp(1.10, 4.0, z)), lerp(28, 21, z), roll=lerp(-.09, .06, u))
        return {}
    return anim


def s_coasts(S, T):
    """The rings run round the ball."""
    night()
    G = earth(3.)
    G.location = (0, 0, 0)
    for o in G.children:
        if o.name.startswith("cl"):
            o.hide_render = True
    d = Vector((-.30, -.86, .42)).normalized()
    R = []
    m = K.pbr("rgw", (.85, .97, 1), .4, emit=(.45, .80, 1), es=1.5)
    for i in range(6):
        n = 120
        cu = K.prim("torus", "rw", m, None, major_radius=1., minor_radius=.012, major_segments=n)
        cu.rotation_euler = d.to_track_quat("Z", "Y").to_euler()
        R.append(cu)
    hl = K.prim("uv_sphere", "hl", fire(2.2, 2), None, loc=d * 3.02, scale=(.10,) * 3, segments=24, ring_count=16)
    K.light("SUN", (0, 0, 0), 3.4, (1, .94, .86), .02, (.55, .75, -.35))
    K.light("AREA", (4, -5, 1), 300, (.3, .5, 1), 3., (0, 0, 0)).visible_glossy = False

    def anim(t, lt, u):
        for i, o in enumerate(R):
            a = 2.5 * seg(u, .06 * i, .62 + .075 * i) * (1 - .0)
            on = 0 < a < 2.49
            a = max(a, .01)
            o.location = d * 3.10 * math.cos(a)
            s = 3.10 * math.sin(a)
            o.scale = (s, s, 1.4 + s * .4) if on else (1e-4,) * 3
        hl.scale = (.09 + .02 * math.sin(lt * 9),) * 3
        a = lerp(-.9, .9, ease(u))
        cam((8.6 * math.sin(a), -8.6 * math.cos(a), lerp(3.4, 1.4, u)), (0, 0, 0), 32, roll=lerp(-.16, .12, u))
        return {}
    return anim


def ringhole(R=9., depth=3.2, size=60, n=230, seed=4):
    """The bowl: steep wall, a ring of broken peaks, glowing cracks at the bottom."""
    def f(x, y):
        d = math.hypot(x, y)
        q = d / R
        n1 = K.fbm(x * .35 + seed, y * .35, 1, 5)
        z = -depth * (1 - seg(q, .78, 1.02) ** .8) if q < 1.02 else 0
        z += 1.05 * math.exp(-((q - 1.06) / .10) ** 2)
        z += .95 * math.exp(-((q - .42) / .07) ** 2) * (.6 + 1.1 * abs(n1))
        z += .40 * n1 * (1 if q > .9 else .55)
        return z
    m = K.pbr("rhm", (.17, .10, .08), .95, bump=1., bscale=5, col2=(.32, .19, .13), cscale=1.2)
    return K.terrain("rh", m, (size, size), n, f), f


def melt(R, z, k=1.1):
    lv = K.pbr("mlt", (.30, .012, 0), .5, emit=(1, .055, 0), es=k * .62, bump=.6, bscale=3, col2=(.05, .01, .01), cscale=1.1)
    return K.prim("cylinder", "ml", lv, None, loc=(0, 0, z), radius=R, depth=.02, vertices=90)


def s_edge(S, T):
    """He leans over the edge with one wheel in the air."""
    Q.dusk(**SKY)
    o, f = ringhole(R=9.)
    melt(6.6, -3.05)
    b = Q.burghi(False)
    a = -.35
    p = Vector((-9.65 * math.cos(a), 9.65 * math.sin(a), 0))
    p.z = f(p.x, p.y) + .02
    K.light("AREA", (0, 0, -1.5), 1500, (1, .28, .05), 6., tuple(p))
    K.light("AREA", (p.x - 3, p.y - 4, 5), 330, (1, .72, .55), 2., tuple(p + Vector((0, 0, 1))))
    K.light("SUN", (0, 0, 0), .8, (.8, .5, .6), .1, (.4, .4, -.7))
    SM = Smoke(30, 4, (.16, .09, .08), .5)
    r = random.Random(4)
    ST = [(K.prim("ico_sphere", "sn", K.pbr("snm", (.25, .15, .11), .9), None, subdivisions=1, radius=.04), r.uniform(0, 1), r.uniform(-.25, .25)) for _ in range(9)]
    ang = math.atan2(-p.y, -p.x) + PI / 2

    def anim(t, lt, u):
        w = .10 * math.sin(lt * 6)
        b.location, b.rotation_euler = tuple(p + Vector((.30, .10, 0))), (.16 + w * .5, 0, .85)
        C.act(t, T.amp(t, "B"), look=(.2, -.7), wide=.7, brow=1, nod=.25, arms=(1.8 + 3 * w, 1.8 - 3 * w), blink=lt - .8)
        SM.move(t, (-1.5, 1, -2.6), 6., .16)
        for o_, q, x in ST:
            h = (lt * .8 + q) % 1
            o_.location = p + Vector((.7 + 1.2 * h, .2 + x, -.05 - 2.6 * h * h))
        cam((p.x + lerp(-1.7, -.6, ease(u)), p.y + lerp(-3.2, -3.0, u), p.z + lerp(1.4, 2.1, u)), (p.x + lerp(.7, 1.1, u), p.y + 1, p.z + .85), 25, roll=lerp(.11, -.07, u))
        return {}
    return anim


def s_crater(S, T):
    """To cross it, drive for an hour. A very small van has begun."""
    Q.dusk(**SKY)
    o, f = ringhole(R=9., seed=6)
    melt(6.4, -2.95, 1.2)
    v = K.empty("van")
    wh, rd, bk = K.pbr("vnw", (.95, .93, .88), .3, coat=.8), K.pbr("vnr", (.95, .30, .06), .3, coat=.8), K.pbr("vnk", (.02, .02, .03), .6)
    K.prim("cube", "v0", wh, v, loc=(0, 0, .16), scale=(.22, .10, .10), bevel=.03, size=2)
    K.prim("cube", "v1", rd, v, loc=(0, 0, .11), scale=(.225, .104, .035), bevel=.01, size=2)
    K.prim("cube", "v2", K.pbr("vng", (.10, .35, .50), .05, coat=1.), v, loc=(.14, 0, .20), scale=(.085, .103, .035), bevel=.01, size=2)
    for x in (-.13, .13):
        for y in (-.10, .10):
            K.prim("cylinder", "v3", bk, v, loc=(x, y, .05), rot=(PI / 2, 0, 0), radius=.05, depth=.04, vertices=24)
    D = Smoke(26, 6, (.42, .26, .18), .10)
    K.light("AREA", (0, 0, 1.5), 2400, (1, .26, .04), 9., (0, 0, -3))
    K.light("SUN", (0, 0, 0), 1.7, (1, .55, .40), .05, (.6, .5, -.45))
    K.light("AREA", (-10, -14, 8), 1500, (1, .66, .48), 5., (-3, -9, 0))
    SM = [Smoke(26, 9 + i, (.15, .085, .08), .7) for i in range(3)]

    def anim(t, lt, u):
        a = lerp(-2.05, -1.20, u)
        R = 10.9
        p = Vector((R * math.cos(a), R * math.sin(a), 0))
        p.z = f(p.x, p.y) + .04 + .02 * abs(math.sin(lt * 15))
        v.location, v.rotation_euler = p, (0, .05 * math.sin(lt * 9), a + PI / 2)
        v.scale = (1.7,) * 3
        q = Vector((R * math.cos(a - .05), R * math.sin(a - .05), p.z))
        D.move(t, tuple(q), .9, 1.1)
        for i, s in enumerate(SM):
            s.move(t + i, (4 * math.cos(2.1 * i), 4 * math.sin(2.1 * i) + 2, -2.6), 7., .13)
        k = ease(u)
        cam((lerp(-5.6, 1.5, k), lerp(-13.4, -19.5, k), lerp(1.7, 9.2, k)), (lerp(-3.2, 0, k), lerp(-6, -1.0, k), lerp(.5, -1.6, k)), 25, roll=lerp(-.09, .05, u))
        return {}
    return anim


def s_candle(S, T):
    """He takes off the wig."""
    h, P = redcourt(96, 30)
    b = Q.burghi(True)
    W = bpy.data.objects["bwig"]
    stand((-.05, -.32, -.18))
    K.prim("cylinder", "cd", K.pbr("cdl", (.96, .90, .78), .4, sss=.5), None, loc=(-.27, -.42, .97), radius=.045, depth=.24, vertices=32, bevel=.01)
    fl = K.prim("uv_sphere", "fm", fire(6., 3), None, loc=(-.27, -.42, 1.15), scale=(.020, .020, .050), segments=20, ring_count=16)
    lp = K.light("POINT", (-.27, -.50, 1.18), 12, (1, .55, .20), .04)
    K.light("AREA", (2.5, -4, 3.5), 130, (.55, .45, 1), 2., (0, 0, 1.2))
    K.light("AREA", (-4, 4, 4), 420, (1, .30, .12), 3., (0, 0, 1.2))

    def anim(t, lt, u):
        Q.sway(P, t, .6)
        place(b, .06, .14, .06, .05)
        k = ease(seg(lt, .7, 1.3))
        C.act(t, T.amp(t, "B"), look=(-.25, lerp(0, -.5, u)), wide=-.05, brow=-.9, nod=.12 * u, tilt=.05, arms=(lerp(.3, 1.6, k), .3), blink=lt - 1.1)
        W.location, W.rotation_euler = (lerp(0, .30, k), lerp(.03, -.42, k), lerp(.33, -.42, k) + .25 * math.sin(PI * k)), (.5 * k, .4 * k, 0)
        f = 1 + .10 * math.sin(lt * 11) + .06 * math.sin(lt * 23)
        fl.scale = (.020, .020, .050 * f)
        fl.rotation_euler.y = .10 * math.sin(lt * 7)
        lp.data.energy = 12 * f
        cam((lerp(.8, -.15, ease(u)), lerp(-2.2, -1.9, u), lerp(1.35, 1.25, u)), (-.04, 0, 1.18), 31, roll=lerp(.06, -.04, u))
        return {}
    return anim


def s_no(S, T):
    h, P = redcourt(97, 26)
    z = Q.ziad((0, 0, 0), .05)
    warm(.75, (0, 0, 1.5))

    def anim(t, lt, u):
        Q.sway(P, t, .8)
        hands(z, HANG)
        K.face(z, brows=-.25, lids=-.15, jaw=T.amp(t, "Z"), yaw=lerp(.20, .02, ease(seg(lt, .05, .5))), pitch=.03, blink=lt - .15)
        cam((lerp(-.5, -.1, ease(u)), lerp(-1.25, -.95, ease(u)), lerp(1.52, 1.60, u)), (.02, 0, 1.63), 32, roll=lerp(-.06, .02, u))
        return {}
    return anim


def s_what(S, T):
    """His head jumps off its spring."""
    h, P = redcourt(98, 26)
    b = Q.burghi(True)
    V = Q.Volcano(.85)
    V.R.location, V.R.rotation_euler.z = (1.25, 1.1, 0), -.15
    warm(.95, (0, 0, 1.3))
    H = bpy.data.objects["b_head"]
    z0 = H.location.z

    def anim(t, lt, u):
        Q.sway(P, t)
        a = max(0, lt - .28)
        place(b, -.30, 0, 0, .10)
        C.act(t, 1.2 * T.amp(t, "B"), look=(.1, .2), wide=.9, brow=1, arms=(1.5, 1.5), tilt=.10 * math.sin(16 * a) * math.exp(-3 * a), blink=9)
        H.location.z = z0 + .34 * math.exp(-3.0 * a) * abs(math.sin(11 * a)) * (a > 0)
        V.pose(t, look=(-.8, .3), wide=.8, brow=.6, smile=-.2, hop=.12 * math.sin(PI * seg(lt, .3, .6)), blink=lt - .9)
        cam((lerp(-.9, .3, ease(u)), lerp(-2.5, -2.2, u), lerp(1.1, 1.35, u)), (.10, 0, lerp(1.30, 1.25, u)), 28, roll=lerp(.12, -.08, u))
        return {}
    return anim


def s_after(S, T):
    """They come out of the smoke. Alive. And something soft begins to fall."""
    Q.dusk(top=(.02, .014, .02), mid=(.10, .05, .05), low=(.55, .18, .06), sun=(-.25, 1, .13), k=.8)
    K.terrain("gr", K.pbr("grm", (.12, .085, .08), .95, bump=.9, bscale=9, col2=(.22, .15, .12), cscale=1.4), (50, 40), 150, lambda x, y: .10 * K.fbm(x * .5, y * .5, 3, 4))
    r = random.Random(4)
    tk = K.pbr("trk", (.03, .02, .02), .95, bump=1., bscale=12)
    for i in range(15):                                                               # burnt trunks
        x, y = r.uniform(-7, 7), r.uniform(3.2, 9)
        h_ = r.uniform(1.6, 4.2)
        K.tube("tr", [(x, y, 0), (x + r.uniform(-.2, .2), y, h_ * .5), (x + r.uniform(-.5, .5), y, h_)], r.uniform(.09, .17), tk, taper=(1.2, .8, .35))
    A = [Q.trike((-.9, 2.2, 0), .15, .95), Q.longneck((1.7, 4.2, -.3), -.1, .62), Q.baby((.35, 1.5, 0), -.05, 1.1), Q.baby((-2.2, 2.0, 0), .25, 1.0)]
    SM = [Smoke(24, 20 + i, (.13, .10, .10), .42) for i in range(4)]
    am = K.pbr("ash", (.62, .58, .56), .95)
    pr = K.prim("ico_sphere", "as", am, None, subdivisions=1, radius=1.)
    pr.hide_render = True
    AS = []
    for i in range(420):
        o = bpy.data.objects.new("ap", pr.data)
        bpy.context.scene.collection.objects.link(o)
        s = r.uniform(.004, .012)
        o.scale = (s * 1.4, s, s * .6)
        AS.append((o, r.uniform(-4, 4), r.uniform(-2.6, 5), r.uniform(0, 1), r.uniform(.6, 1.3)))
    G = K.prim("ico_sphere", "gn", K.pbr("gnm", (.55, .46, .42), .85, bump=.8, bscale=6, col2=(.30, .24, .24), cscale=3), None, subdivisions=6, radius=.055)
    for w in G.data.vertices:
        w.co *= 1 + .45 * K.fbm(w.co.x * 40, w.co.y * 40, w.co.z * 40, 4)
    K.light("SUN", (0, 0, 0), 1.8, (1, .42, .18), .06, (.22, -.85, -.32))
    K.light("AREA", (-2.5, -4, 4), 330, (.85, .70, .75), 2.5, (0, 1.5, 1))
    L = K.light("POINT", (-.5, -2.6, 1.7), 3.0, (1, .75, .5), .06)
    k0 = T.w(9, max(1, len(T.lines[9]["words"]) - 3)) - T.w(9) + .1

    def anim(t, lt, u):
        for i, (R, e) in enumerate(A):
            R.location.y = (2.2, 4.2, 1.5, 2.0)[i] + lerp(1.7, 0, ease(seg(u, 0, .7))) + .0
            R.location.z = (0, -.3, 0, 0)[i] + .04 * abs(math.sin(lt * 3.6 + i))
            R.rotation_euler.y = .04 * math.sin(lt * 3.6 + i)
            R.rotation_euler.x = -.14 * seg(u, .55, .75)
        for i, s in enumerate(SM):
            s.move(t + i * 2, (-3.4 + 2.3 * i, 4.6, 0), 3.2, .15)
        for o, x, y, p, s in AS:
            q = (lt * .10 * s + p) % 1
            o.location = (x + .2 * math.sin(lt * s + p * 9), y, 3.6 - 3.6 * q)
        k = ease(seg(lt, k0 - .4, k0 + 1.1))
        c = Vector((lerp(-1.0, -.1, ease(u)), lerp(-3.4, -3.0, u), lerp(1.0, 1.35, u)))
        G.location = c + Vector((lerp(.75, .14, k), lerp(1.3, .62, k), lerp(1.3, .015, k) + .008 * math.sin(lt * 3)))
        G.rotation_euler = (lt * .8, lt * 1.1, 0)
        L.location = G.location + Vector((-.30, -.40, .25))
        L.data.energy = 3.0 * k
        cam(tuple(c), (c.x + .12, 1.2, lerp(1.0, 1.25, u)), 26, roll=lerp(.07, -.05, u))
        return {}
    return anim
