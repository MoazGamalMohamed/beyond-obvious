"""FILM 7, scene 10: a red sign. A detective in slippers, a book as big as a square, and a writer who badly needs to sleep.

Lines: 0 B and the people of that year? did they see nothing? | 1 Z a student heard the news, and searched on the internet | 2 B a detective on the sofa! | 3 Z he found a page of an old book, in England. and the very same year! | 4 B what is written in it? | 5 Z a red sign in the sky. after sunset |
6 B this is it! | 7 Z perhaps. the scientists have not agreed yet | 8 B and the line after it? | 9 Z marvellous serpents, in the land | 10 B this writer needs some sleep
"""
import math
import random

try:
    import bpy
    import cast as C
    import kit as K
    import space3 as S3
    import villa as V
    import wood as O
    from f402_crowd import place
    from f511_world import sheep
    from f705_chain import Eyes
    from mathutils import Vector
    from m001_knock import HANG, cam, hands, live
    seg, ease, lerp = K.seg, K.ease, K.lerp
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
FULL = ()
SOURCES = [(1, 1, "Nature (2012)"), (3, 3, "Nature (2012)"), (5, 5, "Nature (2012)"), (7, 7, "Nature (2012)"), (9, 9, "Nature (2012)")]


def shots(T):
    w = T.w
    return [dict(t0=0, f=live(s_sheep)), dict(t0=w(1) - .3, f=live(s_search)), dict(t0=w(2) - .3, f=live(s_sofa)), dict(t0=w(3) - .3, f=live(s_page)), dict(t0=w(4) - .3, f=live(s_read)), dict(t0=w(5) - .3, f=live(s_sky)),
            dict(t0=w(6) - .3, f=live(s_this)), dict(t0=w(7) - .3, f=live(s_tug)), dict(t0=w(8) - .3, f=live(s_turn)), dict(t0=w(9) - .3, f=live(s_snakes)), dict(t0=w(10) - .3, f=live(s_sleep))]


RED = (1, .06, .03)


def glow(name, col, al, es):
    """Light for a hanging veil: bright near the lower edge, thin rays, gone at the top and at both ends (no cut-out edges)."""
    m = K.bpy.data.materials.new(name)
    m.use_nodes = True
    N, L = m.node_tree.nodes, m.node_tree.links.new
    N.clear()
    uv, sx, em, tr, mx, ou = (N.new("ShaderNode" + q) for q in ("UVMap", "SeparateXYZ", "Emission", "BsdfTransparent", "MixShader", "OutputMaterial"))
    L(uv.outputs[0], sx.inputs[0])

    def ramp(src, pts):
        r = N.new("ShaderNodeValToRGB")
        r.color_ramp.interpolation = "EASE"
        e = r.color_ramp.elements
        e[0].position, e[0].color = pts[0][0], (pts[0][1],) * 3 + (1,)
        e[1].position, e[1].color = pts[-1][0], (pts[-1][1],) * 3 + (1,)
        for p, v in pts[1:-1]:
            e.new(p).color = (v, v, v, 1)
        L(src, r.inputs[0])
        return r.outputs[0]

    def mul(a, b):
        q = N.new("ShaderNodeMath")
        q.operation = "MULTIPLY"
        L(a, q.inputs[0])
        if isinstance(b, (int, float)):
            q.inputs[1].default_value = b
        else:
            L(b, q.inputs[1])
        return q.outputs[0]
    mp, ns = N.new("ShaderNodeMapping"), N.new("ShaderNodeTexNoise")
    mp.inputs["Scale"].default_value = (1, .03, 1)
    ns.inputs["Scale"].default_value, ns.inputs["Detail"].default_value = 24., 3
    L(uv.outputs[0], mp.inputs[0])
    L(mp.outputs[0], ns.inputs[0])
    a = mul(ramp(sx.outputs[1], [(0, 0), (.10, 1), (.30, .62), (.62, .20), (1, 0)]), ramp(sx.outputs[0], [(0, 0), (.22, 1), (.78, 1), (1, 0)]))
    a = mul(mul(a, ramp(ns.outputs[0], [(.28, .25), (.68, 1)])), al)
    em.inputs[0].default_value, em.inputs[1].default_value = tuple(col) + (1,), es
    L(a, mx.inputs[0])
    L(tr.outputs[0], mx.inputs[1])
    L(em.outputs[0], mx.inputs[2])
    L(mx.outputs[0], ou.inputs[0])
    return m


def curtains(n_=5, col=RED, es=.55, al=.30, name="ctr"):
    """Red light that hangs and waves. Returns move(lt, g, box) with box = (x0, x1, y0, dy, z0, height)."""
    CS = []
    for i in range(n_):
        n, m = 120, 8
        c = (col[0], min(1, col[1] * (.5 + .4 * i)), col[2])
        o = K.mesh("ct", [(0, 0, 0)] * ((n + 1) * (m + 1)), [(j * (n + 1) + a, j * (n + 1) + a + 1, (j + 1) * (n + 1) + a + 1, (j + 1) * (n + 1) + a) for j in range(m) for a in range(n)], glow("%s%d" % (name, i), c, min(.95, al * 2.9), es * 1.7), None)
        uv = o.data.uv_layers.new()
        for lp in o.data.loops:
            uv.data[lp.index].uv = ((lp.vertex_index % (n + 1)) / n, lp.vertex_index // (n + 1) / m)
        o.visible_shadow = False
        CS.append((o, i, n, m))

    def move(lt, g, box):
        x0, x1, y0, dy, z0, H = box
        for o, i, n, m in CS:
            for a in range(n + 1):
                k = a / n
                x = lerp(x0 + .1 * i * (x1 - x0) * .3, x1 - .1 * (n_ - 1 - i) * (x1 - x0) * .3, k)
                e = math.sin(PI * k) ** .6                                               # it dies away at both ends, like real light
                f = (.85 + .22 * math.sin(k * 9 + i * 2 - lt) + .12 * math.sin(k * 21 + i * 5 + lt * 1.6)) * H * g
                y = y0 + dy * i + H * .12 * math.sin(k * 9 + lt * 1.3 + i)
                zz = z0 + H * .14 * math.sin(k * 7 + i * 1.7 + lt * .7) + (1 - e) * H * .25
                for j in range(m + 1):
                    o.data.vertices[j * (n + 1) + a].co = (x, y, zz + max(.01, f) * j / m)
            o.data.update()
            o.hide_render = g < .02
    return move


def s_sheep(S, T):
    """England, that night. The sky is turning red. The witnesses are eating."""
    K.world((.10, .030, .085), 1.1)
    K.light("SUN", (3, 7, 4), 2.0, (1, .22, .16), .05, (0, 0, 0))
    K.light("AREA", (-3.4, -3.6, 3.0), 120, (1, .74, .50), 1.2, (0, 0, 1))
    K.light("AREA", (3.4, -2.6, 2.6), 70, (.40, .50, 1), 1.5, (0, 0, 1))
    h = O.ground(15., 4., col=(.06, .16, .06), col2=(.10, .22, .07), amp=1.2)
    SH = [sheep((x, y, h(x, y)), r, s) for x, y, r, s in ((-1.55, .35, .5, .95), (1.45, .25, -.6, 1.0), (.75, 1.6, .3, .9), (-.7, 2.1, -.2, .9), (2.6, 1.9, .8, .9))]
    CT = curtains(5, RED, .30, .26, "cts")
    hs, rf = K.pbr("whs", (.60, .46, .32), .9, bump=.4, bscale=12), K.pbr("thx", (.42, .26, .08), 1., bump=1., bscale=18)
    for x, y in ((-3.6, 6), (3.9, 7), (1.0, 8.5)):
        z = h(x, y)
        K.prim("cylinder", "h", hs, None, loc=(x, y, z + .5), radius=.95, depth=1.2, vertices=40)
        K.prim("cone", "h", rf, None, loc=(x, y, z + 1.65), radius1=1.35, radius2=.05, depth=1.3, vertices=40)
        K.prim("cube", "h", K.pbr("wdg", (1, .6, .2), .5, emit=(1, .50, .12), es=2.2), None, loc=(x - .25, y - .93, z + .62), scale=(.14, .05, .17), size=2, bevel=.02)
    b = O.burghi()

    def anim(t, lt, u):
        CT(lt, 1, (-11, 11, 14, .8, 3.0, 6.))
        for i, E in enumerate(SH):
            E = E[0] if isinstance(E, (tuple, list)) else E
            E.rotation_euler.x = .10 + .06 * math.sin(lt * 4 + i * 1.7)
        k = ease(seg(lt, .5, .9))
        place(b, 0, -.30, .05 * abs(math.sin(lt * 6)), lerp(.7, -.7, ease(u)))
        C.act(t, T.amp(t, "B"), look=(lerp(.5, -.5, u), -.2), wide=1, brow=-.6, tilt=.12 * math.sin(lt * 3), arms=(lerp(1.0, 1.9, k), lerp(1.0, 1.9, k)), blink=lt - 1.1)
        cam((lerp(-1.5, .6, ease(u)), lerp(-3.4, -4.3, u), lerp(.7, 1.3, u)), (0, .2, lerp(1.05, 1.18, u)), 27, roll=lerp(-.07, .05, u))
        return {}
    return anim


def den(k=1.):
    """A student's room late at night: a plum wall, a mustard sofa, a lamp, a moon in the window."""
    K.world((.055, .030, .085), 1.1 * k)
    K.light("AREA", (-3.2, -3.4, 3.2), 105 * k, (1, .66, .36), 1.2, (0, 0, 1))
    K.light("AREA", (3.4, -2.6, 2.6), 75 * k, (.35, .60, 1), 1.4, (0, 0, 1))
    K.light("POINT", (2.05, 1.0, 1.75), 60 * k, (1, .62, .28), .15)
    K.prim("cube", "wl", K.pbr("dwl", (.15, .055, .20), .9, bump=.1, bscale=20), None, loc=(0, 2.0, 2), scale=(7, .05, 3), size=2)
    K.prim("cube", "fl", K.pbr("dfl", (.30, .13, .05), .4, bump=.25, bscale=6, coat=.3), None, loc=(0, 0, -.05), scale=(7, 5, .05), size=2)
    K.prim("cylinder", "rg", K.pbr("drg", (.05, .34, .36), 1., bump=1., bscale=40), None, loc=(0, -.1, .012), radius=2.0, depth=.024, vertices=90)
    sf = K.pbr("sfa", (.86, .48, .06), .85, bump=.25, bscale=50, sss=.05)
    K.prim("cube", "sf", sf, None, loc=(0, .72, .30), scale=(1.35, .48, .24), bevel=.10, size=2)
    K.prim("cube", "sf", sf, None, loc=(0, 1.18, .68), scale=(1.35, .17, .52), bevel=.14, size=2)
    for q in (-1, 1):
        K.prim("cube", "sf", sf, None, loc=(1.40 * q, .72, .46), scale=(.17, .50, .42), bevel=.13, size=2)
        K.prim("cube", "sf", sf, None, loc=(.60 * q, .62, .56), scale=(.57, .42, .10), bevel=.08, size=2)
    K.tube("lp", [(2.05, 1.1, 0), (2.05, 1.1, 1.5)], .02, K.pbr("gol", (1, .66, .22), .22, 1.))
    V.lathe("lp", [(.30, 0), (.17, .36)], K.pbr("lms", (1, .72, .40), .8, emit=(1, .55, .22), es=1.6), None, n=50).location = (2.05, 1.1, 1.5)
    wn = K.empty("wn", (-2.15, 1.93, 1.85))
    K.prim("cube", "w", K.pbr("wng", (.02, .05, .16), .2, emit=(.03, .08, .26), es=.8), wn, scale=(.52, .02, .62), size=2)
    K.prim("uv_sphere", "w", K.pbr("moo", (1, .94, .78), .9, emit=(1, .90, .70), es=1.4), wn, loc=(.16, -.03, .22), scale=(.15, .02, .15))
    fr = K.pbr("wfr", (.80, .72, .60), .5)
    for x, z, a, b in ((0, .64, .57, .04), (0, -.64, .60, .05), (-.54, 0, .04, .64), (.54, 0, .04, .64), (0, 0, .025, .62), (0, 0, .52, .025)):
        K.prim("cube", "w", fr, wn, loc=(x, -.04, z), scale=(a, .03, b), size=2, bevel=.008)
    q = random.Random(3)
    K.prim("cube", "sh", K.pbr("trs", (.30, .14, .06), .3, coat=.7), None, loc=(.2, 1.86, 2.08), scale=(1.1, .13, .03), size=2, bevel=.01)
    x = -.8
    while x < 1.15:
        w, hh = q.uniform(.03, .06), q.uniform(.18, .30)
        c = q.choice(((.80, .16, .08), (.06, .42, .42), (.95, .60, .12), (.20, .30, .60), (.86, .80, .66)))
        K.prim("cube", "bk", K.pbr("bks%.2f" % c[0], c, .7), None, loc=(x + w, 1.84, 2.11 + hh), scale=(w, .09, hh), size=2, bevel=.008)
        x += 2 * w + .008


def laptop(par=None, k=1.):
    E = K.empty("lt", (0, 0, 0), par)
    g = K.pbr("ltg", (.55, .58, .64), .3, .9)
    K.prim("cube", "l", g, E, scale=(.25, .17, .012), size=2, bevel=.008)
    L = K.empty("ll", (0, -.17, .01), E)
    L.rotation_euler.x = .32
    K.prim("cube", "l", g, L, loc=(0, 0, .17), scale=(.25, .010, .17), size=2, bevel=.008)
    K.prim("cube", "l", K.pbr("scr", (.35, .75, 1), .4, emit=(.35, .75, 1), es=1.6 * k), L, loc=(0, .012, .17), scale=(.23, .002, .15), size=2)
    K.prim("ico_sphere", "l", K.pbr("gol", (1, .66, .22), .22, 1.), L, loc=(0, -.012, .17), scale=(1, .2, 1), subdivisions=3, radius=.03)
    return E


def reader(x=-.10, s=1.):
    """The student under a blanket on the sofa, laptop on the knees. Returns (F, laptop)."""
    F = O.person("reader", (x, .62, .16), 0, s)
    bl = K.pbr("blk", (.80, .20, .10), .95, bump=.6, bscale=30, sss=.1)
    n, m = 40, 24
    v = [(x + .55 * (2 * i / n - 1), lerp(.62, -.02, j / m), .60 + .20 * math.exp(-((2 * i / n - 1) / .55) ** 2) * math.sin(PI * min(1, .25 + j / m)) - .62 * max(0, j / m - .80) / .2 * .8 + .012 * math.sin(i * 1.1 + j * .7)) for j in range(m + 1) for i in range(n + 1)]
    K.mesh("bl", v, [(j * (n + 1) + i, j * (n + 1) + i + 1, (j + 1) * (n + 1) + i + 1, (j + 1) * (n + 1) + i) for j in range(m) for i in range(n)], bl).modifiers.new("t", "SOLIDIFY").thickness = -.03
    lp = laptop()
    lp.location = (x, .22, .86)
    K.light("AREA", (x, .10, 1.10), 2.2, (.40, .78, 1), .3, (x, .6, 1.25))
    return F, lp


def s_search(S, T):
    """One click, and the whole wide world flies out of a laptop."""
    den()
    F, lp = reader(-.25)
    q = random.Random(5)
    cs = [K.pbr("wb%d" % i, c, .4, emit=c, es=.9) for i, c in enumerate(((.30, .75, 1), (1, .62, .16), (.95, .30, .30), (.25, .85, .60)))]
    PG = []
    for i in range(46):
        e = K.empty("pg", (0, 0, 0))
        w, h = q.uniform(.07, .15), q.uniform(.06, .12)
        K.prim("cube", "p", K.pbr("ppw", (.96, .95, .92), .7), e, scale=(w, .006, h), size=2, bevel=.008)
        K.prim("cube", "p", cs[i % 4], e, loc=(0, -.008, h * .74), scale=(w, .003, h * .24), size=2)
        for j in range(3):
            K.prim("cube", "p", K.pbr("pgl", (.55, .58, .62), .8), e, loc=(-.02 * j, -.008, h * (.30 - .36 * j)), scale=(w * (.8 - .15 * j), .002, h * .09), size=2)
        PG.append((e, [q.random() for _ in range(5)]))
    z = O.ziad((-1.95, -.35, 0), .5)

    def anim(t, lt, u):
        g = seg(lt, .5, 1.2)
        for e, r in PG:
            k = (lt * .16 * (1 + r[0]) + r[1]) % 1
            a = 2 * PI * r[2] + 5 * k
            R = lerp(.05, 1.15 + .5 * r[3], ease(min(1, k * 1.8)))
            e.location = (-.25 + R * math.cos(a) * 1.25, .05 + .45 * R * math.sin(a), 1.02 + 2.0 * k + .08 * math.sin(lt * 2 + r[4] * 9))
            e.rotation_euler = (.2 * math.sin(lt + r[0] * 9), .3 * math.sin(lt * 1.4 + r[1] * 9), .4 * math.sin(lt + r[2] * 9))
            e.scale = (max(.001, g * min(1, k * 5) * (1 - seg(k, .9, 1))),) * 3
        s = math.sin(lt * 22)
        F.pose(t, look=(.4 * math.sin(lt * 5), -.35), wide=.6 + .4 * g, brow=.3 + .5 * g, nod=.10, tilt=.03 * math.sin(lt * 2), a=(.10, -.36, .78 + .02 * s), b=(-.10, -.36, .78 - .02 * s), blink=lt - 1.3)
        k = ease(seg(lt, .1, .5))
        hands(z, HANG, ((lerp(.36, .54, k), -.32, lerp(1.05, 1.28, k), .1, .8), (-.36, -.32, 1.08, .1, .6)), k)
        K.face(z, brows=.5, lids=.05, jaw=T.amp(t, "Z"), yaw=lerp(-.1, .4, .5 + .5 * math.sin(lt * 1.3)), blink=lt - 1.6)
        S3.wear(z)
        cam((lerp(1.5, -.7, ease(u)), lerp(-4.0, -4.3, u), lerp(1.0, 1.7, u)), (-.55, 0, lerp(1.15, 1.25, u)), 27, roll=lerp(.07, -.04, u))
        return {}
    return anim


def s_sofa(S, T):
    """The cushions give birth to a robot with a lens. The detective moves his feet."""
    den()
    F, lp = reader(-.45)
    b = O.burghi()
    L = K.empty("lm", (0, 0, 0))
    O.glass(L, .13)
    cu = [K.prim("cube", "cu", K.pbr("cus%d" % i, c, .9, bump=.4, bscale=40), None, scale=(.24, .09, .24), size=2, bevel=.08) for i, c in enumerate(((.06, .42, .42), (.80, .16, .08), (.95, .60, .12)))]

    def anim(t, lt, u):
        k = seg(lt, .05, .45)
        j = 1 - (1 - k) ** 3 + .25 * math.sin(PI * k)
        place(b, .62, .42, lerp(-.75, .02, j), lerp(-.8, -.2, k) + .08 * math.sin(lt * 4))
        C.act(t, T.amp(t, "B"), look=(-.6, .0), wide=.6, brow=.8, tilt=.12 * math.sin(lt * 4), arms=(2.0, 1.2), blink=lt - .9)
        O.hold(L, .12, .3)
        for i, o in enumerate(cu):
            g = max(0, lt - .12)
            o.location = (.62 + (i - 1) * (.30 + 1.1 * min(g, .7)), .30 - .5 * min(g, .8) + .1 * i, max(.12 + .02 * i, .85 + 3.0 * g - 4.5 * g * g))
            o.rotation_euler = (g * 3 * (g < .95), (i - 1) * min(g, .95) * 4, .3 * i)
        F.pose(t, look=(.8, .1), wide=1, brow=.9, yaw=.45 * ease(k), tilt=-.10 * k, a=(.12, -.36, .78), b=(-.12, -.36, .78), blink=9)
        cam((lerp(-1.4, .6, ease(u)), lerp(-3.3, -3.6, u), lerp(1.7, 1.35, u)), (.10, 0, lerp(1.08, 1.12, u)), 27, roll=lerp(-.08, .05, u))
        return {}
    return anim


# ---------------------------------------------------------------- the giant book
def pz(x):
    """The height of the open page at x."""
    a = abs(x)
    return .30 * (1 - math.exp(-a * 2.6)) * (1 - .10 * a / 4.2) + .02


def scribe(par, x0, x1, y, m, seed=1, h=.075, up=.012, r=.012):
    """A line of old handwriting that nobody has to be able to read: loops and strokes on the page. Returns its words."""
    q, x, out = random.Random(seed), x0, []
    while x < x1 - .12:
        L = min(x1 - x, q.uniform(.22, .52))
        P, n = [], int(L / .040)
        for i in range(n + 1):
            xx = x + L * i / n
            yy = y + h * (.5 * (1 if i % 2 else -1) * q.uniform(.5, 1.) + (.7 * (q.random() < .13)) - (.6 * (q.random() < .10)))
            P.append((xx + (.018 if i % 2 else 0), yy, pz(xx) + up))
        out.append(K.tube("ink", P, r, m, par))
        x += L + .10
    return out


def gbook(k=1., red=True, sky=(.030, .060, .10), text=True, lines=8, light=1.):
    """An open book the size of a dance floor, by candlelight. Returns (page empty, ink words)."""
    K.world(sky, 1.1 * k)
    K.light("AREA", (-3.6, -3.4, 3.6), 185 * k * light, (1, .72, .42), 1.1, (0, 0, .8))
    K.light("AREA", (3.8, -2.4, 3.0), 85 * k * light, (.35, .62, 1), 1.5, (0, 0, .8))
    K.light("AREA", (0, 5, 4), 230 * k * light, (1, .50, .22), 2., (0, 1, .5))
    K.prim("cube", "tb", K.pbr("dkt", (.14, .055, .025), .4, bump=.35, bscale=3, coat=.4), None, loc=(0, 3, -.32), scale=(20, 14, .05), size=2)
    K.prim("cube", "cv", K.pbr("cvr", (.36, .07, .04), .55, bump=.5, bscale=20), None, loc=(0, .9, -.22), scale=(4.6, 3.6, .05), size=2, bevel=.03)
    E = K.empty("pgs", (0, 0, 0))
    pa = K.pbr("prc", (.93, .80, .56), .85, bump=.18, bscale=5, sss=.12, col2=(.84, .66, .40), cscale=1.3)
    n, m = 120, 10
    v = [((i / n - .5) * 8.6, -2.4 + 6.6 * j / m, pz((i / n - .5) * 8.6)) for j in range(m + 1) for i in range(n + 1)]
    K.mesh("pg", v, [(j * (n + 1) + i, j * (n + 1) + i + 1, (j + 1) * (n + 1) + i + 1, (j + 1) * (n + 1) + i) for j in range(m) for i in range(n)], pa, E)
    ed = [K.pbr("pge%d" % i, c, .9) for i, c in enumerate(((.90, .78, .56), (.66, .50, .30)))]
    for i in range(9):                                                                   # the pile of pages below
        K.tube("ed", [((j / 40 - .5) * 8.6, -2.40 - .004 * i, pz((j / 40 - .5) * 8.6) * (1 - i / 9) - .02 - .017 * i) for j in range(41)], .014, ed[i % 2], E)
    W_ = []
    if text:
        ik, rk = K.pbr("ink", (.05, .022, .012), .5, coat=.3), K.pbr("inr", (.70, .05, .03), .5, coat=.3)
        for s in (-1, 1):
            for j in range(lines):
                y = 3.3 - .62 * j
                a, b = (-3.95, -.55) if s < 0 else (.55, 3.95)
                if s > 0 and j < 2:
                    a = 1.75
                W_ += [(o, s, j) for o in scribe(E, a, b, y, rk if j in (0, 5) else ik, 10 * j + s, .10)]
        go = K.pbr("gol", (1, .66, .22), .22, 1.)                                        # the painted capital
        K.prim("cube", "cp", K.pbr("cpb", (.04, .16, .42), .4, coat=.4), E, loc=(1.10, 3.0, pz(1.1) + .01), scale=(.46, .52, .012), size=2, bevel=.01)
        K.tube("cp", [(1.10 + .30 * math.cos(i * .42) * (1 - i / 34), 3.0 + .34 * math.sin(i * .42) * (1 - i / 34), pz(1.1) + .04) for i in range(30)], .035, go, E, [1.2, 1, .5])
    return E, W_


def candle(loc, s=1.):
    E = K.empty("cn", loc)
    E.scale = (s,) * 3
    K.prim("cylinder", "c", K.pbr("wax", (.95, .86, .66), .5, sss=.6), E, loc=(0, 0, .5), radius=.16, depth=1., vertices=50, bevel=.03)
    f = K.prim("uv_sphere", "c", K.pbr("flm", (1, .62, .18), .5, emit=(1, .50, .12), es=5.), E, loc=(0, 0, 1.20), scale=(.055, .055, .15))
    K.light("POINT", (loc[0], loc[1] - .1, loc[2] + 1.35 * s), 60 * s, (1, .58, .24), .15)
    return f


def flick(f, t):
    f.scale = (.055 + .008 * math.sin(t * 17), .055, .15 + .02 * math.sin(t * 13) + .012 * math.sin(t * 29))


def s_page(S, T):
    """They step out onto the page. A year stands up out of the ink, taller than both of them."""
    E, W_ = gbook()
    f = candle((-3.3, 4.9, -.3), 2.2)
    rd, gd = K.pbr("inr2", (.80, .06, .03), .35, coat=.6), K.pbr("gol", (1, .66, .22), .22, 1.)
    D = K.empty("dg", (.75, 1.1, .30))
    V.digits("774", rd, 2.5, .10, .03, D, (0, 0, .02))
    z, b = O.ziad((-1.25, -.35, pz(-1.25)), .5), O.burghi()
    w = T.lines[3]["words"]
    a = T.w(3, len(w) - 2) - T.w(3) + .1

    def anim(t, lt, u):
        flick(f, t)
        k = seg(lt, a, a + .45)
        k = ease(k) + .12 * math.sin(PI * k)
        D.rotation_euler.x = -PI / 2 * .98 * (1 - k)
        q = ease(seg(lt, .0, .8))
        hands(z, HANG, ((lerp(.36, .54, q), -.34, lerp(1.05, 1.24 + .1 * k, q), .1, .8), (-.36, -.32, 1.08, .1, .6)), q)
        K.face(z, brows=.7, lids=.03, jaw=T.amp(t, "Z"), yaw=lerp(-.1, .45, ease(seg(lt, a - .4, a))), pitch=lerp(.1, 0, k), blink=lt - 1.6)
        S3.wear(z)
        x = lerp(.2, 2.25, ease(seg(lt, .1, a - .2)))
        place(b, x, -.55, pz(x), lerp(1.2, -.4, ease(seg(lt, a - .4, a))))
        C.act(t, 0, look=(lerp(.3, -.5, k), lerp(-.7, .5, k)), wide=lerp(.4, 1, k), brow=.4, nod=lerp(.12, -.08, k), arms=(lerp(1.1, 2.2, k), 1.1), blink=lt - 1.)
        cam((lerp(-2.4, .3, ease(u)), lerp(-3.9, -5.0, ease(u)), lerp(2.8, 1.75, u)), (.35, .1, lerp(.95, 1.22, u)), 26, roll=lerp(-.08, .04, u))
        return {}
    return anim


def s_read(S, T):
    """He rides along the line, nose down, one wheel in the ink. The ink comes along."""
    E, W_ = gbook()
    f = candle((3.4, 4.6, -.3), 2.2)
    b = O.burghi()
    L = K.empty("lm", (0, 0, 0))
    O.glass(L, .16)
    ik = K.pbr("ink", (.05, .022, .012), .5, coat=.3)
    TR = [K.prim("ico_sphere", "sp", ik, None, subdivisions=3, radius=.030) for _ in range(40)]

    def anim(t, lt, u):
        flick(f, t)
        x = lerp(.75, 2.7, seg(u, 0, 1))
        place(b, x, -.30, pz(x), .75 + .15 * math.sin(lt * 5))
        C.act(t, T.amp(t, "B"), look=(.5, -.7), wide=.9, brow=.5, tilt=.10 * math.sin(lt * 6), nod=.16, arms=(1.45, 2.0), blink=lt - .8)
        O.hold(L, .0, .5, 1)
        for i, o in enumerate(TR):
            xx = .70 + .055 * i
            o.location = (xx, -.27 + .03 * math.sin(i * 2.4), pz(xx) + .008)
            o.scale = (1.2 + .5 * math.sin(i * 1.9), 1, .3)
            o.hide_render = xx > x - .05
        cam((x + lerp(1.0, -.5, ease(u)), lerp(-2.9, -3.1, u), lerp(1.0, 1.7, u)), (x + .1, 0, lerp(1.22, 1.24, u)), 28, roll=lerp(.09, -.05, u))
        return {}
    return anim


def village(n=6):
    """Paper houses that stand up out of the book. Returns the hinged cards."""
    q = random.Random(8)
    out = []
    pal = [(.10, .12, .24), (.14, .10, .26), (.08, .16, .26)]
    for i in range(n):
        x, y = -2.9 + 5.8 * i / (n - 1), 1.35 + .5 * (i % 2)
        H = K.empty("hg", (x, y, pz(x)))
        m = K.pbr("pcv%d" % (i % 3), pal[i % 3], .85, bump=.2, bscale=30)
        w, h = q.uniform(.42, .58), q.uniform(.45, .70)
        if i == 3:
            o = [(-.45, 0), (.45, 0), (.45, .75), (.17, .75), (.17, 1.35), (0, 1.85), (-.17, 1.35), (-.17, .75), (-.45, .75)]   # a tower
        else:
            o = [(-w, 0), (w, 0), (w, h), (w * 1.18, h), (0, h + .55), (-w * 1.18, h), (-w, h)]
        c = K.mesh("cd", [(p[0], 0, p[1]) for p in o], [tuple(range(len(o)))], m, H, smooth=False)
        c.modifiers.new("t", "SOLIDIFY").thickness = .03
        for s in (-1, 1):
            K.prim("cube", "cw", K.pbr("wdg", (1, .6, .2), .5, emit=(1, .50, .12), es=2.2), H, loc=(s * .2, -.03, .30), scale=(.055, .012, .075), size=2)
        out.append((H, i))
    return out


def s_sky(S, T):
    """The page folds up into a village at dusk, and over the paper roofs hangs something red."""
    E, W_ = gbook(.80, lines=8, sky=(.035, .022, .080))
    VL = village()
    CT = curtains(5)
    K.light("AREA", (.4, 2.2, 4.6), 160, (1, .10, .06), 2.4, (0, 0, .5))
    SU = K.prim("uv_sphere", "su", K.pbr("sup", (1, .56, .14), .6, emit=(1, .42, .06), es=1.6), None, loc=(-2.2, 2.7, 1.2), scale=(.42, .05, .42))
    z, b = O.ziad((-1.75, -.30, pz(-1.75)), .5), O.burghi()
    w = T.lines[5]["words"]

    def anim(t, lt, u):
        for H, i in VL:
            k = seg(lt, .05 + .10 * i, .45 + .10 * i)
            H.rotation_euler.x = -PI / 2 * .98 * (1 - ease(k) - .14 * math.sin(PI * k))
        g = ease(seg(lt, .7, 1.7))
        SU.location.z = lerp(1.5, -.2, ease(seg(lt, .2, 1.8)))
        CT(lt, g, (-3.6, 3.6, 2.9, .32, lerp(.6, 2.15, g), 2.2))
        k = ease(seg(lt, .1, .5))
        hands(z, HANG, ((lerp(.36, .54, k), -.32, lerp(1.05, 1.50, k), .1, .8), (-.36, -.32, 1.08, .1, .6)), k)
        K.face(z, brows=.7, lids=.03, jaw=T.amp(t, "Z"), yaw=lerp(-.1, .45, .5 + .5 * math.sin(lt * 1.3)), pitch=-.10, blink=lt - 1.7)
        S3.wear(z)
        place(b, 1.55, -.45, pz(1.55), lerp(-.3, -.6, u))
        C.act(t, 0, look=(-.3, .9 * g), wide=1, brow=.4, nod=-.12 * g, arms=(1.3, 1.3), blink=lt - 1.1)
        cam((lerp(1.6, -.4, ease(u)), lerp(-4.1, -5.2, u), lerp(.95, 1.45, u)), (0, .2, lerp(1.35, 1.72, u)), 25, roll=lerp(.06, -.04, u))
        return {}
    return anim


def s_this(S, T):
    """Two arms, one wheel, and red light all over his face."""
    E, W_ = gbook(.45, sky=(.13, .015, .03))
    VL = village(4)
    K.light("AREA", (0, -3.0, 4.2), 150, (1, .10, .06), 1.2, (0, 0, 1))
    b = O.burghi()
    q = random.Random(4)
    m = K.pbr("spr", (1, .20, .08), .4, emit=(1, .16, .05), es=2.4)
    SP = [(K.prim("ico_sphere", "sk", m, None, subdivisions=2, radius=q.uniform(.012, .030)), [q.random() for _ in range(4)]) for _ in range(60)]

    def anim(t, lt, u):
        for H, i in VL:
            H.rotation_euler.x = .05 * math.sin(lt * 4 + i)
        for o, r in SP:
            k = (lt * (.35 + .3 * r[0]) + r[1]) % 1
            o.location = (lerp(-2.4, 2.4, r[2]) + .2 * math.sin(lt * 2 + r[0] * 9), lerp(-1.2, 1.6, r[3]), .3 + 2.6 * k)
            o.scale = (math.sin(PI * k),) * 3
        s = abs(math.sin(lt * 7))
        place(b, 0, -.25, pz(0) + .16 * s, .30 * math.sin(lt * 3.5))
        C.act(t, T.amp(t, "B"), look=(0, .3), wide=1, brow=.9, tilt=.10 * math.sin(lt * 7), arms=(2.5 + .2 * s, 2.5 - .2 * s), blink=9)
        cam((lerp(-1.0, .8, ease(u)), lerp(-3.0, -2.6, u), lerp(.6, 1.0, u)), (0, 0, lerp(1.15, 1.24, u)), 28, roll=lerp(-.12, .08, u))
        return {}
    return anim


def s_tug(S, T):
    """Three scholars, one red ribbon of sky, and no agreement in any direction."""
    E, W_ = gbook(1.)
    f = candle((-3.4, 4.6, -.3), 2.2)
    X = [O.person("expert1", (.10, .55, pz(.1)), 0, 1.), O.person("expert2", (1.05, .95, pz(1.05)), 0, 1.), O.person("expert3", (1.95, .50, pz(1.95)), 0, 1.)]
    rm = K.pbr("rbn", (1, .07, .04), .5, emit=(1, .06, .03), es=.9)
    n = 60
    RB = K.mesh("rb", [(0, 0, 0)] * (2 * (n + 1)), [(i, i + 1, n + 2 + i, n + 1 + i) for i in range(n)], rm)
    RB.modifiers.new("t", "SOLIDIFY").thickness = .012
    z = O.ziad((-1.25, -.30, pz(-1.25)), .5)
    b = O.burghi()

    def anim(t, lt, u):
        flick(f, t)
        s = math.sin(lt * 4.2)
        for i, F in enumerate(X):
            d = .10 * math.sin(lt * 4.2 + i * 2.1)
            F.pose(t, look=((.7, 0, -.7)[i], .1), wide=.4 + .5 * abs(s), brow=-.7, yaw=(.35, .1, -.35)[i], tilt=d * 1.3, lean=d * .5, a=(.34, -.36, 1.02 + d), b=(-.34, -.36, 1.02 - d), blink=lt - .7 - .5 * i)
        P = [Vector((-.42, .12, 1.45)), Vector((-.24, .19, 1.32 - .1 * s)), Vector((.44, .19, 1.32 + .1 * s)), Vector((.71, .59, 1.32 + .1 * s)), Vector((1.39, .59, 1.32 - .1 * s)), Vector((1.61, .14, 1.32 - .08 * s)), Vector((2.29, .14, 1.32 + .08 * s)), Vector((2.62, .05, 1.0))]
        for i in range(n + 1):
            k = i / n * (len(P) - 1)
            j = min(len(P) - 2, int(k))
            p = P[j].lerp(P[j + 1], k - j)
            w = .13 * (1 - .55 * abs(math.cos(PI * k)))
            y = p.y - .04 + .03 * math.sin(k * 7 + lt * 8)
            RB.data.vertices[i].co = (p.x, y, p.z - w)
            RB.data.vertices[n + 1 + i].co = (p.x, y, p.z + w)
        RB.data.update()
        k = ease(seg(lt, .1, .5))
        hands(z, HANG, ((lerp(.36, .46, k), -.36, lerp(1.05, 1.20, k), .1, 1.), (lerp(-.36, -.46, k), -.36, lerp(1.08, 1.20, k), .1, 1.)), k)
        K.face(z, brows=.5, lids=.10, jaw=T.amp(t, "Z"), yaw=lerp(-.15, .35, .5 + .5 * math.sin(lt * 1.2)), blink=lt - 1.3)
        S3.wear(z)
        place(b, 2.70, -.35, pz(2.7), -.9)
        C.act(t, 0, look=(-.5 + .4 * s, .1), wide=.7, brow=-.4, arms=(1.1, 1.1), blink=lt - 1.9)
        cam((lerp(2.0, -.2, ease(u)), lerp(-4.0, -4.9, u), lerp(2.2, 1.6, u)), (.62, .1, lerp(1.15, 1.17, u)), 26, roll=lerp(-.06, .05, u))
        return {}
    return anim


def s_turn(S, T):
    """The next line is under the flap. He puts his back into it."""
    E, W_ = gbook()
    f = candle((-3.3, 4.7, -.3), 2.2)
    pa, ik = K.pbr("prc", (.93, .80, .56), .85, bump=.18, bscale=5, sss=.12, col2=(.84, .66, .40), cscale=1.3), K.pbr("ink", (.05, .022, .012), .5, coat=.3)
    n, m = 60, 12
    PG = K.mesh("lf", [(0, 0, 0)] * ((n + 1) * (m + 1)), [(j * (n + 1) + i, j * (n + 1) + i + 1, (j + 1) * (n + 1) + i + 1, (j + 1) * (n + 1) + i) for j in range(m) for i in range(n)], pa)
    PG.modifiers.new("t", "SOLIDIFY").thickness = .012
    gr = K.pbr("grl", (.20, .80, .25), .5, emit=(.15, .9, .25), es=1.4)
    EY = [Eyes(None, (1.35 + .62 * i, .75 + .25 * (i % 2), .52), .085, 1.15, (.12, .46, .14)) for i in range(4)]
    b = O.burghi()

    def anim(t, lt, u):
        flick(f, t)
        a = ease(seg(lt, .1, 1.2)) * .95 + .05 * math.sin(lt * 11)
        for i in range(n + 1):
            s = 4.0 * i / n
            ph = a * (.35 + .75 * (i / n) ** .7)
            x, zz = .10 + s * math.cos(ph) * (1 - .10 * a), pz(.1 + s) * (1 - a) + s * math.sin(ph) * .62 + .02
            for j in range(m + 1):
                PG.data.vertices[j * (n + 1) + i].co = (x, .55 + 3.5 * j / m, zz)
        PG.data.update()
        for i, y in enumerate(EY):
            y.look(-.6 * math.sin(lt * 3), -.3, 0 if a > .30 + .12 * i else 1)
        place(b, lerp(2.75, 1.75, ease(seg(lt, .1, 1.2))), -.30, pz(2.2), -.75)
        C.act(t, T.amp(t, "B"), look=(-.4, .6), wide=.7, brow=-.9, tilt=-.16 + .04 * math.sin(lt * 14), arms=(2.4, 2.4), blink=lt - .9)
        cam((lerp(3.0, .9, ease(u)), lerp(-3.4, -3.9, u), lerp(1.0, 1.5, u)), (1.35, .1, lerp(1.12, 1.18, u)), 27, roll=lerp(.09, -.05, u))
        return {}
    return anim


def serpent(col, col2, seed=1, r=.11, n=60):
    """A marvellous serpent: rings of two colours, a crest, a forked tongue, a very good opinion of itself."""
    a, b, go = K.pbr("sna%d" % seed, col, .28, coat=.8, bump=.6, bscale=26), K.pbr("snb%d" % seed, col2, .28, coat=.8, bump=.6, bscale=26), K.pbr("gol", (1, .66, .22), .22, 1.)
    B = [K.prim("ico_sphere", "sn", a if (i // 3) % 2 else b, None, subdivisions=3, radius=r * (1.12 if i < 3 else lerp(1.05, .28, (i / n) ** 1.6))) for i in range(n)]
    H = K.empty("snh", (0, 0, 0))
    K.prim("ico_sphere", "h", a, H, scale=(1.05, 1.35, .85), subdivisions=5, radius=r * 1.55)
    y = Eyes(H, (0, -r * .75, r * 1.05), r * .55, 1.15, tuple(c * .8 for c in col))
    for i in range(5):
        K.prim("cone", "h", go, H, loc=(0, r * (-.1 + .42 * i), r * (1.62 - .10 * i)), rot=(-.5, 0, 0), radius1=r * .22, radius2=.002, depth=r * 1.1, vertices=16)
    tg = K.empty("tg", (0, -r * 1.9, -r * .2), H)
    m = K.pbr("tng", (.90, .06, .10), .3, coat=.6)
    K.tube("t", [(0, 0, 0), (0, -r * .7, -.01)], .012, m, tg)
    for q in (-1, 1):
        K.tube("t", [(0, -r * .7, -.01), (q * .03, -r * 1.1, .01)], .008, m, tg)
        K.tube("h", [(q * r * .3, -r * 1.95, r * .15), (q * r * .9, -r * 1.75, r * .30)], .010, K.pbr("ink", (.05, .022, .012), .5), H)

    def move(path, t, flap=1.):
        """path(s) for s in 0..1 from the head back."""
        P = [Vector(path(i * .017)) for i in range(n)]
        for o, p in zip(B, P):
            o.location = p
        d = (P[0] - P[3]).normalized()
        H.location = P[0] + d * r * .6 + Vector((0, 0, r * .3))
        H.rotation_euler = (0, 0, math.atan2(d.x, -d.y) * .55)
        tg.scale = (1, max(.05, math.sin(t * 9)), 1)
        y.look(.4 * math.sin(t * 2), .1, 0 if math.sin(t * 1.1 + r * 90) > -.97 else 1)
    return move


def s_snakes(S, T):
    """They come out of the ink in three colours. One of them wears Ziad like a scarf."""
    E, W_ = gbook(1.05, sky=(.045, .055, .12))
    f = candle((3.5, 4.7, -.3), 2.2)
    A = [serpent((.95, .30, .06), (1, .76, .18), 1, .115), serpent((.06, .55, .42), (.70, .90, .30), 2, .125), serpent((.06, .20, .60), (1, .80, .30), 3, .105)]
    z, b = O.ziad((-.85, -.20, pz(-.85)), .4), O.burghi()

    def wave(x0, y0, dx, sp, ph, up):
        def path(s, lt):
            k = lt * sp - s * 2.9
            return (x0 + dx * k, y0 + .30 * math.sin(k * 3.2 + ph), pz(x0 + dx * k) + .10 + up * max(0, math.sin(k * 2.3 + ph)) ** 2)
        return path
    p1, p2 = wave(-2.6, 1.15, 1.45, .95, 0, .75), wave(3.6, .55, -1.0, .75, 2., .55)

    def coil(s, lt):
        a = 4.4 + s * 13 + .5 * math.sin(lt * 1.3)
        zz = 1.26 - s * .90
        r = .30 + .05 * math.sin(s * 9)
        return (-.85 + r * 1.05 * math.cos(a), -.20 + r * math.sin(a), pz(-.85) + zz + .03 * math.sin(lt * 2 + s * 8))

    def anim(t, lt, u):
        flick(f, t)
        A[0](lambda s: p1(s, lt + .8), t)
        A[1](lambda s: p2(s, lt + .8), t + 1)
        A[2](lambda s: coil(s, lt), t + 2)
        k = ease(seg(lt, .1, .4))
        hands(z, HANG, ((lerp(.36, .60, k), -.30, lerp(1.05, 1.30, k), .1, .8), (lerp(-.36, -.60, k), -.30, lerp(1.05, 1.24, k), .1, .8)), k)
        K.face(z, brows=.9, lids=.0, jaw=T.amp(t, "Z"), yaw=.35 * math.sin(lt * 1.4), blink=lt - 1.4)
        S3.wear(z)
        place(b, 1.55, -.30, pz(1.55) + .12 * abs(math.sin(lt * 9)), -.4 + .5 * math.sin(lt * 5))
        C.act(t, 0, look=(-.3, -.6), wide=1, brow=-1, tilt=.12 * math.sin(lt * 9), arms=(2.3, 2.3), blink=9)
        cam((lerp(-1.6, .7, ease(u)), lerp(-4.0, -4.9, u), lerp(2.0, 1.5, u)), (.25, .1, lerp(1.10, 1.16, u)), 26, roll=lerp(.07, -.05, u))
        return {}
    return anim


def s_sleep(S, T):
    """The writer, an hour before dawn: cheek on the page, quill still going. Somebody has brought a blanket, and somebody else is using his hair as a nest."""
    K.world((.040, .035, .085), 1.1)
    K.light("AREA", (-3.2, -3.2, 3.0), 95, (1, .66, .34), 1., (0, 0, 1))
    K.light("AREA", (3.2, -2.4, 2.6), 60, (.35, .52, 1), 1.4, (0, 0, 1))
    import wire as W
    W.KIND.update(monk=dict(skin=(.84, .54, .42), cloth=(.26, .13, .06), pants=(.16, .09, .05), hair=(.42, .20, .07), w=1.10, h=1.))
    st = K.pbr("stw", (.30, .27, .30), .95, bump=.8, bscale=4)
    K.prim("cube", "wl", st, None, loc=(0, 2.2, 2), scale=(7, .05, 3), size=2)
    K.prim("cube", "fl", K.pbr("stf", (.20, .16, .16), .8, bump=.5, bscale=5), None, loc=(0, 0, -.05), scale=(7, 5, .05), size=2)
    V.lathe("wn", [(.52, 0), (.55, .06), (.46, .08)], K.pbr("wfr2", (.50, .44, .40), .8), None, n=60).rotation_euler = (PI / 2, 0, 0)
    bpy.data.objects[[o.name for o in bpy.data.objects if o.name.startswith("wn")][-1]].location = (1.7, 2.15, 2.0)
    K.prim("cylinder", "wg", K.pbr("wng", (.02, .05, .16), .2, emit=(.03, .08, .26), es=.8), None, loc=(1.7, 2.14, 2.0), rot=(PI / 2, 0, 0), radius=.50, depth=.02, vertices=60)
    K.prim("uv_sphere", "wm", K.pbr("moo", (1, .94, .78), .9, emit=(1, .90, .70), es=1.4), None, loc=(1.82, 2.10, 2.12), scale=(.14, .02, .14))
    wd = K.pbr("bnc", (.42, .17, .06), .45, bump=.35, bscale=7, coat=.3)
    K.prim("cube", "ds", wd, None, loc=(.45, -.10, .70), scale=(.95, .42, .045), bevel=.02, size=2)
    for x in (-.38, 1.28):
        K.prim("cube", "ds", wd, None, loc=(x, -.10, .33), scale=(.06, .34, .33), bevel=.02, size=2)
    F = O.person("monk", (.55, .42, .06), 0, 1.)
    pg = K.pbr("prc", (.93, .80, .56), .85, bump=.18, bscale=5, sss=.12)
    K.prim("cube", "pg", pg, None, loc=(.45, -.18, .755), rot=(0, 0, .08), scale=(.36, .24, .008), size=2)
    for j in range(4):
        K.tube("ik", [(.18 + .026 * i, -.05 - .085 * j + .012 * (1 if i % 2 else -1), .768) for i in range(18 - 3 * (j == 3))], .004, K.pbr("ink", (.05, .022, .012), .5))
    fl = V.candle((1.18, -.12, .745), .22)
    QL = K.empty("ql", (0, 0, 0))
    K.mesh("q", [(0, 0, 0), (.05, 0, .16), (.075, 0, .34), (.02, 0, .52), (-.035, 0, .36), (-.02, 0, .16)], [(0, 1, 2, 3, 4, 5)], K.pbr("qll", (.96, .95, .92), .7), QL, smooth=False).modifiers.new("t", "SOLIDIFY").thickness = .008
    sn = serpent((.06, .55, .42), (.70, .90, .30), 2, .050, 46)
    BL = K.pbr("blk", (.80, .20, .10), .95, bump=.6, bscale=30, sss=.1)
    n, m = 40, 20
    BK = K.mesh("bl", [(0, 0, 0)] * ((n + 1) * (m + 1)), [(j * (n + 1) + i, j * (n + 1) + i + 1, (j + 1) * (n + 1) + i + 1, (j + 1) * (n + 1) + i) for j in range(m) for i in range(n)], BL)
    BK.modifiers.new("t", "SOLIDIFY").thickness = .02
    b = O.burghi()
    zz = K.pbr("bbs", (.80, .95, 1), .03, coat=1., alpha=.3)
    BB = K.prim("uv_sphere", "bb", zz, None, segments=50, ring_count=30)

    def anim(t, lt, u):
        br = math.sin(lt * 2.4)
        F.pose(t, look=(0, -.4), wide=0, brow=.2, nod=.42 + .02 * br, tilt=.30, lean=.16, a=(.40, -.50, .78), b=(-.36, -.54, .76), blink=.09)
        bpy.context.view_layer.update()
        hp = F.H.matrix_world.translation
        QL.location, QL.rotation_euler = (.17, -.16, .775), (.2, .45 + .08 * math.sin(lt * 9), 0)
        sn(lambda s: (hp.x + .02 + (.15 - .05 * s) * math.cos(4.6 - s * 15), hp.y - .03 + (.14 - .05 * s) * math.sin(4.6 - s * 15), hp.z + .50 - .06 * s + .01 * br), t * .3)
        for j in range(m + 1):
            for i in range(n + 1):
                a = lerp(-.45 * PI, 1.45 * PI, i / n)
                r = lerp(.24, .46, j / m)
                BK.data.vertices[j * (n + 1) + i].co = (.55 + r * math.cos(a), .46 + r * .85 * math.sin(a), lerp(1.02, .42, j / m) + .012 * br + .012 * math.sin(i * 1.3))
        BK.data.update()
        g = (lt * .55) % 1
        BB.scale = (.02 + .07 * math.sin(PI * g),) * 3
        BB.location = (hp.x + .08, hp.y - .30, hp.z + .16)
        k = ease(seg(lt, .1, .6))
        place(b, -.78, -.35, 0, lerp(.75, .20, ease(seg(lt, .5, 1.))))
        C.act(t, T.amp(t, "B"), look=(lerp(.7, 0, ease(seg(lt, .5, 1.))), -.1), wide=.15, brow=.2, tilt=.12, nod=.05 * math.sin(lt * 3), arms=(1.55, 1.0), blink=lt - 1.)
        cam((lerp(1.2, -.4, ease(u)), lerp(-3.4, -3.2, u), lerp(1.75, 1.35, u)), (.12, 0, lerp(1.08, 1.12, u)), 27, roll=lerp(-.07, .05, u))
        return {}
    return anim
