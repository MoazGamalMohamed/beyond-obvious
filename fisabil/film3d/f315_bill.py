"""FILM 3, scene 15: the bill, and the next call.

Lines: 0 B is the leak closed now? I have a new tape | 1 Z no. had we closed it, nobody would have known there is a sea here | 2 B so the most beautiful thing in it... is the break! | 3 Z write on the bill: never to be mended |
4 B in our place, would you go down to the sea, or leave it in peace? | 5 Z hello? a crime? when? | 6 Z sixty six million years ago! | 7 B and who is the victim? | 8 Z the dinosaurs. follow us, and do not go near the window! | 9 B why?
"""
import math
import os
import random

try:
    import bpy
    import numpy as np
    import cast as C
    import f214_moon as M14
    import kit as K
    import space3 as S3
    import vents as V
    from f301_drop import WHEEL, drive
    from f303_powder import field, pair
    from f306_ring import plume, space
    from mathutils import Vector
    from m001_knock import HANG, cam, hands, live
    seg, ease, lerp = K.seg, K.ease, K.lerp
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
FULL = ()
SOURCES = [(1, 1, "NASA"), (6, 8, "Science 2013")]
IMG = os.path.join(os.path.dirname(os.path.abspath(__file__)), "img")


def shots(T):
    w = T.w
    return [dict(t0=0, f=live(s_tape)), dict(t0=w(1) - .3, f=live(s_no)), dict(t0=w(1, 1) - .1, f=live(s_plug)), dict(t0=w(2) - .3, f=live(s_so)), dict(t0=w(2, 3) - .3, f=live(s_gold)),
            dict(t0=w(3) - .3, f=live(s_bill)), dict(t0=w(4) - .3, f=live(s_you)), dict(t0=w(4, 3) - .3, f=live(s_scale)), dict(t0=w(5) - .55, f=live(s_hello)), dict(t0=w(6) - .3, f=live(s_back)),
            dict(t0=w(7) - .3, f=live(s_victim)), dict(t0=w(8) - .3, f=live(s_rex)), dict(t0=w(8, 1) - .2, f=live(s_follow)), dict(t0=w(9) - .35, f=live(s_eye))]


def reel(col=(1, .30, .02)):
    E = K.empty("reel")
    m = K.pbr("rlm", col, .35, coat=.8)
    K.prim("torus", "r0", m, E, rot=(PI / 2, 0, 0), major_radius=.27, minor_radius=.085, major_segments=90, minor_segments=24).scale = (1, 1, 1.5)
    K.prim("torus", "r1", K.pbr("rlw", (.90, .78, .55), .7), E, rot=(PI / 2, 0, 0), major_radius=.19, minor_radius=.016, major_segments=80).scale = (1, 1, 6)
    return E


def s_tape(S, T):
    """The biggest roll of tape in the solar system, and one hopeful eye through its hole."""
    g, h, F = field(151., sat=(-15, 55, 13), r=11.)
    b = S3.burghi()
    b.location = (0, 0, h(0, 0))
    R = reel()
    S3.lights(.9, (0, 0, 1.1))

    def anim(t, lt, u):
        F.move(t)
        k = ease(seg(u, .45, .65))
        R.location = (lerp(.03, .46, k), lerp(-.56, -.45, k), h(0, 0) + lerp(1.27, 1.02, k) + .02 * math.sin(t * 5))
        R.rotation_euler = (0, lt * 1.4, lerp(0, -.25, k))
        C.act(t, T.amp(t, "B"), look=(.1, .1), wide=.6, brow=.8, tilt=.08 * math.sin(t * 4), arms=(lerp(1.4, .3, k), 1.5), blink=lt - 1.1)
        cam((lerp(-.8, .5, ease(u)), lerp(-2.5, -2.2, u), lerp(1.3, 1.1, u)), (.08, 0, 1.12), 29, roll=lerp(.08, -.05, u))
        return {}
    return anim


def s_no(S, T):
    """One finger."""
    g, h, F = field(152., sat=(15, 55, 14), r=11.)
    z = S3.ziad((0, 0, h(0, 0)), 0)
    S3.lights(.9, (0, 0, 1.4))

    def anim(t, lt, u):
        F.move(t)
        hands(z, (HANG[0], (-.40, -.35, 1.45 + .02 * math.sin(lt * 14), -1.2, .2)))
        K.face(z, brows=.5, lids=.1, jaw=T.amp(t, "Z"), yaw=.22 * math.sin(lt * 9) * (1 - seg(lt, .5, .9)), blink=lt - 1.)
        S3.wear(z)
        cam((lerp(.6, -.1, ease(u)), lerp(-2.3, -1.9, u), 1.5), (0, 0, 1.50), 30, roll=lerp(-.06, .04, u))
        return {}
    return anim


def s_plug(S, T):
    """With tape on the crack, the moon is a dull white ball. The tape snaps, and the hidden sea signs its name in the sky."""
    space()
    M = K.empty("mn", (0, 0, 0))
    M14.moon(M, 1.5)
    J = plume(M, 9000, 3.4, 1.15, 1.5, es=1.7)
    tp = K.pbr("tpe", (1, .28, .02), .4, coat=.7)
    TP = []
    for a in (-.55, .55):
        e = K.empty("tp", (0, 0, -1.47))
        K.prim("cube", "tpq", tp, e, scale=(.62, .15, .03), rot=(0, 0, a), bevel=.008, size=2)
        TP.append(e)
    G = V.glow("sg", (.05, .6, 1), .75, (0, .3, -2.2), (1.5, .8, 1.5))
    K.light("SUN", (0, 0, 0), 2.6, (1, .95, .86), .02, (.6, .75, -.2))
    K.light("AREA", (-3, -4, -1), 120, (.35, .6, 1), 2, (0, 0, 0))
    M14.matte()
    p = max(.6, T.w(1, 4) - T.w(1, 1) + .1)

    def anim(t, lt, u):
        k = seg(lt, p, p + .5)
        sh = .02 * seg(lt, p - .5, p) * (1 - k)
        M.location = (sh * math.sin(lt * 90), 0, sh * math.sin(lt * 70))
        J(t, ease(k) + 1e-4, .028 * k + 1e-5)
        G.scale = (1.5 * k + 1e-3, .8 * k + 1e-3, 1.5 * k + 1e-3)
        for i, e in enumerate(TP):
            s = 1 if i else -1
            e.location = (s * 2.6 * k, -1.2 * k, -1.50 - .9 * k)
            e.rotation_euler = (4 * k, s * 5 * k, 0)
        cam((lerp(-2.4, 1.6, ease(u)), lerp(-6.0, -7.4, u), lerp(-3.4, -.9, u)), (0, 0, lerp(-.6, -.95, u)), 27, roll=lerp(.16, -.10, u))
        return {}
    return anim


def s_so(S, T):
    """He looks at the tape. He looks at the sky. He throws the tape over his shoulder."""
    g, h, F = field(153., sat=(-15, 55, 14), r=11.)
    b = S3.burghi()
    b.location = (0, 0, h(0, 0))
    R = reel()
    S3.lights(.9, (0, 0, 1.1))

    def anim(t, lt, u):
        F.move(t)
        k = seg(u, .55, 1.)
        R.location = Vector((.46, -.42, h(0, 0) + 1.0)).lerp(Vector((1.5, 3.2, 2.0)), k) + Vector((0, 0, 1.5 * math.sin(PI * k)))
        R.rotation_euler = (9 * k, lt, 0)
        C.act(t, T.amp(t, "B"), look=(lerp(.7, 0, seg(u, .3, .45)), lerp(-.4, .8, seg(u, .3, .45))), wide=lerp(.1, .8, seg(u, .3, .5)), brow=.4, arms=(.2, 1.3 + 1.5 * seg(u, .5, .62)), nod=lerp(.10, -.16, seg(u, .3, .5)), blink=lt - .5)
        cam((lerp(.9, -.2, ease(u)), lerp(-2.4, -2.1, u), 1.15), (.12, 0, 1.18), 29, roll=lerp(.06, -.05, u))
        return {}
    return anim


def s_gold(S, T):
    """The crack at night, mended with light instead of glue: a river of gold through blue ice."""
    S3.sky((0, 60, 17), 15)
    f = lambda y: .9 * math.sin(y * .32) + .35 * math.sin(y * .9 + 1)
    g, h = S3.snow(154., amp=.9)
    au = K.pbr("au", (1, .50, .06), .22, .8, emit=(1, .30, .01), es=1.5)
    ys = np.linspace(-7, 26, 160)
    vv = []
    r = np.random.default_rng(3)
    for y in ys:
        a = .13 + .06 * math.sin(y * 3.1) + .04 * r.random()
        x = f(y)
        vv += [(x - a, y, h(x - a, y) + .035), (x + a, y, h(x + a, y) + .035)]
    K.mesh("seam", vv, [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(159)], au, None)
    for k in range(9):                                                   # small veins leave the big one
        y0, s = -4 + 3. * k, (-1) ** k
        n = 26
        w_ = []
        for i in range(n):
            q = i / (n - 1)
            x, y = f(y0) + s * 3.2 * q + .25 * math.sin(q * 9 + k), y0 + 1.8 * q + .2 * math.sin(q * 14)
            a = .05 * (1 - q) + .004
            w_ += [(x, y - a, h(x, y - a) + .035), (x, y + a, h(x, y + a) + .035)]
        K.mesh("vein", w_, [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(n - 1)], au, None)
    n = 2600
    st = np.stack([r.random(n), r.random(n), r.normal(0, 1, n), r.normal(0, 1, n)], 1)
    sz = r.uniform(.010, .030, n)
    c = np.array([(1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1.6), (0, 0, -1.6)], np.float32)
    fc = [(0, 2, 4), (2, 1, 4), (1, 3, 4), (3, 0, 4), (2, 0, 5), (1, 2, 5), (3, 1, 5), (0, 3, 5)]
    o = K.mesh("sp", [(0, 0, 0)] * (6 * n), [tuple(6 * k + j for j in e) for k in range(n) for e in fc], K.pbr("spw", (.75, .95, 1), .3, emit=(.45, .85, 1), es=1.6), None, smooth=False)
    y = -1 + 25 * st[:, 0]
    S3.lights(.38, (0, 3, .5))
    for yy in (0, 4, 9):
        K.light("POINT", (f(yy), yy, .7), 45, (1, .62, .20), .3)

    def anim(t, lt, u):
        q = (st[:, 1] + t * .28) % 1
        p = np.stack([.9 * np.sin(y * .32) + .35 * np.sin(y * .9 + 1) + st[:, 2] * (.05 + .55 * q), y + st[:, 3] * .2 * q, .05 + 4.6 * q], 1)
        s = sz * np.minimum(1, (1 - q) * 3)
        o.data.vertices.foreach_set("co", (p[:, None] + c[None] * s[:, None, None]).astype(np.float32).ravel())
        o.data.update()
        cam((lerp(-3.0, 1.0, ease(u)), lerp(-6.4, -4.6, u), lerp(2.6, 1.7, u)), (lerp(.5, 0, u), 5, lerp(.7, 1.3, u)), 27, roll=lerp(-.12, .08, u))
        return {}
    return anim


def stamp_mat():
    m = bpy.data.materials.new("ink")
    m.use_nodes = True
    N, L = m.node_tree.nodes, m.node_tree.links
    P = N["Principled BSDF"]
    P.inputs["Base Color"].default_value = (.72, .01, .02, 1)
    P.inputs["Roughness"].default_value = .6
    I = N.new("ShaderNodeTexImage")
    I.image = bpy.data.images.load(os.path.join(IMG, "stamp_never.png"))
    I.image.colorspace_settings.name = "Non-Color"
    I.extension = "CLIP"
    L.new(I.outputs["Color"], P.inputs["Alpha"])
    m.blend_method = "HASHED"
    return m


def s_bill(S, T):
    """BANG: a rubber stamp on the bill."""
    K.world((.05, .03, .06), 1)
    K.prim("cube", "ds", K.pbr("dsk", (.30, .11, .04), .75, col2=(.16, .05, .02), cscale=2, coat=.0, bump=.1), None, loc=(0, 0, -.06), scale=(4, 3, .05), size=2)
    pp = K.pbr("ppr", (.95, .90, .76), .8, bump=.03, bscale=40)
    PG = K.empty("page", (0, 0, 0))
    PG.rotation_euler = (0, 0, .07)
    K.prim("cube", "pg", pp, PG, scale=(.80, 1.02, .006), size=2)
    ln = K.pbr("lnk", (.10, .12, .30), .7)
    r = random.Random(2)
    for i in range(6):                                                   # a drawn bill: little pictures and pen strokes, no words
        y = .62 - .125 * i
        K.tube("ln", [(.22 - .06 * j, y + .012 * math.sin(j * 2.3 + i), .010) for j in range(12)], .008, ln, PG)
        K.prim("cylinder", "co", K.pbr("coi", (.95, .60, .12), .25, 1.), PG, loc=(-.60, y, .012), radius=.035, depth=.012, vertices=40, bevel=.003)
    dp = K.pbr("dpb", (.05, .40, .90), .2, coat=1.)
    K.prim("uv_sphere", "lg", dp, PG, loc=(.52, .72, .01), scale=(.11, .11, .02), segments=40, ring_count=20)
    K.prim("cone", "lg2", dp, PG, loc=(.52, .84, .01), rot=(-PI / 2, 0, 0), radius1=.095, radius2=.004, depth=.17, vertices=50).scale = (1, .2, 1)
    # the mark
    w, hh = .62, .248
    mk = K.mesh("mk", [(-w, -hh, 0), (w, -hh, 0), (w, hh, 0), (-w, hh, 0)], [(0, 1, 2, 3)], stamp_mat(), PG, loc=(0, -.42, .012))
    uv = mk.data.uv_layers.new()
    for i, q in enumerate(((0, 0), (1, 0), (1, 1), (0, 1))):
        uv.data[i].uv = q
    mk.rotation_euler = (0, 0, .10)
    ST = K.empty("stp", (0, -.42, 1), PG)
    ST.rotation_euler = (0, 0, .10)
    wd = K.pbr("wdn", (.62, .22, .07), .3, coat=.9, col2=(.40, .12, .03))
    K.prim("cube", "s0", K.pbr("rub", (.35, .01, .02), .7), ST, loc=(0, 0, .03), scale=(.63, .26, .03), bevel=.01, size=2)
    K.prim("cube", "s1", wd, ST, loc=(0, 0, .13), scale=(.65, .28, .07), bevel=.04, size=2)
    K.prim("cylinder", "s2", wd, ST, loc=(0, 0, .36), radius=.07, depth=.36, vertices=48, bevel=.02)
    K.prim("uv_sphere", "s3", wd, ST, loc=(0, 0, .60), scale=(.15, .15, .12), segments=48, ring_count=30)
    pen = K.empty("pen", (1.12, .15, .03))
    pen.rotation_euler = (0, 0, .3)
    K.prim("cylinder", "pn", K.pbr("pnm", (.02, .42, .42), .2, coat=1.), pen, rot=(PI / 2, 0, 0), radius=.035, depth=.9, vertices=40, bevel=.01)
    K.prim("cone", "pc", K.pbr("pcm", (.95, .6, .18), .2, 1.), pen, loc=(0, -.50, 0), rot=(PI / 2, 0, 0), radius1=.034, radius2=.004, depth=.12, vertices=40)
    K.light("AREA", (-1.8, 1.2, 2.6), 90, (1, .86, .66), .9, (0, 0, 0))
    K.light("AREA", (2, -1.5, 2), 30, (.4, .65, 1), 1.2, (0, 0, 0))
    hit = T.w(3, 3) - T.w(3) + .3

    def anim(t, lt, u):
        k = seg(lt, hit - .16, hit)
        up = ease(seg(lt, hit + .14, hit + .55))
        ST.location = (2.4 * up, -.42 - .9 * up, lerp(1.15 + .05 * math.sin(lt * 4), .012, k ** 2) + 1.4 * up)
        mk.hide_render = lt < hit
        sh = max(0, 1 - (lt - hit) / .25) if lt >= hit else 0
        PG.location.z = .012 * sh
        cam((lerp(-.55, .25, ease(u)), lerp(-1.75, -1.35, u), lerp(1.75, 2.0, u) + .03 * sh * math.sin(lt * 80)), (0, lerp(.05, -.16, u), .02), lerp(31, 34, u), roll=lerp(-.10, .05, u) + .02 * sh * math.sin(lt * 60))
        return {}
    return anim


def s_you(S, T):
    """He turns from the moon to us: nose to the lens."""
    g, h, F = field(155., sat=(14, 55, 14), r=11.)
    b = S3.burghi()
    S3.lights(.9, (0, 0, 1.1))

    def anim(t, lt, u):
        F.move(t)
        k = ease(seg(lt, 0, .5))
        b.location, b.rotation_euler = (0, lerp(.5, 0, k), h(0, 0)), (0, 0, lerp(-1.3, 0, k))
        C.act(t, T.amp(t, "B"), look=(0, .05), wide=.4, brow=.6, tilt=.12 * math.sin(lt * 2), arms=(.2, lerp(.2, 1.5, k)), blink=lt - .9)
        cam((lerp(-.5, .15, ease(u)), lerp(-2.4, -1.75, u), 1.15), (0, 0, 1.13), 31, roll=lerp(.05, -.04, u))
        return {}
    return anim


def s_scale(S, T):
    """A brass balance on the snow: a yellow submarine in one pan, a small green sleeper under a blanket in the other."""
    S3.sky((0, 58, 15), 13)
    g, h = S3.snow(156., amp=.7)
    F = S3.Flakes(260, ((-4, 4), (-3, 6), (0, 4)), 4)
    z0 = h(0, 0)
    br = K.pbr("bra", (.95, .60, .18), .18, 1.)
    K.prim("cylinder", "b0", br, None, loc=(0, 0, z0 + .06), radius=.42, depth=.12, vertices=80, bevel=.03)
    K.prim("cylinder", "b1", br, None, loc=(0, 0, z0 + .85), radius=.035, depth=1.6, vertices=40)
    K.prim("uv_sphere", "b2", br, None, loc=(0, 0, z0 + 1.68), scale=(.08,) * 3, segments=40, ring_count=24)
    BM = K.empty("beam", (0, 0, z0 + 1.62))
    K.tube("bm", [(-1.0, 0, 0), (-.5, 0, .07), (0, 0, .03), (.5, 0, .07), (1.0, 0, 0)], .028, br, BM)
    PN = []
    for s in (-1, 1):
        P = K.empty("pan%d" % s)
        d = K.prim("uv_sphere", "pn", br, P, loc=(0, 0, -.72), scale=(.42, .42, .16), segments=70, ring_count=40)
        K.keep(d, lambda c: c.z < -.72 + .001)
        K.prim("torus", "pr", br, P, loc=(0, 0, -.72), major_radius=.42, minor_radius=.014, major_segments=80)
        for i in range(3):
            a = PI / 2 + i * 2 * PI / 3
            K.tube("ch", [(0, 0, 0), (.41 * math.cos(a), .41 * math.sin(a), -.72)], .006, br, P)
        PN.append((P, s))
    ye, rd = K.pbr("sby", (1, .50, .01), .25, coat=.9), K.pbr("sbr", (.85, .04, .03), .3, coat=.7)
    A = PN[0][0]
    K.prim("uv_sphere", "u0", ye, A, loc=(0, 0, -.62), scale=(.29, .15, .15), segments=60, ring_count=36)
    K.prim("cylinder", "u1", ye, A, loc=(.03, 0, -.46), radius=.07, depth=.14, vertices=40, bevel=.02)
    K.tube("u2", [(.03, 0, -.42), (.03, 0, -.30), (-.05, 0, -.29)], .016, rd, A)
    gl = K.pbr("sbg", (.5, .9, 1), .05, coat=1., emit=(.25, .75, 1), es=1.4)
    for x in (-.14, .0, .14):
        K.prim("cylinder", "u3", gl, A, loc=(x, -.145, -.60), rot=(PI / 2, 0, 0), radius=.036, depth=.03, vertices=36)
        K.prim("torus", "u4", rd, A, loc=(x, -.155, -.60), rot=(PI / 2, 0, 0), major_radius=.04, minor_radius=.009, major_segments=36)
    pr = K.empty("prp", (.30, 0, -.62), A)
    for i in range(3):
        K.prim("cube", "u5", rd, pr, rot=(i * 2 * PI / 3, 0, 0), scale=(.010, .10, .025), bevel=.006, size=2)
    Bn = PN[1][0]
    gr = K.pbr("gbm", (.35, .85, .25), .3, coat=.6, sss=.4) if "sss" in K.pbr.__code__.co_varnames else K.pbr("gbm", (.35, .85, .25), .3, coat=.6)
    SL = K.empty("slp", (0, 0, -.66), Bn)
    K.prim("uv_sphere", "g0", gr, SL, scale=(.27, .16, .13), segments=60, ring_count=36)
    K.tube("ey", [(-.19, -.125, .05), (-.155, -.140, .032), (-.12, -.150, .05)], .008, K.pbr("eyk", (.02, .05, .02), .5), SL)
    bl = K.pbr("bkt", (.55, .08, .55), .8, col2=(.95, .55, .85), cscale=14)
    q = K.prim("uv_sphere", "bk", bl, SL, loc=(.07, 0, .0), scale=(.25, .185, .155), segments=60, ring_count=36)
    K.keep(q, lambda c: c.x > .0)
    K.prim("cone", "nc", rd, SL, loc=(-.20, 0, .14), rot=(0, -.7, 0), radius1=.08, radius2=.01, depth=.20, vertices=40)
    K.prim("uv_sphere", "np", K.pbr("npw", (.95, .95, .95), .8), SL, loc=(-.27, 0, .215), scale=(.032,) * 3, segments=24, ring_count=16)
    S3.lights(1., (0, 0, 1.1))

    def anim(t, lt, u):
        F.move(t)
        a = .20 * math.sin(lt * 1.9 - .4)
        BM.rotation_euler = (0, a, 0)
        for P, s in PN:
            P.location = (s * math.cos(a), 0, z0 + 1.62 - s * math.sin(a))
            P.rotation_euler = (0, .05 * math.sin(lt * 2.6 + s), 0)
        pr.rotation_euler.x = lt * 9
        SL.scale = (1, 1, 1 + .07 * math.sin(lt * 3.2))
        cam((lerp(-1.5, 1.2, ease(u)), lerp(-3.6, -3.1, u), lerp(1.5, 1.25, u)), (0, 0, z0 + 1.05), 27, roll=lerp(-.08, .06, u))
        return {}
    return anim


def s_hello(S, T):
    """Back in the van: the red telephone again."""
    K.world((.02, .015, .05), 1)
    c, z, b = drive(-.05, .35)
    P = S3.phone(None, (-.10, -.66, .98))
    H = P["set"]
    H.parent = None

    def anim(t, lt, u):
        k = seg(lt, 1.2, 1.6)
        hands(z, (WHEEL[0], (-.44, -.16, 1.62, -1.1, .3)))
        K.face(z, brows=lerp(.3, 1., k), lids=lerp(.2, -.3, k), jaw=T.amp(t, "Z"), yaw=.12 * math.sin(lt * 2), pitch=-.05, blink=lt - .7)
        S3.wear(z)
        H.location, H.rotation_euler = (.15, .13, 1.38), (0, PI / 2 + .15, .2)
        C.act(t, 0, look=(.9, .3), wide=.3 + .5 * k, brow=.6, yaw=.45, arms=(.2, lerp(.3, 1.6, k)), blink=lt - .5)
        cam((lerp(-1.0, .9, ease(u)), lerp(-2.3, -1.95, u), lerp(1.5, 1.2, u)), (lerp(.05, .40, u), .1, 1.32), 29, roll=lerp(-.10, .07, u))
        return {}
    return anim


def s_back(S, T):
    """The clock on the dashboard hears the number and runs backwards till its springs fly out."""
    K.world((.03, .015, .05), 1)
    S3.cab()
    E = K.empty("clk", (0, -.72, 1.32))
    br, wh, bk, rd = K.pbr("cbr", (.95, .60, .18), .18, 1.), K.pbr("cwh", (.97, .94, .84), .4, coat=.5), K.pbr("cbk", (.02, .02, .03), .4), K.pbr("crd", (.85, .03, .02), .3, coat=.6)
    K.prim("cylinder", "c0", br, E, rot=(PI / 2, 0, 0), radius=.40, depth=.18, vertices=100, bevel=.04)
    K.prim("cylinder", "c1", wh, E, loc=(0, -.095, 0), rot=(PI / 2, 0, 0), radius=.345, depth=.01, vertices=100)
    for i in range(12):
        a = i * PI / 6
        K.prim("cube", "ct", bk, E, loc=(.29 * math.sin(a), -.105, .29 * math.cos(a)), rot=(0, a, 0), scale=(.010 if i % 3 else .017, .004, .026 if i % 3 else .038), size=2)
    for s in (-1, 1):
        K.prim("uv_sphere", "cb", br, E, loc=(s * .24, 0, .42), scale=(.13, .10, .10), segments=48, ring_count=30)
        K.prim("cylinder", "cl", br, E, loc=(s * .24, 0, -.40), rot=(0, -s * .4, 0), radius=.022, depth=.16, vertices=24)
    HH, MH = K.empty("hh", (0, -.112, 0), E), K.empty("mh", (0, -.122, 0), E)
    K.prim("cube", "h0", bk, HH, loc=(0, 0, .085), scale=(.016, .004, .095), bevel=.004, size=2)
    K.prim("cube", "m0", rd, MH, loc=(0, 0, .13), scale=(.010, .004, .145), bevel=.004, size=2)
    K.prim("cylinder", "ch", br, E, loc=(0, -.128, 0), rot=(PI / 2, 0, 0), radius=.028, depth=.02, vertices=30)
    r = random.Random(3)
    SP = []
    for i in range(12):
        n = 60
        o = K.tube("sp%d" % i, [(.035 * math.cos(q * .55), .035 * math.sin(q * .55), .0035 * q) for q in range(n)], .006, br, None)
        SP.append((o, Vector((r.uniform(-1.4, 1.4), r.uniform(-1.6, -.2), r.uniform(.8, 2.4))), r.uniform(0, .3), r.uniform(-9, 9)))
    K.light("AREA", (-1.2, -2.6, 2.2), 60, (1, .88, .7), .7, (0, -.7, 1.3))
    K.light("AREA", (1.6, -2.2, 1.2), 26, (.5, .4, 1), .8, (0, -.7, 1.3))
    d = T.we(6) - T.w(6) + .3
    pop = d * .62

    def anim(t, lt, u):
        w_ = 3 * lt + 14 * max(0, lt - .2) ** 2
        MH.rotation_euler = (0, -w_, 0)
        HH.rotation_euler = (0, -w_ / 3.1 + .9, 0)
        j = seg(lt, .4, pop) * (1 - seg(lt, pop, pop + .4))
        E.location = (.022 * j * math.sin(lt * 71), -.72, 1.32 + .022 * j * abs(math.sin(lt * 53)))
        E.rotation_euler = (0, .06 * j * math.sin(lt * 47), 0)
        for o, v, dl, sp in SP:
            q = max(0, lt - pop - dl * .4)
            o.hide_render = q <= 0
            o.location = Vector((0, -.80, 1.55)) + v * q + Vector((0, 0, -1.7 * q * q))
            o.rotation_euler = (sp * q, sp * .7 * q, 0)
            o.scale = (1, 1, 1 + .6 * math.sin(q * 30))
        cam((lerp(.75, -.45, ease(u)), lerp(-2.35, -2.05, u), lerp(1.75, 1.45, u)), (0, -.7, lerp(1.32, 1.42, u)), 31, roll=lerp(.16, -.12, u))
        return {}
    return anim


def s_victim(S, T):
    """A detective's magnifying glass, and behind it one very large eye."""
    K.world((.02, .015, .05), 1)
    c, z, b = drive(.35, .1)
    br = K.pbr("mbr", (.95, .60, .18), .18, 1.)
    G = K.empty("mag")
    K.prim("torus", "mg", br, G, rot=(PI / 2, 0, 0), major_radius=.19, minor_radius=.018, major_segments=80)
    K.prim("cylinder", "mh", K.pbr("mhd", (.45, .10, .05), .3, coat=.8), G, loc=(0, 0, -.34), radius=.024, depth=.30, vertices=36, bevel=.008)
    K.prim("uv_sphere", "ml", K.pbr("mgl", (.8, .95, 1), .02, coat=1., alpha=.05), G, loc=(0, -.05, 0), scale=(.18, .02, .18), segments=48, ring_count=24)
    K.prim("uv_sphere", "me", K.pbr("mew", (.96, .95, .90), .15, coat=.8), G, loc=(0, .02, 0), scale=(.182, .03, .182), segments=60, ring_count=36)
    PU = K.prim("uv_sphere", "mp", K.pbr("mpk", (.01, .01, .012), .08, coat=1.), G, loc=(0, -.012, 0), scale=(.095, .012, .105), segments=48, ring_count=30)
    PG = K.prim("uv_sphere", "mq", K.pbr("mqw", (1, 1, 1), .1, emit=(1, 1, 1), es=2), G, scale=(.026, .006, .026), segments=20, ring_count=14)

    def anim(t, lt, u):
        k = ease(seg(lt, 0, .35))
        hands(z, WHEEL)
        K.face(z, brows=.5, lids=.1, yaw=.45, pitch=.03, blink=lt - .6)
        S3.wear(z)
        b.location = (lerp(-.75, -.55, k), lerp(.22, .02, k), -.02)
        C.act(t, T.amp(t, "B"), look=(.35, .1), wide=.5, brow=.7, tilt=.10, arms=(.2, 1.9), blink=9)
        G.location = (lerp(-.2, -.41, k), -.50, 1.18 + .012 * math.sin(t * 5))
        G.rotation_euler = (0, lerp(.9, .25, k), 0)
        px, pz = .045 * math.sin(lt * 2.3) + .02, .03 * math.sin(lt * 3.1)
        PU.location, PG.location = (px, -.012, pz), (px - .035, -.026, pz + .042)
        cam((lerp(.35, -.55, ease(u)), lerp(-2.0, -1.75, u), 1.25), (lerp(-.25, -.36, u), 0, 1.17), 30, roll=lerp(-.10, .06, u))
        return {}
    return anim


def rex_mat(name="rx"):
    return K.pbr(name, (.16, .36, .07), .55, col2=(.06, .15, .05), cscale=3.5, bump=.5, bscale=26, coat=.25)


def rex():
    """A cartoon tyrant, facing +x, about 5 long and 3.2 high. Returns dict(root, head, jaw, tail)."""
    R = K.empty("rex")
    m, be = rex_mat(), K.pbr("rxb", (.80, .55, .24), .6, bump=.3, bscale=26)
    st = K.pbr("rxs", (.85, .22, .03), .5)
    K.prim("uv_sphere", "bd", m, R, loc=(0, 0, 1.75), rot=(0, -.35, 0), scale=(.95, .52, .62), segments=80, ring_count=50)
    K.prim("uv_sphere", "bl", be, R, loc=(.16, 0, 1.60), rot=(0, -.35, 0), scale=(.82, .46, .55), segments=70, ring_count=44)
    K.tube("nk", [(.45, 0, 1.95), (.85, 0, 2.25), (1.05, 0, 2.62)], .36, m, R, taper=[1.1, .9, .85])
    TL = K.empty("tl", (-.6, 0, 1.70), R)
    K.tube("ta", [(.2, 0, .02), (-.5, 0, .0), (-1.2, 0, .05), (-1.9, 0, .25), (-2.6, 0, .55)], .44, m, TL, taper=[1.1, .85, .55, .30, .04])
    for i in range(6):
        K.prim("cone", "sp", st, TL, loc=(.1 - .36 * i, 0, .47 - .055 * i + (.02 * i * i if i > 2 else 0)), radius1=.10 - .01 * i, radius2=.005, depth=.22 - .02 * i, vertices=24)
    for x, z_ in ((-.35, 2.32), (0, 2.42), (.35, 2.50), (.66, 2.62)):
        K.prim("cone", "sp", st, R, loc=(x, 0, z_), rot=(0, -.35, 0), radius1=.11, radius2=.005, depth=.26, vertices=24)
    for s in (-1, 1):
        K.prim("uv_sphere", "th", m, R, loc=(-.10, s * .42, 1.30), rot=(0, .25, 0), scale=(.36, .24, .55), segments=50, ring_count=32)
        K.tube("sh", [(.02, s * .46, 1.0), (-.22, s * .47, .55), (-.05, s * .47, .12)], .15, m, R, taper=[1.2, .9, .8])
        K.prim("uv_sphere", "ft", m, R, loc=(.14, s * .47, .09), scale=(.32, .18, .10), segments=40, ring_count=24)
        for q in (-1, 0, 1):
            K.prim("cone", "cl", K.pbr("clw", (.93, .88, .72), .3, coat=.5), R, loc=(.45, s * .47 + q * .10, .06), rot=(0, PI / 2, 0), radius1=.045, radius2=.004, depth=.16, vertices=20)
        K.tube("ar", [(.72, s * .36, 1.85), (.95, s * .42, 1.62), (1.13, s * .40, 1.72)], .065, m, R, taper=[1.2, .9, .7])
        for q in (-1, 1):
            K.prim("cone", "ac", K.pbr("clw", (.93, .88, .72), .3, coat=.5), R, loc=(1.19, s * .40 + q * .035, 1.75), rot=(0, 1.1, 0), radius1=.022, radius2=.003, depth=.10, vertices=16)
    H = K.empty("hd", (1.10, 0, 2.75), R)
    K.prim("uv_sphere", "h0", m, H, loc=(.05, 0, .16), scale=(.48, .38, .38), segments=70, ring_count=44)
    K.prim("cube", "h1", m, H, loc=(.55, 0, .10), scale=(.48, .27, .20), bevel=.17, size=2)
    J = K.empty("jw", (.10, 0, -.06), H)
    K.prim("cube", "j0", be, J, loc=(.40, 0, -.10), scale=(.50, .235, .09), bevel=.08, size=2)
    K.prim("cube", "tg", K.pbr("tgm", (.80, .10, .14), .3, coat=.8), J, loc=(.42, 0, .0), scale=(.38, .13, .03), bevel=.028, size=2)
    tw = K.pbr("rtw", (.96, .93, .82), .2, coat=.9)
    for s in (-1, 1):
        for i in range(8):
            x = .22 + .10 * i
            K.prim("cone", "t0", tw, H, loc=(x, s * .225, -.115), rot=(PI, 0, 0), radius1=.036, radius2=.003, depth=.14 if i % 2 else .10, vertices=18)
            K.prim("cone", "t1", tw, J, loc=(x - .06, s * .195, .02), radius1=.030, radius2=.003, depth=.10, vertices=18)
        K.prim("uv_sphere", "ns", K.pbr("nsk", (.02, .02, .02), .5), H, loc=(.98, s * .12, .22), scale=(.03, .03, .025), segments=20, ring_count=14)
        K.prim("uv_sphere", "e0", K.pbr("rxe", (1, .72, .05), .08, coat=1., emit=(1, .50, .02), es=.7), H, loc=(.22, s * .30, .36), scale=(.13, .10, .13), segments=48, ring_count=30)
        K.prim("uv_sphere", "e1", K.pbr("rxk", (.01, .01, .01), .1, coat=1.), H, loc=(.245, s * .385, .365), scale=(.028, .02, .095), segments=30, ring_count=20)
        K.prim("uv_sphere", "eb", m, H, loc=(.20, s * .30, .47), rot=(s * .25, .25, 0), scale=(.20, .13, .06), segments=40, ring_count=24)
    return dict(root=R, head=H, jaw=J, tail=TL)


def fern(loc, s=1., seed=0):
    r = random.Random(seed)
    E = K.empty("fern", loc)
    g = K.pbr("frn", (.05, .28, .06), .5, col2=(.02, .12, .05), cscale=3, coat=.3)
    for i in range(9):
        a = i * 2 * PI / 9 + r.random() * .4
        L, H_ = s * r.uniform(.8, 1.3), s * r.uniform(.6, 1.1)
        v, f = [], []
        n = 22
        for j in range(n):
            q = j / (n - 1)
            c = Vector((L * q * math.cos(a), L * q * math.sin(a), H_ * math.sin(q * 2.3) * .9))
            w_ = s * .20 * math.sin(PI * min(1, q * .92 + .08)) * (1 if j % 2 else .35)
            d = Vector((-math.sin(a), math.cos(a), 0)) * w_
            v += [tuple(c + d), tuple(c + Vector((0, 0, .03))), tuple(c - d)]
            if j:
                k = 3 * j
                f += [(k - 3, k - 2, k + 1, k), (k - 2, k - 1, k + 2, k + 1)]
        K.mesh("fr", v, f, g, E)
    return E


def s_rex(S, T):
    """Sixty six million years ago: he is having a lovely evening. Behind him a second sun is falling."""
    K.world((.16, .05, .10), 1)
    V.glow("s0", (1, .42, .10), .85, (0, 38, 1), (44, 2, 9))
    V.glow("s1", (.65, .12, .40), .60, (0, 42, 13), (44, 2, 12))
    V.glow("s2", (.10, .08, .40), .60, (0, 46, 27), (50, 2, 14))
    h = lambda x, y: .5 * K.fbm(x * .15, y * .15, 5, 5) + (2.8 * max(0, K.fbm(x * .07, 3, 9, 4) + .35) * K.seg(y, 16, 27))
    K.terrain("gr", K.pbr("grd", (.10, .16, .04), .85, col2=(.20, .10, .04), cscale=1.2, bump=.5, bscale=4), (70, 70), 260, h).location = (0, 0, 0)
    X = rex()
    X["root"].location = (-.4, 2.0, h(-.4, 2.0))
    r = random.Random(8)
    FN = [fern((x, y, h(x, y) - .05), s, i) for i, (x, y, s) in enumerate(((-3.0, .0, 1.1), (3.1, .3, 1.2), (-4.4, 3.4, 1.7), (4.6, 4.2, 1.8), (1.7, 5.6, 1.3), (-1.5, 6.4, 1.5)))]
    fl = K.pbr("ftm", (.9, .15, .35), .4, coat=.4)
    B = [K.prim("uv_sphere", "fw", fl if i % 2 else K.pbr("ftn", (1, .7, .1), .4), None, loc=(x, y, h(x, y) + .10), scale=(.07, .07, .05), segments=16, ring_count=10)
         for i in range(26) for x, y in [(r.uniform(-4, 4), r.uniform(-.8, 4))]]
    ast = K.prim("ico_sphere", "as", K.pbr("asm", (1, .9, .7), .3, emit=(1, .75, .40), es=12), None, scale=(.75,) * 3, subdivisions=4)
    from f314_goodbye import trail, trail_move
    TR, T2 = trail(col=(1, .35, .05), es=4), trail(col=(1, .8, .4), es=8)
    L = K.light("POINT", (0, 0, 0), 2500, (1, .62, .25), 1.)
    K.light("SUN", (0, 0, 0), 1.6, (1, .60, .32), .05, (.55, -.75, -.40))
    K.light("AREA", (-4, -4, 4), 420, (1, .80, .60), 3, (0, 2, 1.6))
    path = lambda q: Vector((lerp(17, 6.0, q), 30, lerp(21, 9.5, q)))

    def anim(t, lt, u):
        k = lerp(.25, 1, u)
        ast.location = L.location = path(k)
        trail_move(TR, path, k - 1.1, k, .85)
        trail_move(T2, path, k - .5, k, .55)
        X["head"].rotation_euler = (0, lerp(.10, -.22, ease(seg(u, .2, .7))), .10 * math.sin(lt * 1.6))
        X["jaw"].rotation_euler = (0, .16 + .12 * math.sin(lt * 3), 0)
        X["tail"].rotation_euler = (0, 0, .22 * math.sin(lt * 2.4))
        cam((lerp(-2.4, .4, ease(u)), lerp(-6.0, -6.8, u), lerp(.7, 1.0, u)), (lerp(.2, .9, u), 2, lerp(1.9, 2.4, u)), 31, roll=lerp(.12, -.06, u))
        return {}
    return anim


def s_follow(S, T):
    """Ziad to us, thumb over his shoulder. He has not noticed what fills the window."""
    K.world((.02, .015, .05), 1)
    c, z, b = drive(0, .1)
    WE = big_eye(-1)

    def anim(t, lt, u):
        hands(z, (WHEEL[0], (-.52, -.50, 1.42 + .02 * math.sin(lt * 9), -1.2, .2)))
        K.face(z, brows=.8, lids=0, jaw=T.amp(t, "Z"), yaw=-.05, pitch=-.03, blink=lt - .9)
        S3.wear(z)
        k = ease(seg(u, .55, .85))
        C.act(t, 0, look=(lerp(.7, -.8, k), .2), wide=.2 + .4 * k, brow=.3, yaw=lerp(.3, -.7, k), arms=(.3, .3), blink=lt - .6)
        WE(lt, lerp(-1, .2, ease(seg(u, .35, .8))), 9)
        cam((lerp(.9, .15, ease(u)), lerp(-2.0, -2.5, u), lerp(1.3, 1.4, u)), (lerp(.45, -.10, u), .1, 1.33), 29, roll=lerp(.08, -.04, u))
        return {}
    return anim


def big_eye(side=-1):
    """An eye as big as the side window, outside it. Returns move(t, slide -1..0, t_since_blink)."""
    for o in bpy.data.objects:
        if o.name.split(".")[0] == "k1w" and o.location.x * side > 0:
            o.hide_render = True
        if o.name.split(".")[0] == "k1f" and o.location.x * side > 0:
            o.hide_render = True
    x = side * 1.545
    m = rex_mat("rxw")
    sk = K.prim("cube", "skn", m, None, loc=(x, .15, 1.45), scale=(.004, .52, .335), size=2)
    fr = K.pbr("kb2", (.95, .60, .18), .2, 1.)
    a = [(x - side * .02, .15 + .55 * math.copysign(abs(math.cos(q)) ** .45, math.cos(q)), 1.45 + .36 * math.copysign(abs(math.sin(q)) ** .45, math.sin(q))) for q in np.linspace(0, 2 * PI, 60)]
    K.tube("frm", a, .035, fr, None)
    E = K.empty("eye", (x - side * .004, .15, 1.45))
    K.prim("uv_sphere", "ew", K.pbr("ewm", (1, .68, .04), .06, coat=1., col2=(.85, .25, .01), cscale=9, emit=(1, .45, .02), es=.9), E, scale=(.03, .31, .27), segments=70, ring_count=44)
    P = K.prim("uv_sphere", "ep", K.pbr("epm", (.005, .005, .005), .05, coat=1.), E, loc=(-side * .022, 0, 0), scale=(.02, .055, .22), segments=40, ring_count=30)
    K.prim("uv_sphere", "eg", K.pbr("egm", (1, 1, 1), .1, emit=(1, 1, 1), es=4), E, loc=(-side * .036, -.10, .11), scale=(.01, .035, .035), segments=20, ring_count=14)
    LD = [K.prim("cube", "ld", m, None, loc=(x - side * .035, .15, 1.45), scale=(.012, .53, .175), bevel=.0, size=2) for _ in range(2)]
    K.light("POINT", (x - side * .5, -.1, 1.5), 5, (1, .75, .3), .1)

    def move(t, sl, bl=9):
        E.location.y = .15 + .9 * min(0, sl) * -1 if sl < 0 else .15
        E.location.y = .15 + .75 * max(0, -sl)
        E.hide_render = sl < -.55
        c = math.exp(-((bl - .12) / .07) ** 2) if bl < 2 else 0
        for s, o in zip((1, -1), LD):
            o.location.z = 1.45 + s * (.35 - .175 * c)
            o.scale.z = max(1e-3, .175 * c)
            o.hide_render = c < .02
        P.location.y = -.06 + .02 * math.sin(t * 3)
        P.scale.y = .055
    return move


def s_eye(S, T):
    """"Why?" He turns round, slowly. The eye blinks. So does he."""
    K.world((.02, .015, .05), 1)
    c, z, b = drive(.4, -.1)
    WE = big_eye(-1)
    e = T.we(9) - T.w(9) + .35

    def anim(t, lt, u):
        k = ease(seg(lt, e + .05, e + .55))
        j = seg(lt, e + 1.05, e + 1.25)
        hands(z, WHEEL)
        K.face(z, brows=1., lids=-.4, jaw=.5 * j, yaw=.55, blink=9)
        S3.wear(z)
        b.location = (-.55, .05, -.02 + .16 * math.sin(PI * j))
        b.rotation_euler = (0, 0, lerp(lerp(-.1, -.8, k), .25, j))
        C.act(t, max(T.amp(t, "B"), j), look=(lerp(.1, -.6, k) * (1 - j), .1), wide=lerp(.3, 1., j), brow=lerp(.3, -1., j), yaw=lerp(0, -.7, k) * (1 - j), arms=(lerp(.3, 2.2, j),) * 2, shake=j)
        WE(lt, 0, lt - e - .72)
        cam((lerp(.85, .45, ease(u)), lerp(-1.9, -1.55, u), 1.35), (lerp(-.55, -.80, u), .1, 1.25), 27, roll=lerp(-.05, .07, u))
        return {}
    return anim
