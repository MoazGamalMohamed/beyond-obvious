"""FILM 2, scene 14: the same water, somewhere else. And one last question about a helmet.

Lines: 0 Z Burghi, look at this dot, and there is water in it | 1 B where is it, in which sea | 2 Z it is not on Earth | 3 B then where | 4 Z near Saturn, it has a moon all of ice, and under the ice a sea |
5 B and is its water hot | 6 Z so the evidence says, and it sprays its sea into space | 7 B I will fetch my coat | 8 Z the next case, the moon that leaks, follow us before it empties | 9 B Ziad, who stole the helmet
"""
import math
import random

try:
    import bpy
    import numpy as np
    import cast as C
    import f201_melt as M1
    import f202_city as M2
    import f204_map as M4
    import f205_snail as M5
    import f212_fall as M12
    import kit as K
    import sea5 as Z5
    import sea6 as Z6
    import vents as V
    from mathutils import Vector
    from m001_knock import GLASS, GUARD, HANG, UP, cam, hands, live
    seg, ease, lerp = K.seg, K.ease, K.lerp
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
FULL = ()
SOURCES = [(4, 4, "NASA JPL"), (6, 6, "NASA JPL")]
ICE, GOLD, NIGHT = (.55, .85, 1), (1, .66, .28), (.05, .16, .42)


def shots(T):
    w = T.w
    return [dict(t0=0, f=live(s_float)), dict(t0=w(0, 1) - .25, f=live(s_scope)), dict(t0=w(0, 5) - .3, f=live(s_dot)), dict(t0=w(1) - .25, f=live(s_which)), dict(t0=w(2) - .3, f=live(s_leave)),
            dict(t0=w(3) - .25, f=live(s_then)), dict(t0=w(4) - .3, f=live(s_saturn)), dict(t0=w(4, 3) - .25, f=live(s_moon)), dict(t0=w(4, 6) - .3, f=live(s_cut)), dict(t0=w(5) - .3, f=live(s_toe)),
            dict(t0=w(6) - .3, f=live(s_floor)), dict(t0=w(6, 4) - .3, f=live(s_spray)), dict(t0=w(7) - .3, f=live(s_coat)), dict(t0=w(8) - .3, f=live(s_bucket)), dict(t0=w(8, 5) - .3, f=live(s_plug)),
            dict(t0=w(9) - .35, f=live(s_helmet)), dict(t0=T.we(9) + .25, f=live(s_drop))]


def matte(col=None):
    """Lamps that light the actors but leave no white windows on the sea."""
    for o in bpy.data.objects:
        if o.type == "LIGHT":
            o.visible_glossy = False


def stars(n=420, seed=3, half=False):
    r = random.Random(seed)
    m = K.pbr("sr", (1, 1, 1), .5, emit=(.8, .9, 1), es=3.)
    b = K.prim("ico_sphere", "sr", m, None, subdivisions=1)
    for i in range(n):
        o = b if i == 0 else K.link(bpy.data.objects.new("sr", b.data))
        a, q = r.uniform(0, 2 * PI), math.asin(r.uniform(.02 if half else -1, 1))
        o.location = Vector((math.cos(q) * math.cos(a), math.cos(q) * math.sin(a), math.sin(q))) * 60
        o.scale = (r.uniform(.03, .11),) * 3


def water(n=170, size=26., col=(.006, .05, .13)):
    m = K.pbr("nw", col, .06, coat=1.)
    y0 = -6
    W = K.mesh("nsea", [(-size / 2 + size * i / (n - 1), y0 + size * j / (n - 1), 0) for j in range(n) for i in range(n)], [(j * n + i, j * n + i + 1, (j + 1) * n + i + 1, (j + 1) * n + i) for j in range(n - 1) for i in range(n - 1)], m, None)
    return W, np.array([v.co[:] for v in W.data.vertices], np.float32)


def raft():
    """The roof of the machine as a deck: turquoise, brass rail."""
    R = K.empty("raft")
    K.prim("uv_sphere", "r0", K.pbr("rt", (0, .42, .40), .28, coat=.8), R, loc=(0, 0, -.42), scale=(2.1, 1.7, .42), segments=96, ring_count=48)
    K.prim("cylinder", "r1", K.pbr("rw", (.40, .17, .06), .5, coat=.4, bump=.25, bscale=6), R, loc=(0, 0, -.05), radius=1.45, depth=.10, vertices=96, bevel=.03).scale = (1.12, .92, 1)
    K.prim("torus", "r2", K.pbr("rc", (.92, .80, .55), .35, coat=.5), R, loc=(0, 0, -.04), scale=(1.12, .92, 1), major_radius=1.47, minor_radius=.07, major_segments=96)
    return R


def wave(W, t, k=1.):
    o, c = W
    v = c.copy()
    x, y = c[:, 0], c[:, 1]
    v[:, 2] = k * (.10 * np.sin(x * 1.3 + t * 1.5) + .08 * np.sin(x * .6 + y * 1.7 - t * 1.2) + .04 * np.sin(x * 3.1 - y * 2.3 + t * 2.3) + .02 * np.sin(x * 6.3 + y * 5.1 + t * 3))
    o.data.vertices.foreach_set("co", v.ravel())
    o.data.update()


def night_sky():
    """A warm violet dusk that has almost gone, a sky full of stars, and one star too many."""
    K.world((.006, .010, .035), 1)
    stars(520, 5, True)
    V.glow("n1", (.45, .16, .55), .42, (0, 40, 1), (46, 1, 9))
    V.glow("n2", (1, .42, .20), .40, (6, 39, -1.5), (30, 1, 5))


def saturn(R, r=1.):
    """Banded gold ball with a thousand thin rings."""
    n, m = 160, 90
    mt = K.pbr("sat", (1, 1, 1), .55, coat=.2)
    v, c = [], []
    rnd = random.Random(2)
    pal = [(.72, .36, .10), (.90, .58, .24), (.50, .20, .06), (.95, .70, .38), (.62, .28, .10)]
    for j in range(m + 1):
        a = PI * j / m
        for i in range(n):
            b = 2 * PI * i / n
            v.append((r * math.sin(a) * math.cos(b), r * math.sin(a) * math.sin(b), r * .92 * math.cos(a)))
            q = j / m * 13 + .35 * K.fbm(math.cos(b) * 2, math.sin(b) * 2, j * .12, 4)
            k = int(q) % 5
            f = q - int(q)
            p, s = pal[k], pal[(k + 1) % 5]
            f = f * f * (3 - 2 * f)
            c.append([p[x] * (1 - f) + s[x] * f for x in range(3)] + [1])
    o = K.mesh("sball", v, [(j * n + i, (j + 1) * n + i, (j + 1) * n + (i + 1) % n, j * n + (i + 1) % n) for j in range(m) for i in range(n)], mt, R)
    paint(o, mt, c)
    mr = K.pbr("srg", (1, 1, 1), .6)
    N, M = 220, 46
    v, c, f = [], [], []
    for j in range(M):
        q = j / (M - 1)
        rr = r * (1.32 + 1.05 * q)
        g = rnd.uniform(.30, 1.)
        for i in range(N):
            b = 2 * PI * i / N
            v.append((rr * math.cos(b), rr * math.sin(b), 0))
            c.append((.85 * g ** 1.6, .55 * g ** 1.6, .28 * g ** 1.6, 1))
    for j in range(M - 1):
        if j in (29, 30, 31, 41):
            continue
        for i in range(N):
            f.append((j * N + i, j * N + (i + 1) % N, (j + 1) * N + (i + 1) % N, (j + 1) * N + i))
    o = K.mesh("srings", v, f, mr, R)
    paint(o, mr, c)


def paint(o, m, c):
    a = o.data.color_attributes.new("Col", "FLOAT_COLOR", "POINT")
    a.data.foreach_set("color", np.array(c, np.float32).ravel())
    nt = m.node_tree
    q = nt.nodes.new("ShaderNodeVertexColor")
    q.layer_name = "Col"
    bs = nt.nodes["Principled BSDF"].inputs["Base Color"]
    for l in list(bs.links):
        nt.links.remove(l)
    nt.links.new(q.outputs[0], bs)


STR = [[(-.62, .02), (-.30, .10), (.05, .05), (.42, .14)], [(-.55, -.14), (-.20, -.06), (.12, -.10), (.50, .0)], [(-.45, -.30), (-.12, -.20), (.20, -.26), (.52, -.15)], [(-.30, .28), (.02, .22), (.30, .30)]]


def moon(R, r=1., face=False, cut=False, seed=4):
    """A ball of ice, cracked in long turquoise stripes near its south pole. cut: a wedge is open and the sea shows."""
    n, m = 220, 130
    mt = K.pbr("mi", (.86, .94, 1), .22, coat=.6, sss=.35, bump=.25, bscale=7, col2=(.55, .78, .92), cscale=2.2)
    v = []
    for j in range(m + 1):
        a = PI * j / m
        for i in range(n):
            b = 2 * PI * i / n
            d = Vector((math.sin(a) * math.cos(b), math.sin(a) * math.sin(b), math.cos(a)))
            h = 1 + .012 * K.fbm(d.x * 3, d.y * 3, d.z * 3 + seed, 6) - .012 * max(0, K.ridge(d.x * 2.2, d.y * 2.2, d.z * 2.2, 5) - .75)
            v.append(d * r * h)
    o = K.mesh("mball", v, [(j * n + i, (j + 1) * n + i, (j + 1) * n + (i + 1) % n, j * n + (i + 1) % n) for j in range(m) for i in range(n)], mt, R)
    gl = K.pbr("mg", (.10, .75, .95), .2, coat=1., emit=(.05, .70, 1), es=.9)
    ST = []
    for L in STR:
        p = [Vector((x, -math.sqrt(max(0, 1 - x * x - (z - .50) ** 2)), z - .50)).normalized() for x, z in L]
        pp = []
        for a, b in zip(p, p[1:]):
            for k in range(6):
                d = a.lerp(b, k / 6).normalized()
                pp.append((d + Vector((0, 0, .02 * math.sin(len(pp) * 2.1)))).normalized() * r * 1.003)
        K.tube("ms", pp, .013 * r, gl, R, tuple(.35 + .65 * math.sin(PI * i / (len(pp) - 1)) for i in range(len(pp))))
        ST += [Vector(q) for q in pp[2:-2:3]]
    out = dict(root=R, stripes=ST, ball=o)
    if cut:
        K.keep(o, lambda c: not (c.y < -.02 * r and c.x > .0 and c.z > -.98 * r and abs(c.z) < 2))
    if face:
        out["eyes"] = Z5.eyes(R, .15 * r, .24 * r, -.92 * r, .22 * r)
    return out


def fans(O, n=9, h=1.5, k=.5):
    """Soft curtains of mist standing on the stripes."""
    m = K.beam_mat("fan", (.55, .85, 1), k)
    out = []
    for s in O["stripes"][::max(1, len(O["stripes"]) // n)]:
        o = K.prim("cone", "fan", m, O["root"], radius1=.02, radius2=.06 * h, depth=h, vertices=40, end_fill_type="NOTHING")
        o.location = s + s.normalized() * h / 2
        o.rotation_euler = s.to_track_quat("Z", "Y").to_euler()
        out.append(o)
    return out


def spray(n=140, seed=3):
    """Plumes: grains of ice that leave the stripes and never come back."""
    m = K.pbr("gr", (.9, .97, 1), .2, emit=(.6, .88, 1), es=1.6)
    r = random.Random(seed)
    b = K.prim("ico_sphere", "gr", m, None, subdivisions=2)
    return [(b if i == 0 else K.link(bpy.data.objects.new("gr", b.data)), r.uniform(0, 1), r.uniform(-1, 1), r.uniform(-1, 1), r.uniform(.6, 1.5)) for i in range(n)]


def spray_move(P, S, M, t, h=1.2, size=.012, sp=.45, spread=.16):
    """S: outlets in moon coordinates, M: matrix of the moon."""
    for i, (o, ph, a, b, k) in enumerate(P):
        q = (t * sp * k + ph) % 1
        s = S[i % len(S)]
        d = s.normalized()
        e = d.cross(Vector((0, 0, 1)) if abs(d.z) < .9 else Vector((1, 0, 0))).normalized()
        f = d.cross(e)
        p = s + (d * q + (e * a + f * b) * spread * q ** 1.4) * h
        o.location = M @ p
        o.scale = (size * (1.2 - .8 * q) * min(1, 8 * q) * k,) * 3


def suns(k=1., tgt=(0, 0, 0)):
    K.light("AREA", (-3.4, -4, 2.6), 380 * k, (1, .95, .88), 1.4, tgt)
    K.light("AREA", (3.6, 2.2, 1.4), 300 * k, GOLD, 1.6, tgt)
    K.light("AREA", (-3, 3, -1.5), 260 * k, (.08, .5, 1), 1.6, tgt)


def s_float(S, T):
    """They have surfaced. The machine bobs on a black sea, under more stars than Burghi can count."""
    night_sky()
    W_ = water()
    W, z, b = M2.ride()
    for _, sp in W["lamps"]:
        sp.data.energy = 60
    V.stow(W)
    K.light("AREA", (-3, -4, 4), 420, (.70, .82, 1), 1.6, (0, 0, 1))
    K.light("AREA", (3, 3, 2), 260, (1, .45, .25), 1.6, (0, 0, 1))
    K.light("AREA", (0, -.75, 1.0), 8, (1, .7, .4), .5, (0, 0, 1.4))
    matte()

    def anim(t, lt, u):
        wave(W_, t)
        W["root"].location = (0, 0, -1.02 + .09 * math.sin(t * 1.5))
        W["root"].rotation_euler = (.04 * math.sin(t * 1.3), .06 * math.sin(t * 1.1 + 1), .15)
        hands(z, HANG, ((.30, -.42, 1.62, -1.2, .1), (-.34, -.18, 1.06, .4, .3)), ease(seg(lt, .4, .9)))
        K.face(z, brows=.8, lids=.45, jaw=T.amp(t, "Z"), yaw=.25, pitch=-.25, blink=lt - .5)
        C.act(t, 0, look=(.3, .9), wide=.4, brow=-.3, yaw=.1, nod=-.3, blink=lt - .8)
        cam((lerp(-2.6, -.9, ease(u)), lerp(-4.8, -3.5, u), lerp(.7, 1.4, u)), (0, 0, lerp(1.0, 1.2, u)), 27, roll=lerp(-.10, .05, u))
        return {}
    return anim


def s_scope(S, T):
    """A brass telescope, and at the end of it one eye the size of a plate."""
    night_sky()
    W_ = water()
    W_[0].location.z = -.36
    raft()
    b = C.robot()
    b.location, b.rotation_euler = (-.25, .1, .0), (0, 0, -.5)
    z = C.ziad((.85, .55, 0), -.35)
    brs, dk = K.pbr("tb", (.95, .60, .18), .16, 1.), K.pbr("tk", (.30, .03, .05), .5, coat=.4)
    P = K.empty("tel", (0, 0, 0))
    for i, (r, y, d, m) in enumerate(((.07, -.10, .20, brs), (.095, -.30, .24, dk), (.12, -.52, .24, brs), (.15, -.72, .20, dk))):
        K.prim("cylinder", "t%d" % i, m, P, loc=(0, y, 0), rot=(PI / 2, 0, 0), radius=r, depth=d, vertices=64, bevel=.012)
        K.prim("torus", "u%d" % i, brs, P, loc=(0, y - d / 2, 0), rot=(PI / 2, 0, 0), major_radius=r + .005, minor_radius=.014, major_segments=64)
    K.prim("uv_sphere", "tl", K.pbr("tg", (.02, .06, .14), .02, coat=1., emit=(.1, .25, .5), es=.2), P, loc=(0, -.81, 0), scale=(.14, .03, .14), segments=48, ring_count=30)
    K.light("AREA", (-2.6, -3.6, 3.0), 320, (.85, .92, 1), 1.2, (0, 0, 1.1))
    K.light("AREA", (3, 2, 2), 190, (1, .45, .25), 1.4, (0, 0, 1.1))
    K.light("AREA", (-3, 2.4, 1.6), 120, (.3, .3, 1), 1.4, (0, 0, 1.1))
    matte()

    def anim(t, lt, u):
        wave(W_, t)
        q = ease(seg(lt, .05, .5))
        P.location, P.rotation_euler = (-.42, -.36, lerp(1.0, 1.42, q)), (lerp(.2, -.42, q) + .03 * math.sin(t * 2), 0, -.5 + .05 * math.sin(t * 1.3))
        C.act(t, 0, look=(0, .6), wide=.9, brow=-.6, nod=-.32, arms=(1.3, 1.5), blink=lt - 9)
        hands(z, ((.34, -.18, 1.06, .4, .3), (-.42, -.52, 1.55, 1.2, .1)))
        K.face(z, brows=.7, lids=.4, jaw=T.amp(t, "Z"), yaw=-.3, pitch=-.15, blink=lt - .6)
        cam((lerp(-1.9, -.8, ease(u)), lerp(-3.7, -3.3, u), lerp(.8, 1.1, u)), (.05, 0, 1.22), 27, roll=lerp(.12, -.05, u))
        return {}
    return anim


def s_dot(S, T):
    """Through the lens: a black field, a gold planet with ears, and beside it one tiny white dot that sparkles."""
    K.world((.002, .004, .012), 1)
    stars(300, 9)
    R = K.empty("sa", (.75, 3, .30))
    R.rotation_euler = (.42, .30, 0)
    saturn(R, .42)
    d = K.prim("uv_sphere", "dot", K.pbr("dw", (1, 1, 1), .3, emit=(.8, .95, 1), es=3.5), None, segments=32, ring_count=20)
    n = 96
    v = [(q * math.cos(2 * PI * i / n), 0, q * math.sin(2 * PI * i / n)) for q in (1.0, 9.) for i in range(n)]
    K.mesh("mask", v, [(i, (i + 1) % n, n + (i + 1) % n, n + i) for i in range(n)], K.pbr("mk", (.004, .004, .005), .9), None).location = (0, 0, 0)
    K.prim("torus", "mr", K.pbr("mb", (.95, .55, .16), .2, 1.), None, loc=(0, -.02, 0), rot=(PI / 2, 0, 0), major_radius=1.02, minor_radius=.03, major_segments=120)
    K.light("AREA", (-2.4, 1.0, 3), 260, (1, .95, .88), 1., (.7, 3, .3))
    K.light("AREA", (.2, .6, -1.6), 60, (1, .8, .6), 1., (.7, 3, .3))
    K.light("POINT", (0, -1.4, .3), 10, GOLD, .2)

    def anim(t, lt, u):
        w = .05 * math.sin(t * 2.1), .04 * math.sin(t * 2.9)
        d.location = (-.52 + w[0], 2.6, -.18 + w[1])
        d.scale = (.030 + .010 * math.sin(t * 9),) * 3
        R.location = (.62 + w[0], 3, .30 + w[1])
        cam((lerp(.30, -.24, ease(u)), lerp(-3.1, -1.5, ease(u)), .05), (lerp(0, -.24, ease(u)), 1, lerp(0, -.08, u)), 34, roll=lerp(.12, -.08, u))
        return {}
    return anim


def s_which(S, T):
    """Burghi turns the ball of the Earth round and round, looking for the right sea."""
    night_sky()
    W_ = water()
    W_[0].location.z = -.36
    raft()
    b = C.robot()
    b.location = (0, .1, 0)
    G = K.empty("globe", (0, -.62, .62))
    M4.globe(G, .33)
    K.light("AREA", (-2.6, -3.6, 3.0), 190, (.90, .94, 1), 1.2, (0, -.3, 1.0))
    K.light("AREA", (3, 1.6, 2), 190, (1, .45, .25), 1.4, (0, 0, 1.1))
    K.light("AREA", (-3, 2.4, 1.6), 120, (.3, .3, 1), 1.4, (0, 0, 1.1))
    matte()

    def anim(t, lt, u):
        wave(W_, t)
        G.rotation_euler = (.3 + .25 * math.sin(lt * 2), 0, lt * 4.2)
        q = math.sin(lt * 8)
        C.act(t, T.amp(t, "B"), look=(.5 * math.sin(lt * 4), -.7), wide=.5, brow=.3, nod=.16, tilt=.12 * math.sin(lt * 3), arms=(1.35 + .25 * q, 1.35 - .25 * q), blink=lt - 1.)
        cam((lerp(1.5, -.9, ease(u)), lerp(-3.4, -3.0, u), lerp(1.9, 1.3, u)), (0, -.2, .92), 30, roll=lerp(-.10, .08, u))
        return {}
    return anim


def s_leave(S, T):
    """The sea drops away; the coast; the whole Earth, shrinking to a marble."""
    M4.space()
    G = K.empty("globe")
    M4.globe(G, 1.)
    suns(1.)
    K.prim("uv_sphere", "air", K.pbr("ai", (.2, .6, 1), .3, alpha=.10, emit=(.10, .45, 1), es=.35), G, scale=(1.07,) * 3, segments=96, ring_count=60)

    def anim(t, lt, u):
        G.rotation_euler = (.2, 0, math.radians(-60 - 40 * u))
        k = u * u
        cam((lerp(.35, 2.6, k), lerp(-1.75, -11.5, k), lerp(.35, 1.6, k)), (lerp(0, 1.2, k), 0, lerp(.25, .3, k)), lerp(22, 32, u), roll=lerp(-.30, .16, ease(u)))
        return {}
    return anim


def s_then(S, T):
    """Two faces pressed to the glass, following something that is getting very far away."""
    B, W, z, b, E = M2.two_shot()
    for o in list(bpy.data.objects):
        if o.name.startswith(("bc", "gr", "tw", "sm")) and o.type == "MESH" and o.parent is None:
            o.hide_render = True
    for _, sp in W["lamps"]:
        sp.data.energy = 6

    def anim(t, lt, u):
        M1.run_smoke(B, t)
        V.ember_move(E, t, ((-3, 3), (-2.2, 4), (.6, 4)), .5)
        V.walk(W, t, 0)
        k = ease(seg(lt, .0, .4))
        hands(z, ((.30, -.50, 1.36, -1.4, .2), (-.30, -.50, 1.36, -1.4, .2)))
        K.face(z, brows=.8, lids=.6, yaw=-.15, pitch=-.2 * k, lean=.08, blink=lt - .8)
        C.act(t, T.amp(t, "B"), look=(.2, 1.), wide=.9, brow=-.7, yaw=.1, nod=-.3 * k, arms=(1.5, 1.5), blink=lt - .6)
        cam((lerp(.9, -.3, ease(u)), lerp(-2.5, -2.2, u), lerp(2.7, 2.35, u)), (0, -.1, 2.05), 30, roll=lerp(.12, -.05, u))
        return {}
    return anim


def s_saturn(S, T):
    """Saturn, all at once, from just above the rings."""
    M4.space()
    R = K.empty("sa")
    R.rotation_euler = (.10, .36, 0)
    saturn(R, 1.6)
    M = []
    r = random.Random(5)
    ic = K.pbr("ic", (.85, .93, 1), .35, coat=.5, bump=.5, bscale=9)
    for i in range(60):
        o = K.prim("ico_sphere", "rk", ic, R, subdivisions=2)
        o.data.polygons.foreach_set("use_smooth", [False] * len(o.data.polygons))
        M.append((o, r.uniform(2.3, 3.7), r.uniform(-2.6, -.9), r.uniform(-.06, .06), r.uniform(.012, .05)))
    suns(1.35)
    Q = K.empty("mn", (-3.0, -1.7, 1.25))
    moon(Q, .20)

    def anim(t, lt, u):
        R.children[0].rotation_euler.z = t * .2
        for o, q, a, z, s in M:
            a += t * .06
            o.location, o.scale, o.rotation_euler = (q * math.cos(a), q * math.sin(a), z), (s, s * .8, s), (t + a, a, 0)
        Q.rotation_euler.z = t * .2
        cam((lerp(2.6, -2.4, ease(u)), lerp(-4.9, -6.4, u), lerp(.75, 2.0, u)), (lerp(.2, -.5, u), 0, .1), 25, roll=lerp(-.22, .12, ease(u)))
        return {}
    return anim


def s_moon(S, T):
    """The dot, close: a ball of ice with claw marks."""
    M4.space()
    Q = K.empty("mn")
    O = moon(Q, 1.)
    suns(.75)
    R = K.empty("sa", (3.4, 12, 1.4))
    R.rotation_euler = (.35, .35, 0)
    saturn(R, 2.4)
    K.light("AREA", (-2, 4, 6), 2200, (1, .92, .80), 3, (3.4, 12, 1.4))
    P = spray(260)

    def anim(t, lt, u):
        Q.rotation_euler = (.10, 0, lerp(-.75, .15, ease(u)))
        bpy.context.view_layer.update()
        spray_move(P, O["stripes"], Q.matrix_world, t, .45, .0042, .6)
        cam((lerp(-1.6, .5, ease(u)), lerp(-4.4, -2.9, u), lerp(.8, -.35, u)), (.15, 0, lerp(.1, -.10, u)), 30, roll=lerp(.18, -.08, u))
        return {}
    return anim


def s_cut(S, T):
    """A wedge lifts off like a slice of cake: white ice, then glowing sea, then warm rock."""
    M4.space()
    Q = K.empty("mn")
    n = 200
    layers = ((1.0, K.pbr("l0", (.86, .94, 1), .25, coat=.6, bump=.25, bscale=7, col2=(.55, .78, .92), cscale=2.2)),
              (.80, K.pbr("l1", (.01, .30, .75), .05, coat=1., emit=(.02, .42, 1), es=.55)), (.60, V.rock("l2", 3., (.20, .10, .06), (.60, .28, .10))))
    WE = K.empty("wedge", (0, 0, 0), Q)
    amax = PI * .5                                             # the open sector: x > 0, y < 0
    for r, m in layers:
        for w in (0, 1):                                       # 0 the body, 1 the slice
            a0, a1 = (0, 1.5 * PI) if w == 0 else (1.5 * PI, 2 * PI)
            N, M = (120, 72) if w == 0 else (40, 72)
            v = [(r * math.sin(PI * j / M) * math.cos(lerp(a0, a1, i / N)), r * math.sin(PI * j / M) * math.sin(lerp(a0, a1, i / N)), r * math.cos(PI * j / M)) for j in range(M + 1) for i in range(N + 1)]
            if r == 1.:
                v = [Vector(p) * (1 + .014 * K.fbm(p[0] * 3, p[1] * 3, p[2] * 3, 6)) for p in v]
            f = [(j * (N + 1) + i, (j + 1) * (N + 1) + i, (j + 1) * (N + 1) + i + 1, j * (N + 1) + i + 1) for j in range(M) for i in range(N)]
            if w == 0 or r == 1.:
                K.mesh("ly", v, f, m, Q if w == 0 else WE)
    rin = [1.0, .80, .60, .0]
    for k, (r, m) in enumerate(layers):                        # cut faces
        for a in (0, 1.5 * PI):
            for par, d in ((Q, 0), (WE, 1)):
                if d and k:
                    continue
                M = 72
                v = [(q * math.sin(PI * j / M) * math.cos(a), q * math.sin(PI * j / M) * math.sin(a), q * math.cos(PI * j / M)) for q in (r, rin[k + 1]) for j in range(M + 1)]
                K.mesh("fc", v, [(j, j + 1, M + 2 + j, M + 1 + j) for j in range(M)], m, par, smooth=False)
    K.light("AREA", (-3.0, -4, 2.8), 230, (1, .95, .88), 1.4, (0, 0, 0))
    K.light("AREA", (3.4, -3.4, 1.0), 130, (.9, .95, 1), 1.4, (0, 0, 0))
    K.light("AREA", (2, 3.2, 1.4), 260, GOLD, 1.6, (0, 0, 0))
    K.light("POINT", (.35, -.35, 0), 7, (.1, .6, 1), .1)
    B = [K.prim("uv_sphere", "bb", K.pbr("bb", (.8, .95, 1), .05, coat=1., alpha=.5, emit=(.5, .9, 1), es=.5), Q, segments=16, ring_count=12) for _ in range(30)]
    r = random.Random(3)
    bp = [(r.uniform(-1.2, 1.2), r.choice((0, 1)), r.uniform(0, 1), r.uniform(.008, .022)) for _ in B]

    def anim(t, lt, u):
        Q.rotation_euler = (.06, 0, lerp(-.95, -.55, ease(u)))
        k = ease(seg(lt, .0, .7))
        WE.location = (.25 * k, -.25 * k, 2.6 * k * k + .2 * k)
        WE.rotation_euler = (0, .5 * k, .8 * k)
        for o, (a, f, ph, s) in zip(B, bp):
            q = lerp(.62, .79, (t * .5 + ph) % 1)
            x, z = q * math.cos(a), q * math.sin(a)
            o.location, o.scale = ((x, -.01, z) if f else (.01, -x, z)), (s,) * 3
        cam((lerp(-.9, .75, ease(u)), lerp(-4.2, -3.0, u), lerp(1.2, .45, u)), (.12, 0, 0), 31, roll=lerp(-.14, .06, u))
        return {}
    return anim


def fur(parent, at, s, n, col, seed=1, depth=.16):
    """A coat of soft needles over an ellipsoid."""
    r = random.Random(seed)
    m = K.pbr("fur%d" % seed, col, .85, col2=tuple(min(1, c * 1.5) for c in col), cscale=6, sss=.2)
    v, f = [], []
    for i in range(n):
        z = 1 - 2 * (i + .5) / n
        a = i * 2.39996
        q = math.sqrt(1 - z * z)
        d = Vector((q * math.cos(a), q * math.sin(a), z))
        p = Vector((d.x * s[0], d.y * s[1], d.z * s[2]))
        e = (d.cross(Vector((.3, .2, 1)))).normalized()
        g = d.cross(e)
        L = depth * r.uniform(.7, 1.25)
        k = len(v)
        w = .030
        for b in range(4):
            v.append(p + (e * math.cos(b * PI / 2) + g * math.sin(b * PI / 2)) * w)
        v.append(p + (d + Vector((0, 0, -.75)) + e * r.uniform(-.3, .3)).normalized() * L)
        f += [(k + b, k + (b + 1) % 4, k + 4) for b in range(4)]
    return K.mesh("fur", v, f, m, parent, loc=at)


def s_toe(S, T):
    """Burghi, on the ice, lowers a thermometer as tall as himself into a hole."""
    M4.space()
    ice = K.pbr("fl", (.82, .93, 1), .18, coat=.8, sss=.3, bump=.35, bscale=4, col2=(.45, .74, .92), cscale=1.2)

    def h(x, y):
        d = math.hypot(x - .55, y + .35)
        return .45 * max(0, K.ridge(x * .16, y * .16, 1, 6) - .35) * min(1, max(0, (math.hypot(x, y) - 2.2) / 4)) * 5 - 1.2 * max(0, 1 - max(0, d - .30) / .10) ** 2 * (d < .42)
    K.terrain("icef", ice, (44, 44), 260, h)
    K.prim("cylinder", "hole", K.pbr("ho", (.01, .35, .80), .03, coat=1., emit=(.02, .5, 1), es=1.2), None, loc=(.55, -.35, -.14), radius=.42, depth=.02, vertices=64)
    L = K.light("POINT", (.55, -.35, .12), 16, (.1, .6, 1), .1)
    b = M5.footless()
    b.location, b.rotation_euler = (-.42, -.10, 0), (0, 0, .75)
    P = K.empty("th", (0, 0, 0))
    K.prim("cylinder", "t0", K.pbr("tg", (.92, .97, 1), .03, coat=1., alpha=.35), P, loc=(0, 0, .72), radius=.075, depth=1.44, vertices=48, bevel=.03)
    red = K.pbr("tr", (1, .05, .02), .2, coat=.6, emit=(1, .03, .01), es=.5)
    K.prim("uv_sphere", "t1", red, P, scale=(.13,) * 3, segments=40, ring_count=26)
    co = K.empty("col", (0, 0, .04), P)
    K.prim("cylinder", "t2", red, co, loc=(0, 0, .5), radius=.034, depth=1., vertices=24)
    for i in range(9):
        K.prim("cube", "t3", K.pbr("tb", (.05, .05, .08), .5), P, loc=(.035, -.072, .25 + .13 * i), scale=(.030, .004, .005), size=2)
    R = K.empty("sa", (6, 22, 7.5))
    R.rotation_euler = (.30, .38, 0)
    saturn(R, 3.4)
    K.light("AREA", (0, 8, 14), 5200, (1, .92, .80), 4, (6, 22, 7))
    K.light("AREA", (-2.6, -4, 3.6), 170, (1, .95, .88), 1.3, (0, 0, .8))
    K.light("AREA", (3, 3, 2.4), 200, GOLD, 1.4, (0, 0, .8))

    def anim(t, lt, u):
        q = ease(seg(lt, .1, .7))
        P.location, P.rotation_euler = (.50, -.38, lerp(.75, -.02, q)), (0, .06 * math.sin(t * 2), 0)
        co.scale = (1, 1, lerp(.12, 1.32, ease(seg(lt, .75, 1.5))))
        L.data.energy = 16 + 5 * math.sin(t * 3)
        C.act(t, T.amp(t, "B"), look=(.7, lerp(-.6, .5, seg(lt, .7, 1.3))), wide=lerp(.3, 1., seg(lt, .9, 1.3)), brow=lerp(.2, -.7, seg(lt, .8, 1.2)), yaw=.1, arms=(.5, 1.45), blink=lt - .5)
        cam((lerp(-1.6, .9, ease(u)), lerp(-3.7, -3.3, u), lerp(.7, 1.15, u)), (.10, 0, lerp(1.05, .95, u)), 26, roll=lerp(-.09, .07, u))
        return {}
    return anim


def s_floor(S, T):
    """Under the ice, on the sea floor of another world: chimneys. The thief waves."""
    K.world((.02, .06, .12), 1)
    K.Fog(6, 26, (.02, .16, .32), .9)
    V.glow("c1", (.10, .60, 1), .5, (0, 24, 9), (24, 1, 12))
    V.ground(77., (60, 60), 200, (.05, .08, .12), (.12, .26, .36), 0, .5, 3.5)
    m = K.pbr("wx", (.55, .75, .85), .4, coat=.6, sss=.3, bump=.6, bscale=5, col2=(.16, .34, .50), cscale=1.6)
    P = []
    for i, (x, y, hh, r) in enumerate(((-2.4, 3.6, 3.2, .55), (2.8, 4.4, 4.2, .65), (.6, 7.5, 5.2, .8), (-5.5, 7.5, 4.6, .8), (6, 9, 5, .9))):
        _, mo = V.tower("wt%d" % i, hh, r, 170 + i, m, None, (x, y, -.4), 5, 64, 110, .3, .7)
        P.append((V.smoke(12, 170 + i, (.45, .80, 1), (.6, .95, 1), .30), Vector((x, y, -.4)) + mo[0][0], mo[0][1]))
    v = []
    n = 90
    for j in range(n):
        for i in range(n):
            x, y = -16 + 32 * i / (n - 1), -5 + 28 * j / (n - 1)
            v.append((x, y, 6.6 + .9 * K.fbm(x * .35, y * .35, 3, 5) - .8 * max(0, K.ridge(x * .3, y * .3, 8, 4) - .5)))
    K.mesh("roof", v, [(j * n + i, (j + 1) * n + i, (j + 1) * n + i + 1, j * n + i + 1) for j in range(n - 1) for i in range(n - 1)], K.pbr("rf", (.70, .90, 1), .2, coat=.8, sss=.3, emit=(.10, .55, .9), es=.18), None)
    D = Z6.drop(bag=True)
    D["root"].location = (0, 1.2, .05)
    K.light("AREA", (-2.6, -3.4, 3.4), 190, (.85, .95, 1), 1.3, (0, 1.4, .9))
    K.light("AREA", (3, 3, 1.6), 260, (1, .50, .16), 1.4, (0, 1.4, .9))
    K.light("AREA", (-4, 4, 5), 300, (.1, .6, 1), 2, (0, 4, 1))
    E = V.embers(90, ((-5, 5), (-2, 7), (0, 5)), 9, (.7, .95, 1), (.005, .02))

    def anim(t, lt, u):
        for i, (p, at, rr) in enumerate(P):
            V.smoke_move(p, at, t + i * 2, rr, 3.2, .16, 1.4, (.08, 0), i)
        V.ember_move(E, t, ((-5, 5), (-2, 7), (0, 5)), .3)
        D["root"].location.z = .05 + .10 * abs(math.sin(lt * 5))
        Z6.drop_act(D, t, .10, .55, (0, .2), .4, lt - 1., .6, (.3, 1.6 + .5 * math.sin(lt * 9)), 1)
        cam((lerp(-2.4, .5, ease(u)), lerp(-4.6, -2.5, u), lerp(2.6, 1.0, ease(u))), (0, 1.6, lerp(1.7, 1.05, u)), 25, roll=lerp(-.10, .06, u))
        return {}
    return anim


def s_spray(S, T):
    """Skimming the stripes as the fountains go up, taller than the little world itself."""
    M4.space()
    Q = K.empty("mn")
    O = moon(Q, 1.)
    Q.rotation_euler = (1.05, 0, 0)                            # the stripes on the lit limb, plumes against black
    suns(.6)
    K.light("AREA", (0, 5, 3), 420, (.75, .90, 1), 2., (0, 0, .6))
    P = spray(1300, 4)
    fans(O, 14, 1.3, .10)
    R = K.empty("sa", (-7, 16, 3))
    R.rotation_euler = (.35, .35, 0)
    saturn(R, 2.2)
    K.light("AREA", (-4, 4, 8), 2000, (1, .92, .80), 3, (-7, 16, 3))

    def anim(t, lt, u):
        Q.rotation_euler = (lerp(-1.25, -1.5, u), 0, .3 * math.sin(t * .3))
        bpy.context.view_layer.update()
        spray_move(P, O["stripes"], Q.matrix_world, t, lerp(.5, 1.5, ease(seg(lt, 0, 1.0))), .0062, .75, .15)
        cam((lerp(-2.0, 1.0, ease(u)), lerp(-2.7, -4.3, u), lerp(.5, 1.2, u)), (0, 0, lerp(.75, 1.1, u)), 25, roll=lerp(-.24, .10, ease(u)))
        return {}
    return anim


def s_coat(S, T):
    """A wardrobe opens. What comes out is mostly coat."""
    K.world((.05, .03, .03), 1)
    wl = K.pbr("w", (.03, .20, .24), .8, bump=.2, bscale=8, col2=(.02, .13, .17), cscale=4)
    K.prim("cube", "w", wl, None, loc=(0, 1.6, 2), scale=(6, .1, 3), size=2)
    K.prim("cube", "f", K.pbr("fl", (.26, .10, .04), .35, coat=.6, bump=.2, bscale=5), None, loc=(0, -1, -.05), scale=(6, 4, .05), size=2)
    wd = K.pbr("wd", (.42, .13, .04), .32, coat=.8, bump=.15, bscale=5)
    K.prim("cube", "c0", wd, None, loc=(0, 1.25, 1.25), scale=(.95, .05, 1.3), size=2)
    for s in (-1, 1):
        K.prim("cube", "c1", wd, None, loc=(s * .95, .85, 1.25), scale=(.05, .45, 1.3), bevel=.02, size=2)
    K.prim("cube", "c2", wd, None, loc=(0, .85, 2.58), scale=(1.08, .52, .07), bevel=.03, size=2)
    DR = []
    for s in (-1, 1):
        d = K.empty("dr", (s * .92, .40, 1.25))
        K.prim("cube", "d0", wd, d, loc=(-s * .45, 0, 0), scale=(.45, .035, 1.24), bevel=.02, size=2)
        K.prim("cube", "d1", K.pbr("w2", (.55, .20, .07), .3, coat=.8), d, loc=(-s * .45, -.03, .3), scale=(.30, .02, .70), bevel=.02, size=2)
        K.prim("uv_sphere", "d2", K.pbr("kb", (.95, .6, .18), .2, 1.), d, loc=(-s * .80, -.07, 0), scale=(.045,) * 3, segments=24, ring_count=16)
        DR.append((d, s))
    b = M5.footless()
    H = K.empty("coat", (0, 0, 0), b)
    fur(H, (0, .06, .50), (.40, .36, .46), 2600, (.80, .42, .16), 1, .17)
    fur(H, (0, .10, .98), (.34, .30, .13), 1500, (.95, .90, .82), 2, .15)
    K.light("AREA", (-2.6, -4, 3.4), 200, (1, .92, .82), 1.3, (0, 0, 1))
    K.light("AREA", (3, -1, 2), 90, (.1, .7, .8), 1.3, (0, 0, 1))
    K.light("POINT", (0, .8, 2.3), 26, (1, .7, .35), .2)

    def anim(t, lt, u):
        k = ease(seg(lt, .05, .35))
        for d, s in DR:
            d.rotation_euler = (0, 0, s * 2.0 * k)
        q = seg(lt, .25, .7)
        b.location = (0, lerp(.75, -.45, ease(q)), .22 * math.sin(PI * q))
        b.rotation_euler = (0, .07 * math.sin(t * 9) * (q >= 1), .4 * math.sin(lt * 4) * (q >= 1))
        C.act(t, T.amp(t, "B"), look=(0, .1), wide=.4, brow=-.3, nod=-.05, arms=(1.3, 1.3), blink=lt - .9)
        cam((lerp(-1.4, .6, ease(u)), lerp(-4.2, -3.2, u), lerp(1.0, 1.25, u)), (0, 0, lerp(1.15, .95, u)), 27, roll=lerp(.09, -.07, u))
        return {}
    return anim


def s_bucket(S, T):
    """The case file as a picture: a small moon with a plaster on its cheek, dripping into a bucket, embarrassed."""
    M4.space()
    Q = K.empty("mn", (0, 0, .35))
    O = moon(Q, .85, True)
    pl = K.pbr("pl", (.90, .62, .42), .6, bump=.15, bscale=30)
    for a in (.5, -.7):
        e = K.empty("pe", (.38 * .85, -.915 * .85, -.02 * .85), Q)
        e.rotation_euler = (0, a, .40)
        K.prim("cube", "p0", pl, e, scale=(.20, .014, .055), bevel=.03, size=2)
        K.prim("cube", "p1", K.pbr("p1", (.96, .86, .72), .7), e, loc=(0, -.012, 0), scale=(.06, .010, .045), bevel=.01, size=2)
    K.tube("mo", [(-.13, -.86, .02), (-.05, -.875, .05), (.04, -.87, .02), (.13, -.86, .05)], .018, K.pbr("mk", (.03, .10, .25), .5), Q)
    bk = K.empty("bk", (.10, -.85, -1.15))
    tin = K.pbr("ti", (.85, .12, .06), .25, coat=.8)
    o = K.prim("cone", "b0", tin, bk, loc=(0, 0, 0), radius1=.24, radius2=.34, depth=.46, vertices=72, end_fill_type="NOTHING")
    o.modifiers.new("s", "SOLIDIFY").thickness = .02
    K.prim("torus", "b1", K.pbr("b1", (.85, .87, .9), .2, 1.), bk, loc=(0, 0, .23), major_radius=.34, minor_radius=.018, major_segments=72)
    K.tube("b2", [(-.34, 0, .23), (-.24, -.22, .02), (0, -.32, -.06), (.24, -.22, .02), (.34, 0, .23)], .012, K.pbr("b1", (.85, .87, .9), .2, 1.), bk)
    wt = K.pbr("bw", (.05, .55, .95), .03, coat=1., emit=(.05, .5, 1), es=.6)
    K.prim("cylinder", "b3", wt, bk, loc=(0, 0, .17), radius=.32, depth=.02, vertices=56)
    dr = V.drops(8, wt)
    b = C.robot()
    b.location, b.rotation_euler, b.scale = (-1.45, -.35, -1.35), (0, 0, .75), (.95,) * 3
    fur(K.empty("coat", (0, 0, 0), b), (0, .06, .50), (.40, .36, .46), 2200, (.80, .42, .16), 1, .17)
    suns(.55)

    def anim(t, lt, u):
        Q.rotation_euler = (.04 * math.sin(t * 1.4), .07 * math.sin(t * 1.1), .10 * math.sin(t * .9))
        Q.location.z = .35 + .04 * math.sin(t * 1.6)
        Z5.look(O["eyes"], .35 * math.sin(t * 1.6), -.6, .15 * .85, lt - .9, .3)
        V.drop_move(dr, (.10, -.82, -.40), -1.0, t, 1.1, .04)
        C.act(t, 0, look=(.8, .8), wide=.5, brow=-.4, yaw=.1, nod=-.15, arms=(.4, 1.5 + .2 * math.sin(t * 5)), blink=lt - 1.2)
        cam((lerp(1.6, -.5, ease(u)), lerp(-5.0, -4.6, u), lerp(-.6, .5, u)), (-.28, 0, -.18), 28, roll=lerp(.12, -.07, u))
        return {}
    return anim


def s_plug(S, T):
    """A finger on one crack: another starts. Two fingers, a third. Ziad runs out of hands."""
    M4.space()
    Q = K.empty("mn", (0, .6, .2))
    O = moon(Q, 1.25)
    z = C.ziad((.10, -1.05, -1.0), PI + .15)
    suns(.7)
    P = spray(800, 6)
    A = [O["stripes"][i] for i in (1, 3, 6, 8, 10, 12) if i < len(O["stripes"])]

    def anim(t, lt, u):
        Q.rotation_euler = (-.55, 0, .12 * math.sin(t * .8))
        bpy.context.view_layer.update()
        k = min(len(A), 2 + int(lt * 2.4))
        spray_move(P, A[:k], Q.matrix_world, t, 1.3, .0085, .9, .20)
        q = math.floor(lt * 2.4)
        f = ease(seg(lt * 2.4 - q, 0, .4))
        X = (.30, -.62, 1.55), (.55, -.60, 1.25), (.16, -.64, 1.80), (.48, -.60, 1.62)
        g = [lerp(X[(q - 1) % 4][i], X[q % 4][i], f) for i in range(3)]
        e = [lerp(X[q % 4][i], X[(q + 1) % 4][i], f) for i in range(3)]
        hands(z, ((g[0], g[1], g[2], -1.4, .1), (-e[0], e[1], e[2], -1.4, .1)))
        K.face(z, brows=.9, lids=.6, jaw=T.amp(t, "Z"), yaw=.9 * math.sin(lt * 1.8 + .6), pitch=0, lean=.1, blink=lt - 1.)
        cam((lerp(-2.6, 2.1, ease(u)), lerp(-4.0, -3.7, u), lerp(.2, 1.2, u)), (0, 0, .30), 26, roll=lerp(-.12, .10, u))
        return {}
    return anim


def helmet(parent=None, s=1.):
    """The toy soldier's red helmet with its plume, the one thing that did not melt."""
    R = K.empty("helm", (0, 0, 0), parent)
    m, g = K.pbr("hr", (.80, .04, .03), .22, coat=.9), K.pbr("hg", (1, .68, .2), .15, 1.)
    o = K.prim("uv_sphere", "h0", m, R, scale=(.24, .26, .22), segments=64, ring_count=40)
    K.keep(o, lambda c: c.z > -.04)
    o.modifiers.new("s", "SOLIDIFY").thickness = .016
    K.prim("torus", "h1", g, R, loc=(0, 0, -.02), scale=(1, 1.08, 1), major_radius=.245, minor_radius=.020, major_segments=72)
    K.tube("h2", [(0, -.20, .17), (0, -.08, .27), (0, .08, .27), (0, .22, .15)], .022, g, R)
    f = K.pbr("hp", (.98, .95, .86), .8, sss=.3)
    r = random.Random(2)
    for i in range(46):
        a = -.95 + 1.9 * i / 45
        K.prim("cone", "h3", f, R, loc=(r.uniform(-.018, .018), .27 * math.sin(a) + .0, .10 + .25 * math.cos(a)), rot=(-a + r.uniform(-.2, .2), r.uniform(-.2, .2), 0), radius1=.022, radius2=.004, depth=r.uniform(.13, .19), vertices=8)
    R.scale = (s,) * 3
    return R


def s_helmet(S, T):
    """Close, quiet, suspicious. The golden screw winks in Burghi's palm."""
    B, W, z, b, E = M2.two_shot()
    for _, sp in W["lamps"]:
        sp.data.energy = 6
    SC = Z6.screw("gold", (1, .66, .16), .85, 5)
    st = K.prim("cone", "wk", K.pbr("wk", (1, 1, 1), .3, emit=(1, .92, .7), es=5), None, radius1=.012, radius2=0, depth=.20, vertices=8)
    s2 = K.link(bpy.data.objects.new("wk2", st.data))

    def anim(t, lt, u):
        M1.run_smoke(B, t)
        V.ember_move(E, t, ((-3, 3), (-2.2, 4), (.6, 4)), .5)
        V.walk(W, t, 0)
        p = Vector((-.12, -.62, 1.80 + .02 * math.sin(t * 3)))
        SC.location, SC.rotation_euler = p, (.35, .3 * math.sin(t * 2), t * 1.6)
        q = max(0, 1 - abs(lt - .75) / .25)
        for o, a in ((st, 0), (s2, PI / 2)):
            o.location, o.rotation_euler, o.scale = p + Vector((.05, -.10, .07)), (0, a + lt * 1.5, 0), (q + .001, q + .001, 1.6 * q + .001)
        C.act(t, T.amp(t, "B"), look=(lerp(-.1, .9, ease(seg(lt, .1, .5))), -.1), wide=0, brow=.7, yaw=lerp(-.1, .45, ease(seg(lt, .1, .5))), arms=(.3, 1.4), blink=lt - 1.1)
        k = ease(seg(lt, .6, 1.0))
        hands(z, HANG)
        K.face(z, brows=lerp(.1, 1., k), lids=lerp(.2, .7, k), yaw=lerp(0, -.5, k), pitch=.05, blink=lt - 1.3)
        cam((lerp(.5, -.25, ease(u)), lerp(-2.6, -2.0, u), lerp(2.1, 1.98, u)), (-.02, -.15, 2.02), 32, roll=lerp(-.07, .06, u))
        return {}
    return anim


def s_drop(S, T):
    """On top of a chimney far below, the thief admires himself: a very small helmet, a very large grin."""
    h, B, E = __import__("f213_family").reef(121, (0, 0, 1.6))
    _, mo = V.tower("pk", 1.0, .55, 9, V.rock("pkm", 5.), None, (0, .2, -.1), 5, 80, 90, .4, 1.)
    D = Z6.drop(bag=True)
    D["root"].location = (0, -.05, 1.02)
    D["root"].location = Vector((0, .2, -.1)) + mo[0][0] + Vector((0, 0, -.06))
    gz = D["root"].location.z
    H = helmet(D["body"], .82)
    H.location, H.rotation_euler = (.09, 0, 1.03), (0, .16, 0)
    mr = K.pbr("mr", (.75, .85, .92), .02, 1.)
    M = K.empty("mir", (0, 0, 0))
    K.prim("cylinder", "m0", mr, M, rot=(PI / 2, 0, 0), radius=.17, depth=.02, vertices=56)
    K.prim("torus", "m1", K.pbr("mg", (1, .68, .2), .15, 1.), M, rot=(PI / 2, 0, 0), major_radius=.175, minor_radius=.022, major_segments=56)
    K.tube("m2", [(0, 0, -.18), (0, 0, -.42)], .020, K.pbr("mg", (1, .68, .2), .15, 1.), M)

    def anim(t, lt, u):
        M1.run_smoke(B, t)
        V.ember_move(E, t, ((-4.5, 4.5), (-2.5, 6), (0, 4.5)), .25)
        k = ease(seg(lt, .55, .75))                            # caught: eyes to the camera
        M.location, M.rotation_euler = (-.62, -.25, gz + .72 - .5 * k), (0, .1 * math.sin(t * 3), .9)
        Z6.drop_act(D, t, .08, .8, (lerp(-.9, 0, k), lerp(.2, 0, k)), lerp(.1, 1., k), lt - 1.1, .9 * (1 - k), (lerp(1.2, .4, k), lerp(1.0, .3, k)), .4 * (1 - k), -.10 * math.sin(PI * seg(lt, .55, .85)))
        H.rotation_euler = (0, .16 + .06 * math.sin(t * 5), .2 * math.sin(t * 2))
        cam((lerp(-1.3, .25, ease(u)), lerp(-3.6, -2.4, u), gz + lerp(.1, .75, u)), (0, .1, gz + .55), 29, roll=lerp(.10, -.05, u))
        return {}
    return anim
