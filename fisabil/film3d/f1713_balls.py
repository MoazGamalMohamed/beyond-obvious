"""FILM 17, scene 13: the lazy balls.

Lines: 0 B we write in the file: rust; and we close the case! | 1 Z that is what everybody did; then a man came and asked: which rust? | 2 B are there kinds of rust? | 3 Z many; they looked for the crystals of rust and did not find them as they expected | 4 B the evidence is lost! |
5 Z so he looked with a much stronger microscope, and saw balls with a lot of iron in them | 6 B and what is the size of these balls? | 7 Z our red blood cells are a hundred times bigger than they are! | 8 B and why did nobody see them before? |
9 Z because they are not crystals; and their machines looked for crystals only | 10 B you mean... they were in front of them all the time! | 11 Z yes; who looks for one thing only does not see anything else
"""
import math
import random

try:
    import bpy
    import cast as C
    import clinic as M
    import club as Q
    import hotel as H_
    import kit as K
    import lake as L
    import nerves as W
    import numpy as np
    import radio as D
    import rain as R
    import space3 as S3
    import villa as V
    from club import bu, zi
    from mathutils import Matrix, Vector
    from m001_knock import HANG, cam, hands, live
    seg, ease, lerp = K.seg, K.ease, K.lerp
except ImportError:            # finish.py reads this file outside Blender
    pass
PI = math.pi
SOURCES = [(1, 1, "Johns Hopkins 2023"), (3, 3, "Johns Hopkins 2023"), (5, 5, "Johns Hopkins 2023"), (7, 7, "Johns Hopkins 2023"), (9, 9, "Johns Hopkins 2023")]


def shots(T):
    w, e = T.w, T.we
    return [dict(t0=0, f=live(s_stamp)), dict(t0=w(1) - .3, f=live(s_hall)), dict(t0=w(2) - .3, f=live(s_kinds)), dict(t0=w(3) - .3, f=live(s_sieve)), dict(t0=w(4) - .3, f=live(s_lost)), dict(t0=w(5) - .3, f=live(s_organ)), dict(t0=w(5) + .52 * (e(5) - w(5)), f=live(s_balls)),
            dict(t0=w(6) - .3, f=live(s_measure)), dict(t0=w(7) - .3, f=live(s_cell)), dict(t0=w(8) - .3, f=live(s_yawn)), dict(t0=w(9) - .3, f=live(s_gate)), dict(t0=w(10) - .3, f=live(s_front)), dict(t0=w(11) - .3, f=live(s_tube))]


def hall(k=1.):
    """A round hall of glass shelves: hundreds of small glasses with red, amber and green water, lit from behind; a floor like dark water. Returns nothing."""
    K.world((.030, .034, .020), 1)
    K.terrain("fl", R.mat("hfl", (.030, .085, .055), .10, coat=1.), (16, 16), 20, lambda x, y: 0, None)
    gl = [K.pbr("hg%d" % i, c, .06, coat=1., emit=c, es=.55) for i, c in enumerate(((.42, .025, .006), (.62, .22, .015), (.10, .36, .16), (.52, .38, .08)))]
    base = [V.lathe("gb", [(0, 0), (.055, 0), (.075, .17), (.030, .21), (.030, .25), (0, .25)], m, None, n=20) for m in gl]
    for b_ in base:
        b_.location = (0, -80, 0)
    q = random.Random(4)
    for r in range(9):
        zz = .35 + .46 * r
        K.tube("sh", [(4.6 * math.sin(a), 1.6 + 4.6 * math.cos(a), zz) for a in np.linspace(-2.0, 2.0, 40)], .035, M.BRASS())
        for i in range(56):
            a = -1.95 + 3.9 * i / 55 + q.uniform(-.01, .01)
            o = bpy.data.objects.new("gb", base[(i * 3 + r * 5 + int(q.random() * 2)) % 4].data)
            K.link(o)
            o.location, o.scale = (4.5 * math.sin(a), 1.6 + 4.5 * math.cos(a), zz + .03), (1, 1, q.uniform(.8, 1.35))
    for i in range(12):
        a = -1.9 + 3.8 * i / 11
        K.tube("sh", [(4.75 * math.sin(a), 1.6 + 4.75 * math.cos(a), 0), (4.75 * math.sin(a), 1.6 + 4.75 * math.cos(a), 4.6)], .045, M.WOOD())
    K.light("AREA", (0, 1.2, 4.6), 330 * k, (1, .80, .46), 3, (0, 1.4, 0)).visible_glossy = False
    K.light("AREA", (-2.6, -2.6, 2.6), 170 * k, (1, .74, .40), 1.3, (0, 1., 1.)).visible_glossy = False
    K.light("AREA", (2.8, -2.2, 2.0), 85 * k, (.42, 1, .68), 1.4, (0, 1., 1.)).visible_glossy = False


class Ball:
    """A lazy iron ball: golden brown, soft and rough, small sleepy eyes, short arms. act(t, lids, yawn)."""

    def __init__(self, loc=(0, 0, 0), r=.2, face=True, par=None, i=0):
        E = self.E = K.empty("bl", loc, par)
        E.scale = (r,) * 3
        self.i = i
        m = R.mat("feb", (.50, .165, .015), .55, bump=.9, bscale=7, col2=(.36, .085, .010), cscale=1.6, coat=.4)
        self.B = K.prim("ico_sphere", "bl", m, E, radius=1, subdivisions=5)
        self.L = []
        if face:
            for s in (-1, 1):
                K.prim("uv_sphere", "bl", M.CREAM(), E, loc=(s * .32, -.86, .22), scale=(.25, .17, .27), segments=30, ring_count=18)
                K.prim("uv_sphere", "bl", M.BLACK(), E, loc=(s * .30, -1.01, .16), scale=(.10, .05, .115), segments=22, ring_count=14)
                self.L.append(K.prim("uv_sphere", "bl", m, E, loc=(s * .32, -.87, .30), scale=(.28, .20, .24), segments=30, ring_count=18))
            self.M = K.prim("uv_sphere", "bl", M.BLACK(), E, loc=(0, -.985, -.22), scale=(.12, .04, .04), segments=24, ring_count=14)

    def act(self, t, lids=.6, yawn=0.):
        s = math.sin(t * 1.6 + self.i * 1.3)
        self.B.scale = (1 + .025 * s, 1 + .025 * s, 1 - .03 * s)
        for o in self.L:
            o.location.z = .22 + .24 - .22 * max(lids, yawn)
        if self.L:
            self.M.scale = (.12 + .04 * yawn, .04, .035 + .20 * yawn)


def crystal(par, r, i, m=None):
    """One sharp six sided crystal."""
    q = random.Random(i)
    m = m or K.pbr("cry%d" % (i % 3), ((.60, .25, .02), (.42, .05, .012), (.70, .46, .08))[i % 3], .05, coat=1., alpha=.90, emit=((.6, .25, .02), (.42, .05, .012), (.7, .46, .08))[i % 3], es=.12)
    e = K.empty("cr", (0, 0, 0), par)
    h = r * q.uniform(1.6, 2.4)
    o = K.prim("cylinder", "cr", m, e, radius=r, depth=h, vertices=6)
    for p in o.data.polygons:
        p.use_smooth = False
    for s in (-1, 1):
        c = K.prim("cone", "cr", m, e, loc=(0, 0, s * (h / 2 + r * .45)), rot=(0 if s > 0 else PI, 0, 0), radius1=r, radius2=.0, depth=r * .9, vertices=6)
        for p in c.data.polygons:
            p.use_smooth = False
    return e


def hexring(par, r, w, m, plane="xy", at=(0, 0, 0)):
    """A frame with six straight sides and real corners."""
    q = [(r * math.cos(PI / 3 * i), r * math.sin(PI / 3 * i)) for i in range(7)]
    P = [Vector(at) + Vector({"xy": (a, b_, 0), "xz": (a, 0, b_), "yz": (0, a, b_)}[plane]) for a, b_ in q]
    for a, b_ in zip(P, P[1:]):
        K.tube("hr", [a, b_], w, m, par)
        K.prim("uv_sphere", "hr", m, par, loc=a, radius=w, segments=14, ring_count=10)


def s_stamp(S, T):
    """We write in the file: rust. And we close the case! Burghi with a stamp as big as he is jumps up and stamps a fat folder; dust, red ink splashes; the string ties itself in a bow; he wipes his claws."""
    tk = M.tent()
    K.prim("cube", "ds", M.WOOD(), None, loc=(0, .35, .60), scale=(1.0, .50, .05), size=2, bevel=.02)
    for x in (-.85, .85):
        K.prim("cube", "ds", M.WOOD(), None, loc=(x, .35, .28), scale=(.07, .42, .28), size=2, bevel=.02)
    FO = K.empty("fo", (.10, .22, .65))
    K.prim("cube", "fo", M.CREAM(), FO, loc=(0, 0, .055), scale=(.33, .25, .05), size=2, bevel=.008)
    for zz in (.004, .113):
        K.prim("cube", "fo", R.mat("fol", (.44, .24, .05), .85), FO, loc=(0, 0, zz), scale=(.36, .275, .007), size=2, bevel=.004)
    IK = K.prim("cylinder", "ik", M.REDB(), FO, loc=(0, 0, .122), radius=.17, depth=.003, vertices=60)
    I2 = K.prim("cylinder", "ik", R.mat("fol", (.44, .24, .05), .85), FO, loc=(0, 0, .1235), radius=.145, depth=.003, vertices=60)
    I3 = K.prim("uv_sphere", "ik", M.REDB(), FO, loc=(0, .01, .124), scale=(.055, .07, .003), segments=36, ring_count=12)
    ST = K.empty("st", (0, 0, 0))
    V.lathe("st", [(.20, 0), (.20, .06), (.10, .10), (.045, .20), (.05, .42), (.11, .50), (.10, .60), (0, .64)], M.WOOD(), ST, n=60)
    K.prim("cylinder", "st", M.REDB(), ST, loc=(0, 0, -.012), radius=.18, depth=.03, vertices=60)
    b = M.burghi()
    SP = W.Dots(150, (.42, .055, .012), .3, "sp")
    A = np.random.default_rng(3).random((150, 4))

    def anim(t, lt, u):
        tk(t)
        f = seg(u, .50, .58) ** 2
        up = ease(seg(u, .18, .46))
        bk = ease(seg(u, .66, .80))
        zz = lerp(.0, .50, up) * (1 - f)
        s = math.sin(lt * 4)
        bu(T, t, lt, b, -.05, .95, .0, z=.10 + zz, look=(.1, -.6 * (1 - bk) + .1 * bk), wide=.7, brow=.9, nod=.14 * (1 - bk), tilt=.06 * s, arms=(lerp(1.9, 1.35, f) - .2 * bk, lerp(1.9, 1.35, f) - .2 * bk), blink=lt - 1.0)
        z1 = .65 + .14
        ST.location = (lerp(.10, .62, bk), .22 + .10 * bk, lerp(z1 + .10 + .85 * up, z1, f) + .35 * math.sin(PI * bk) - .13 * bk)
        ST.rotation_euler = (0, .10 * s * (1 - f), 0)
        for o in (IK, I2, I3):
            o.hide_render = f < 1
        q = np.clip((u - .58) * 3.2 * (.6 + .7 * A[:, 0]), 0, 1)
        an = 2 * PI * A[:, 1]
        SP.set(np.column_stack([.10 + (.2 + .9 * q * A[:, 2]) * np.cos(an), .22 + (.2 + .7 * q * A[:, 2]) * np.sin(an), .78 + 1.4 * q * (.7 - q) * A[:, 3]]), .020 * A[:, 3] * (q > 0) * (1 - q) + 1e-5)
        sh = .03 * math.sin(lt * 60) * math.exp(-max(0, u - .58) * 40) * (u > .58)
        cam((lerp(-1.1, .55, ease(u)), lerp(-2.1, -1.7, u), lerp(1.7, 1.45, u) + sh), (.08, .5, 1.0), 25, roll=lerp(-.07, .06, u))
        return {}
    return anim


def s_hall(S, T):
    """That is what everybody did. Then a man came and asked: which rust? A round hall with hundreds of small glasses of red, amber and green water; between them, small, a man in a green jumper with a lamp takes one red glass from the shelf, holds it against the light and turns it."""
    hall()
    P = M.Parka((0, 0, 0), 0, (.05, .24, .13))
    GL = K.empty("gl", (0, 0, 0))
    V.lathe("gl", [(0, 0), (.055, 0), (.075, .17), (.030, .21), (.030, .25), (0, .25)], K.pbr("hgx", (.50, .025, .006), .05, coat=1., emit=(.9, .05, .01), es=.35), GL, n=40)
    l = K.light("POINT", (0, 0, 0), 14, (1, .32, .10), .06)
    b = M.burghi()

    def anim(t, lt, u):
        k = ease(seg(u, .12, .45))
        g = ease(seg(u, .50, .68))
        y = lerp(3.6, 1.6, k)
        P.E.location = (lerp(1.8, .15, k), y, 0)
        P.E.rotation_euler.z = lerp(-.75, .10, ease(seg(u, .40, .55)))
        P.walk(lt * 5.5, 1 - ease(seg(u, .38, .48)))
        P.arm(1, (.22, lerp(-.28, -.44, g), lerp(1.0, 1.52, g)))
        P.arm(-1, (-.28, -.18, .85))
        P.H.rotation_euler = (-.12 * g, .12 * math.sin(lt * 1.4) * g, .10)
        bpy.context.view_layer.update()
        GL.location = P.E.matrix_world @ Vector((.22, lerp(-.30, -.47, g), lerp(1.0, 1.52, g)))
        GL.rotation_euler = (0, .25 * math.sin(lt * 2), lt)
        l.location = GL.location + Vector((0, -.14, .12))
        bu(T, t, lt, b, -1.35, 1.2, 1.0, look=(.7, .3), wide=.6, brow=-.4, tilt=.06 * math.sin(lt * 2.4), arms=(1.0, 1.0), blink=lt - 1.9)
        cam((lerp(-1.8, 1.3, ease(u)), lerp(-3.1, -1.6, ease(u)), lerp(3.0, 1.3, ease(u))), (0, 1.7, lerp(1.7, 1.42, u)), 22, roll=lerp(-.08, .05, u))
        return {}
    return anim


def s_kinds(S, T):
    """Are there kinds of rust? A long velvet table like at a jeweller's: a rusty nail, key, horse shoe, bolt, can, chain, each on a cushion of its own in another red, orange, brown, yellow; Burghi goes along it with a monocle; at the end lies his own rust crumb under a glass dome."""
    hall(1.1)
    K.prim("cube", "tb", R.mat("vlv", (.035, .20, .085), .8, bump=.3, bscale=70), None, loc=(0, .3, .40), scale=(1.9, .36, .40), size=2, bevel=.04)
    cols = ((.42, .085, .012), (.60, .22, .015), (.25, .07, .018), (.62, .38, .04), (.34, .045, .010), (.50, .15, .03))
    for i, c in enumerate(cols):
        x = -1.55 + .56 * i
        E = K.empty("cu", (x, .20, .82))
        K.prim("cube", "cu", M.CREAM(), E, scale=(.19, .16, .05), size=2, bevel=.045)
        m = R.mat("ru%d" % i, c, 1., bump=1.2, bscale=22, col2=tuple(min(1, 1.5 * q) for q in c), cscale=6)
        z = .075
        if i == 0:
            K.tube("ob", [(-.13, 0, z), (.13, .02, z)], .018, m, E)
            K.prim("cylinder", "ob", m, E, loc=(-.135, 0, z), rot=(0, PI / 2, 0), radius=.040, depth=.018, vertices=26)
        elif i == 1:
            K.prim("torus", "ob", m, E, loc=(-.08, 0, z), major_radius=.050, minor_radius=.016, major_segments=36)
            K.tube("ob", [(-.03, 0, z), (.14, 0, z)], .016, m, E)
            for q in (.09, .13):
                K.tube("ob", [(q, 0, z), (q, -.05, z)], .013, m, E)
        elif i == 2:
            K.tube("ob", [(.09 * math.cos(a), .10 * math.sin(a), z) for a in np.linspace(-.9, PI + .9, 14)], .024, m, E)
        elif i == 3:
            K.prim("cylinder", "ob", m, E, loc=(0, 0, z + .03), radius=.045, depth=.12, vertices=30)
            K.prim("cylinder", "ob", m, E, loc=(0, 0, z + .09), radius=.080, depth=.045, vertices=6)
        elif i == 4:
            K.prim("cylinder", "ob", m, E, loc=(0, 0, z + .07), radius=.070, depth=.17, vertices=40, bevel=.006)
        else:
            for j in range(5):
                K.prim("torus", "ob", m, E, loc=(-.12 + .06 * j, 0, z), rot=(PI / 2 * (j % 2), 0, 0), scale=(1.35, 1, 1), major_radius=.034, minor_radius=.011, major_segments=26)
    CR = M.chunk(None, .055, 7, R.mat("rus", (.34, .075, .012), 1., bump=1., bscale=26, col2=(.50, .16, .02), cscale=6), .8, 3)
    CR.location = (1.62, .2, .88)
    V.lathe("do", [(.13, 0), (.13, .16), (.10, .24), (0, .28)], K.pbr("dog", (.85, 1, .82), .02, coat=1., alpha=.16), None, n=50).location = (1.62, .2, .82)
    b = M.burghi()
    MO = K.empty("mo", (0, 0, 0))
    K.prim("torus", "mo", M.BRASS(), MO, rot=(PI / 2, 0, 0), major_radius=.125, minor_radius=.014, major_segments=60)
    K.prim("uv_sphere", "mo", K.pbr("mog", (.85, 1, .82), .02, coat=1., alpha=.2), MO, scale=(.12, .02, .12), segments=40, ring_count=20)

    def anim(t, lt, u):
        x = lerp(-1.35, 1.25, ease(seg(u, .02, .95)))
        s = math.sin(lt * 3)
        bu(T, t, lt, b, x, 1.02, 0, look=(.5, -.75), wide=.5, brow=-.2, nod=.22, tilt=.08 * s, arms=(1.3, 1.1), blink=lt - 1.1)
        bpy.context.view_layer.update()
        MO.matrix_world = bpy.data.objects["b_head"].matrix_world @ Matrix.Translation((.115, -.33, .27))
        cam((x + lerp(-.6, .25, u), lerp(-1.4, -1.15, u), lerp(1.55, 1.35, u)), (x + .12, .55, 1.02), 25, roll=lerp(-.06, .06, u))
        return {}
    return anim


def s_sieve(S, T):
    """Many. They looked for the crystals of rust and did not find them as they expected. Ziad pours red sand on a big sieve and shakes it; below the sieve a show case waits with six empty places in the shape of crystals and small name plates; only one tiny crystal falls in, plink."""
    hall()
    z = M.ziad((-.35, 1.05, 0), .10)
    SV = K.empty("sv", (0, 0, 0))
    K.prim("torus", "sv", M.WOOD(), SV, major_radius=.40, minor_radius=.035, major_segments=80)
    K.prim("cylinder", "sv", M.WOOD(), SV, loc=(0, 0, 0), radius=.41, depth=.10, vertices=80).hide_render = True
    ms = M.BRASS()
    for i in range(17):
        x = -.36 + .045 * i
        h = math.sqrt(max(0, .39 ** 2 - x * x))
        K.tube("sv", [(x, -h, -.02), (x, h, -.02)], .0045, ms, SV)
        K.tube("sv", [(-h, x, -.02), (h, x, -.02)], .0045, ms, SV)
    HP = M.chunk(SV, .26, 4, R.mat("rsn", (.42, .055, .012), 1., bump=1., bscale=40), .35, 4)
    HP.location = (0, 0, .02)
    K.prim("cube", "ca", M.WOOD(), None, loc=(.05, .15, .30), scale=(.95, .34, .30), size=2, bevel=.03)
    dk = K.pbr("dkh", (.010, .03, .018), .9)
    HX = []
    for i in range(6):
        x = -.70 + .30 * i
        o = K.prim("cylinder", "hx", dk, None, loc=(x, .12, .602), radius=.105, depth=.006, vertices=6)
        hexring(None, .115, .011, M.BRASS(), "xy", (x, .12, .606))
        K.prim("cube", "hx", M.CREAM(), None, loc=(x, -.10, .605), scale=(.07, .03, .004), size=2)
    CR = crystal(None, .030, 1)
    SD = W.Dots(420, (.44, .06, .012), .2, "sd")
    A = np.random.default_rng(3).random((420, 4))

    def anim(t, lt, u):
        s = math.sin(lt * 15) * (u < .82)
        P = Vector((-.05 + .07 * s, .28, 1.22))
        SV.location, SV.rotation_euler = P, (0, .07 * s, 0)
        q = z.matrix_world.inverted()
        h1, h2 = q @ (P + Vector((.38, .10, 0))), q @ (P + Vector((-.38, .10, 0)))
        zi(T, t, z, (h1.x, h1.y, h1.z, -1.0, .4), (h2.x, h2.y, h2.z, -1.0, .4), 1., brows=.3, pitch=.26, lean=.08, blink=lt - 2.0)
        HP.scale = (1 - .75 * u, 1 - .75 * u, 1 - .85 * u)
        f = (lt * 1.5 + A[:, 0]) % 1
        an = 2 * PI * A[:, 1]
        r = .33 * np.sqrt(A[:, 2])
        SD.set(np.column_stack([P.x + r * np.cos(an) * (1 + .3 * f), .28 + r * np.sin(an) * (1 - .3 * f) - .06 * f, 1.19 - .57 * f ** 2]), (.004 + .006 * A[:, 3]) * (u < .80))
        c = seg(u, .80, .90)
        CR.location = (-.10, .12, lerp(1.18, .64, c * c) + .10 * math.sin(PI * seg(u, .90, .95)))
        CR.scale = (float(u > .79) + 1e-4,) * 3
        CR.rotation_euler = (1.4, 6 * c, .4)
        cam((lerp(1.1, -.45, ease(u)), lerp(-1.9, -1.35, u), lerp(1.75, 1.35, u)), (-.02, .4, lerp(1.10, .88, u)), 25, roll=lerp(.06, -.05, u))
        return {}
    return anim


def s_lost(S, T):
    """The evidence is lost! Burghi on hands and wheel crawls through the hall with a lens, a line of his own red prints behind him; he turns the empty show case upside down: a moth flies out."""
    hall()
    b = M.burghi()
    BX = K.empty("bx", (0, 0, 0))
    K.prim("cube", "bx", M.WOOD(), BX, scale=(.42, .20, .12), size=2, bevel=.02)
    for i in range(3):
        K.prim("cylinder", "bx", K.pbr("dkh", (.010, .03, .018), .9), BX, loc=(-.26 + .26 * i, 0, .122), radius=.09, depth=.006, vertices=6)
    ML = K.empty("ml", (0, 0, 0))
    K.prim("uv_sphere", "ml", R.mat("mol", (.62, .44, .16), .9, bump=.6, bscale=30), ML, scale=(.025, .05, .025), segments=22, ring_count=14)
    MW = []
    for s in (-1, 1):
        e = K.empty("mw", (s * .015, 0, .01), ML)
        K.mesh("mw", [(0, .05, 0), (s * .15, .08, 0), (s * .13, -.06, 0), (0, -.03, 0)], [(0, 1, 2, 3)], R.mat("mow", (.78, .56, .22), .7, sss=.2), e, smooth=False)
        MW.append((e, s))
    for i in range(9):
        o = K.prim("uv_sphere", "ft", M.REDB(), None, loc=(-2.4 + .28 * i, 1.5 - .10 * i + .07 * (-1) ** i, .006), scale=(.035, .06, .004), segments=20, ring_count=10)
        o.rotation_euler.z = -1.2

    def anim(t, lt, u):
        s = math.sin(lt * 9)
        k = ease(seg(u, .30, .48))
        bu(T, t, lt, b, .0, .75, .10, look=(.3 * s * k, -.5 + .9 * (u > .7)), wide=1.1, brow=-.9, nod=.12, tilt=.06 * s, arms=(1.75, 1.75), blink=lt - 1.0)
        for sd in (-1, 1):
            bpy.data.objects["b_arm.%d" % sd].rotation_euler.y = -sd * .15
        bpy.context.view_layer.update()
        h = (bpy.data.objects["b_hand.1"].matrix_world.translation + bpy.data.objects["b_hand.-1"].matrix_world.translation) / 2
        BX.location, BX.rotation_euler = h + Vector((0, -.12, .02 + .03 * s * k)), (lerp(.5, PI + .25, k), .05 * s, 0)
        f = seg(u, .50, 1)
        ML.location = h + Vector((.05 + .55 * math.sin(f * 7) * f, -.2 - .3 * f, -.15 + 1.1 * f))
        ML.rotation_euler = (.5, 0, f * 7)
        ML.scale = (float(f > 0) + 1e-3,) * 3
        for e, sd in MW:
            e.rotation_euler.y = -sd * (.4 + .9 * math.sin(lt * 30))
        cam((lerp(-1.1, .7, ease(u)), lerp(-1.9, -1.6, u), lerp(.75, 1.35, u)), (.02, .7, 1.02), 24, roll=lerp(-.10, .08, u))
        return {}
    return anim


def s_organ(S, T):
    """So he looked with a much stronger microscope. An electron microscope like a church organ: brass pipes up to the ceiling, three rows of keys, in the middle a steel column with rings; Ziad in tails plays; green light runs down the column from ring to ring; the hall trembles."""
    hall(.8)
    E = K.empty("or", (0, 2.6, 0))
    K.prim("cube", "or", M.WOOD(), E, loc=(0, 0, .60), scale=(1.55, .42, .60), size=2, bevel=.04)
    PI_ = []
    for i in range(17):
        x = -1.45 + .181 * i
        if abs(x) < .32:
            continue
        h = 1.3 + 1.7 * (abs(x) / 1.5) ** .8
        V.lathe("pi", [(.0, 0), (.030, .02), (.075, .30), (.075, h), (.062, h), (.062, h - .1), (0, h - .1)], M.BRASS() if i % 2 else M.STEEL(), E, n=30).location = (x, .10, 1.18)
        K.prim("cube", "pi", M.BLACK(), E, loc=(x, .025, 1.55), scale=(.035, .008, .02), size=2)
        PI_.append((x, h))
    for r in range(3):
        K.prim("cube", "ky", M.CREAM(), E, loc=(0, -.52 - .10 * (2 - r), 1.02 + .075 * r), scale=(.60, .075, .018), size=2, bevel=.005)
        for i in range(21):
            K.prim("cube", "ky", M.BLACK(), E, loc=(-.56 + .056 * i, -.505 - .10 * (2 - r), 1.043 + .075 * r), scale=(.012, .045, .010), size=2)
    CO = V.lathe("co", [(.16, 1.15), (.16, 1.5), (.24, 1.55), (.24, 1.75), (.15, 1.8), (.15, 2.2), (.24, 2.25), (.24, 2.45), (.15, 2.5), (.15, 2.9), (.20, 2.95), (.12, 3.4), (.05, 3.5), (0, 3.5)], M.STEEL(), E, n=60)
    gm = [K.pbr("rg%d" % i, (.10, .6, .10), .3, emit=(.25, 1, .12), es=.1) for i in range(5)]
    for i in range(5):
        K.prim("torus", "co", gm[i], E, loc=(0, 0, 3.05 - .42 * i), major_radius=(.21, .17, .26, .17, .26)[i], minor_radius=.022, major_segments=60)
    l = K.light("POINT", (0, 2.1, 2.), 10, (.35, 1, .30), .1)
    z = M.ziad((0, 1.25, .10), PI)
    b = M.burghi()
    NO = W.Dots(140, (.45, 1, .20), 2.2, "no")
    A = np.random.default_rng(3).random((140, 4))

    def anim(t, lt, u):
        p = lt * 2.4
        for i, m in enumerate(gm):
            k = math.exp(-(((p - i * .35) % 1.75) / .22) ** 2)
            m.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"].default_value = .15 + 2.4 * k
        l.location = (0, 2.05, 3.05 - 1.7 * ((p / 1.75) % 1))
        l.data.energy = 26
        s, c = math.sin(lt * 5), math.cos(lt * 3.7)
        z.location.z = .0
        zi(T, t, z, (.22 + .14 * c, -.62, 1.16 + .05 * s, -1.5, .3), (-.22 + .14 * c, -.62, 1.16 - .05 * s, -1.5, .3), 1., brows=.5, lean=.08 + .05 * s, yaw=.3 * c, tilt=.08 * s, blink=9)
        bu(T, t, lt, b, 1.15, 1.35, .9 + 1.4, look=(.3, .8), wide=.9, brow=-.3, nod=-.12, tilt=.10 * s, arms=(1.6, 1.6), blink=lt - 1.4)
        f = (lt * .5 + A[:, 0]) % 1
        P = np.array([PI_[int(a * len(PI_))] for a in A[:, 1]])
        NO.set(np.column_stack([P[:, 0] + .08 * np.sin(f * 9 + A[:, 2] * 9), 2.6 + .1 + .1 * A[:, 3], 1.18 + P[:, 1] + 1.1 * f]), .012 * (1 - f))
        cam((lerp(-1.9, 1.2, ease(u)), lerp(-1.6, -1.1, u), lerp(.8, 2.2, u)), (0, 2.3, lerp(1.7, 1.75, u)), 21, roll=lerp(-.08, .07, u))
        return {}
    return anim


def space(k=1.):
    """The tiny world under the electron microscope: grey green, soft hills like velvet."""
    K.world((.045, .055, .032), 1)
    H_.gradient((0, 16, -6), (56, 24), [(0, (.02, .05, .03)), (.4, (.06, .20, .11)), (.7, (.26, .26, .08)), (1, (.04, .12, .07))], .9)
    K.terrain("fl", R.mat("vel", (.045, .15, .085), .75, bump=.5, bscale=5, col2=(.07, .20, .09), cscale=1.5, sss=.1), (22, 22), 140, lambda x, y: .35 * K.fbm(x * .45, y * .45, 3, 4) + .03 * max(0, y) ** 1.2, None).location = (0, 6, -.1)
    K.light("AREA", (-3, -3.5, 4), 460 * k, (1, .78, .44), 1.6, (0, 1.2, .5)).visible_glossy = False
    K.light("AREA", (3.4, -2, 2.4), 190 * k, (.42, 1, .66), 1.6, (0, 1.2, .5)).visible_glossy = False
    K.light("AREA", (.5, 5, 4), 330 * k, (1, .72, .36), 2, (0, 1.2, .5)).visible_glossy = False


def s_balls(S, T):
    """And saw balls with a lot of iron in them! The lens dives: golden brown balls in heaps, big and small, soft and rough, one with a pillow, one asleep on another; a green beam passes over them: inside each gold points glow: iron."""
    space()
    q = random.Random(9)
    BL = []
    for i in range(24):
        r = q.uniform(.16, .52)
        a, d = q.uniform(0, 6.3), 2.1 * math.sqrt(q.random())
        BL.append((Ball((d * math.cos(a) * 1.3, 1.7 + d * math.sin(a), r * .85 + (.35 if i % 4 == 0 else 0)), r, i % 2 == 0 or r > .3, None, i), r))
    BM = K.prim("cube", "bm", K.pbr("bmg", (.2, .9, .2), .5, alpha=.10, emit=(.25, 1, .10), es=.6), None, scale=(.02, 4, 2.2), size=2)
    BM.visible_shadow = False
    l = K.light("AREA", (0, 0, 2), 90, (.40, 1, .25), .4, (0, 1.7, 0))
    FE = W.Dots(24 * 26, (1, .50, .06), 2.6, "fe")
    A = np.random.default_rng(3).normal(size=(24 * 26, 3))
    A /= np.linalg.norm(A, axis=1)[:, None]

    def anim(t, lt, u):
        x = lerp(-3.4, 3.4, seg(u, .15, .95))
        BM.location, l.location = (x, 1.7, 1.2), (x, -.4, 2.2)
        P, S_ = [], []
        for j, (o, r) in enumerate(BL):
            o.act(t, .75, max(0, math.sin(lt * .9 + j * 1.7)) ** 6)
            d = o.E.location.x - x
            g = math.exp(-(d / .55) ** 2) + .25 * (d < 0)
            P.append(np.array(o.E.location) + A[j * 26:(j + 1) * 26] * r * 1.01)
            S_.append(np.full(26, .020 * g * r / .35))
        FE.set(np.concatenate(P), np.concatenate(S_))
        cam((lerp(-1.6, .8, ease(u)), lerp(-2.8, -1.9, u), lerp(2.6, 1.0, ease(u))), (0, 1.5, .5), 24, roll=lerp(-.16, .05, u))
        return {}
    return anim


def s_measure(S, T):
    """And what is the size of these balls? Burghi measures one with a tape as a tailor measures a fat man; the ball is ticklish and giggles; he writes the number on his own arm."""
    space()
    b = M.burghi(cap=True)
    BL = Ball((.42, 1.15, .62), .62, True, None, 1)
    TP = K.mesh("tp", [(0, 0, 0)] * 160, [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(79)], M.YEL(), None)
    TP.modifiers.new("t", "SOLIDIFY").thickness = .008
    TK = K.mesh("tk", [(0, 0, 0)] * 160, [(4 * i, 4 * i + 1, 4 * i + 2, 4 * i + 3) for i in range(40)], M.BLACK(), None, smooth=False)

    def anim(t, lt, u):
        k = ease(seg(u, .05, .55))
        s = math.sin(lt * 13)
        BL.act(t, .25, .35 + .3 * abs(math.sin(lt * 6)))
        BL.E.rotation_euler = (0, .05 * s * k, -.25)
        BL.E.location.z = .62 + .02 * abs(s) * k
        bu(T, t, lt, b, -.72, .95, .85, look=(.7, -.1), wide=.6, brow=.2, tilt=.06 * math.sin(lt * 3), arms=(1.55 + .1 * s, 1.2), blink=lt - 1.0)
        bpy.context.view_layer.update()
        h = bpy.data.objects["b_hand.1"].matrix_world.translation
        c = BL.E.location
        v, w = [], []
        n = 80
        pts = []
        for i in range(n):
            q = i / (n - 1)
            if q < .15:
                a0 = Vector((c.x + .66 * math.cos(PI * 1.12), c.y + .66 * math.sin(PI * 1.12), c.z - .06))
                p = h.lerp(a0, q / .15)
            else:
                a = PI * 1.12 + 2 * PI * k * (q - .15) / .85
                p = Vector((c.x + .66 * math.cos(a), c.y + .66 * math.sin(a), c.z - .06 + .02 * math.sin(a * 3)))
            pts.append(p)
            v += [p + Vector((0, 0, -.045)), p + Vector((0, 0, .045))]
        for i in range(40):
            p, p2 = pts[min(79, i * 2)], pts[min(79, i * 2 + 1)]
            o_ = (p - c)
            o_.z = 0
            o_ = o_.normalized() * .010
            L_ = .045 if i % 5 == 0 else .02
            d = (p2 - p) * .35
            w += [p + o_ + Vector((0, 0, .044)), p + o_ + d + Vector((0, 0, .044)), p + o_ + d + Vector((0, 0, .044 - L_)), p + o_ + Vector((0, 0, .044 - L_))]
        TP.data.vertices.foreach_set("co", np.array(v, np.float32).ravel())
        TP.data.update()
        TK.data.vertices.foreach_set("co", np.array(w, np.float32).ravel())
        TK.data.update()
        cam((lerp(1.3, -.5, ease(u)), lerp(-1.8, -1.4, u), lerp(1.35, 1.1, u)), (-.10, .95, .86), 24, roll=lerp(.07, -.06, u))
        return {}
    return anim


def s_cell(S, T):
    """Our red blood cells are a hundred times bigger than they are! A red blood cell as wide as a stadium, dented in the middle; we fly over its rim, on and on; in the middle of the dent lies one small golden ball in a deck chair, its shadow longer than itself."""
    K.world((.07, .030, .018), 1)
    H_.gradient((0, 60, -26), (200, 90), [(0, (.10, .015, .008)), (.35, (.30, .06, .015)), (.6, (.50, .28, .08)), (1, (.12, .20, .10))], .95)
    pr = [(0, -1.1), (6, -1.0), (12, .9), (16.5, 2.2), (19.4, 1.6), (20.4, -.4), (19.4, -2.8), (15, -4), (0, -4)]
    q_ = []
    for i in range(len(pr) - 1):
        for j in range(8):
            f = j / 8
            p0, p1, p2, p3 = pr[max(0, i - 1)], pr[i], pr[i + 1], pr[min(len(pr) - 1, i + 2)]
            q_.append(tuple(.5 * (2 * b_ + (c - a) * f + (2 * a - 5 * b_ + 4 * c - d) * f * f + (3 * b_ - a - 3 * c + d) * f ** 3) for a, b_, c, d in zip(p0, p1, p2, p3)))
    q_[0] = (0, -1.1)
    q_.append(pr[-1])
    V.lathe("rbc", [(max(0, a), b_) for a, b_ in q_], R.mat("rbc", (.56, .022, .006), .28, coat=.8, sss=.15, bump=.35, bscale=1.2), None, n=220)
    for i in range(8):
        q = random.Random(i)
        a = q.uniform(.3, 2.8)
        o = V.lathe("rb2", [(max(0, x) * .8, y * .8) for x, y in q_], bpy.data.materials["rbc"], None, n=70)
        o.location, o.rotation_euler = (75 * math.cos(a), 75 * math.sin(a), q.uniform(-22, 26)), (q.uniform(-1.4, 1.4), q.uniform(-1.4, 1.4), 0)
    g0 = -1.1
    BL = Ball((0, 0, g0 + .30), .20, True)
    CH = K.empty("ch", (0, 0, g0))
    for s in (-1, 1):
        K.tube("ch", [(s * .22, -.26, .02), (s * .22, .22, .42)], .014, M.WOOD(), CH)
        K.tube("ch", [(s * .22, .20, .0), (s * .22, -.14, .22)], .014, M.WOOD(), CH)
    K.mesh("ch", [(-.21, -.24, .10), (.21, -.24, .10), (.21, -.02, .08), (-.21, -.02, .08), (.21, .20, .40), (-.21, .20, .40)], [(0, 1, 2, 3), (3, 2, 4, 5)], M.YEL(), CH).modifiers.new("t", "SOLIDIFY").thickness = .012
    V.lathe("um", [(.50, .78), (.30, .92), (0, 1.0)], M.CREAM(), CH, n=16).location = (.30, .22, 0)
    K.tube("um", [(.30, .22, 0), (.30, .22, .98)], .012, M.BRASS(), CH)
    K.light("SUN", (0, 0, 30), 3.2, (1, .82, .52), .03, (-9, 12, 0))
    K.light("AREA", (14, -14, 14), 5200, (.45, 1, .70), 8, (0, 0, 0)).visible_glossy = False
    K.light("AREA", (-1.6, -1.8, 1.6), 24, (1, .84, .55), .6, (0, 0, g0 + .3)).visible_glossy = False

    def anim(t, lt, u):
        BL.act(t, .55, max(0, math.sin(lt * 1.3)) ** 5)
        BL.E.location.z = g0 + .30 + .008 * math.sin(lt * 2)
        k = ease(seg(u, .0, .92)) ** .8
        d = 34 * (1 - k) ** 2.1 + 1.5
        a = lerp(.9, .10, k)
        cam((d * math.sin(a), -d * math.cos(a), g0 + .45 + .50 * d ** .92), (0, 0, g0 + .30), lerp(23, 25, k), roll=lerp(-.22, .04, k))
        return {}
    return anim


def s_yawn(S, T):
    """And why did nobody see them before? A ball yawns, very near; behind it goes a row of tiny inspectors with lenses in the shape of six corners, they march straight past it without looking up; one stumbles over its foot, says sorry and marches on."""
    space()
    BL = Ball((-.10, .55, .58), .60, True)
    IN = []
    for i in range(5):
        p = M.Parka((0, 0, 0), PI / 2, ((.05, .24, .13), (.36, .20, .08), (.60, .30, .02), (.05, .30, .28), (.45, .07, .012))[i], .40)
        H = K.empty("hx", (.30, -.42, 1.35), p.E)
        hexring(H, .18, .024, M.BRASS(), "xz")
        K.tube("hx", [(0, 0, -.17), (0, .02, -.36)], .022, M.WOOD(), H)
        p.arm(1, (.30, -.40, 1.0))
        IN.append(p)

    def anim(t, lt, u):
        y = math.sin(PI * seg(u, .12, .62)) ** .7
        BL.act(t, .45 + .5 * y, y)
        BL.E.rotation_euler = (-.16 * y, .05 * math.sin(lt * 2), .10)
        for i, p in enumerate(IN):
            x = lerp(-2.6, 2.4, u) - .62 * i + .9
            st = math.sin(PI * seg(u, .45, .56)) if i == 0 else 0
            p.z0 = .10
            p.E.location = (x, -.42 + .05 * math.sin(i * 3), .10)
            p.walk(lt * 10 + i * 1.3, 1.)
            p.E.rotation_euler = (.55 * st, 0, PI / 2)
            p.H.rotation_euler = (.18, 0, 0)
        cam((lerp(1.0, -.7, ease(u)), lerp(-2.6, -2.2, u), lerp(.55, 1.05, u)), (-.02, .2, lerp(.55, .58, u)), 25, roll=lerp(-.07, .06, u))
        return {}
    return anim


def s_gate(S, T):
    """Because they are not crystals. And their machines looked for crystals only. A brass machine with a gate in the form of a six cornered star of light: crystals on a belt go through: ding, a lamp, a counter wheel jumps; the balls roll up, do not fit, bump, and roll aside into the dark; nobody counts them."""
    space(1.1)
    K.prim("cube", "be", M.BLACK(), None, loc=(0, 1.2, .28), scale=(3.4, .32, .05), size=2, bevel=.04)
    RL = [K.prim("cylinder", "be", M.BRASS(), None, loc=(-3.2 + .4 * i, 1.2, .24), rot=(PI / 2, 0, 0), radius=.07, depth=.70, vertices=26) for i in range(17)]
    GT = K.empty("gt", (.35, 1.2, .72))
    n = 60
    v = []
    for j, r0 in enumerate((0, 1)):
        for k in (0, 1):
            for i in range(n):
                a = 2 * PI * i / n
                h = .27 / math.cos(((a + PI / 6) % (PI / 3)) - PI / 6) * .92
                if r0:
                    s_ = max(abs(math.cos(a)) / .62, abs(math.sin(a)) / .62)
                    h = 1 / s_
                v.append(((-.16, .16)[k], h * math.cos(a), h * math.sin(a)))
    id_ = lambda r0, k, i: (r0 * 2 + k) * n + i % n
    fc = []
    for i in range(n):
        fc += [(id_(0, 0, i), id_(0, 0, i + 1), id_(1, 0, i + 1), id_(1, 0, i)), (id_(0, 1, i), id_(1, 1, i), id_(1, 1, i + 1), id_(0, 1, i + 1)),
               (id_(0, 0, i), id_(0, 1, i), id_(0, 1, i + 1), id_(0, 0, i + 1)), (id_(1, 0, i), id_(1, 0, i + 1), id_(1, 1, i + 1), id_(1, 1, i))]
    K.mesh("gt", v, fc, M.BRASS(), GT, smooth=False)
    gm = K.pbr("gtl", (.2, .8, .15), .3, emit=(.30, 1, .10), es=.4)
    hexring(GT, .30, .026, gm, "yz", (-.165, 0, 0))
    LP = K.pbr("lmp", (1, .6, .1), .3, emit=(1, .50, .06), es=.2)
    K.prim("uv_sphere", "gt", LP, GT, loc=(0, 0, .72), radius=.09, segments=30, ring_count=18)
    WH = K.empty("wh", (0, -.65, .28), GT)
    K.prim("cylinder", "wh", M.REDB(), WH, rot=(PI / 2, 0, 0), radius=.16, depth=.05, vertices=50)
    for i in range(8):
        K.prim("uv_sphere", "wh", M.CREAM(), WH, loc=(.12 * math.cos(i * PI / 4), -.03, .12 * math.sin(i * PI / 4)), radius=.018, segments=14, ring_count=8)
    CR = [crystal(None, .115, i) for i in range(4)]
    BL = [Ball((0, 0, 0), .30 + .03 * i, True, None, i) for i in range(3)]
    per = 7

    def anim(t, lt, u):
        for r in RL:
            r.rotation_euler.y = lt * 7
        c0 = lt * .75
        hit = 0
        for j in range(per):
            ph = ((c0 + j) / per) % 1
            x = lerp(-3.6, 3.4, ph)
            if j % 2 == 0 and j // 2 < 4:
                o = CR[j // 2]
                o.location, o.rotation_euler = (x, 1.2, .52), (.0, PI / 2, .0)
                o.rotation_euler.x = 0
                hit = max(hit, math.exp(-((x - .45) / .22) ** 2))
            elif j // 2 < 3:
                o = BL[j // 2]
                r = .30 + .03 * (j // 2)
                xs = .35 - .18 - r
                if x < xs:
                    y, zz, d = 1.2, .33 + r, 0
                else:
                    d = min(1, (x - xs) / 1.5)
                    y, zz = 1.2 - 1.5 * d, .33 + r - .33 * min(1, max(0, d - .2) * 2) + .12 * math.sin(PI * min(1, d * 2.2))
                    x = xs - .15 * math.sin(PI * d) - .9 * d
                o.E.location, o.E.rotation_euler = (x, y, zz), (0, .10 * math.sin(lt * 6 + j), .4 - .6 * d)
                o.act(t, .4, .4 * (0 < d < .4))
        LP.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"].default_value = .15 + 4 * hit
        gm.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"].default_value = .4 + 1.6 * hit
        WH.rotation_euler.y = -c0 * 2 * PI / 8 * 2
        cam((lerp(-1.7, .3, ease(u)), lerp(-2.6, -2.2, u), lerp(1.7, 1.2, u)), (lerp(-.35, -.05, u), 1.0, .62), 24, roll=lerp(-.07, .05, u))
        return {}
    return anim


def s_front(S, T):
    """You mean... they were in front of them all the time! Burghi speaks to us; on his cap, his shoulders, in his claw, one on his nose: balls, balls, balls; he slowly squints at the one on his nose."""
    space()
    b = M.burghi()
    HD, BD = bpy.data.objects["b_head"], bpy.data.objects["b_body"]
    BL = []
    for i, (p, l_, r) in enumerate(((HD, (.05, -.05, .52), .15), (HD, (-.22, .0, .46), .10), (HD, (0, -.40, .21), .075), (BD, (.24, -.05, .30), .095), (BD, (-.25, -.05, .29), .11), (HD, (.40, .0, .20), .075))):
        o = Ball(l_, r, True, p, i)
        BL.append(o)
    q = random.Random(4)
    GR = [Ball((q.uniform(-1.9, 1.9), q.uniform(1.6, 3.4), .25), q.uniform(.2, .42), True, None, i + 9) for i in range(9)]

    def anim(t, lt, u):
        k = ease(seg(u, .55, .72))
        bu(T, t, lt, b, 0, .85, .05, look=(0, -.25 * k), wide=.9, brow=lerp(.5, -.6, k), tilt=.05 * math.sin(lt * 2.6), arms=(1.4 + .3 * math.sin(lt * 4) * (1 - k), 1.4 - .3 * math.sin(lt * 4) * (1 - k)), blink=lt - 1.2)
        for o in BL:
            o.act(t, .15 + .4 * abs(math.sin(lt + o.i)), max(0, math.sin(lt * 1.2 + o.i * 2)) ** 6)
        BL[2].E.rotation_euler.z = .3 * math.sin(lt * 2)
        for o in GR:
            o.act(t, .5)
        cam((lerp(-.8, .15, ease(u)), lerp(-1.5, -.85, ease(u)), lerp(1.0, 1.35, u)), (0, .75, lerp(1.10, 1.27, u)), 25, roll=lerp(-.06, .04, u))
        return {}
    return anim


def s_tube(S, T):
    """Yes. Who looks for one thing only does not see anything else. Burghi looks through a paper tube at a small crystal on a cushion and counts its corners; right behind him, wide as the picture, a giant golden ball in a ballet skirt dances by on tip toe, from left to right, bows and goes."""
    space(1.15)
    b = M.burghi()
    TU = K.empty("tu", (0, 0, 0))
    V.lathe("tu", [(.075, 0), (.085, .62), (.078, .62), (.068, 0)], M.CREAM(), TU, n=50)
    K.prim("cube", "cu", R.mat("vlv", (.035, .20, .085), .8, bump=.3, bscale=70), None, loc=(1.05, .35, .52), scale=(.20, .20, .07), size=2, bevel=.06)
    V.lathe("cu", [(.22, 0), (.05, .06), (.05, .40), (.18, .46), (0, .46)], M.BRASS(), None, n=40).location = (1.05, .35, 0)
    CR = crystal(None, .085, 2)
    BG = Ball((0, 0, 0), 1.0, True)
    n, k_ = 150, 8
    v = []
    for j in range(k_):
        q = j / (k_ - 1)
        for i in range(n):
            a = 2 * PI * i / n
            r = .96 + .75 * q
            v.append((r * math.cos(a), r * math.sin(a), -.30 - .06 * q + .12 * q * math.sin(15 * a)))
    K.mesh("tt", v, [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for j in range(k_ - 1) for i in range(n)], R.mat("ttm", (.05, .34, .15), .7, sss=.2), BG.E).modifiers.new("t", "SOLIDIFY").thickness = .012
    LG = [K.tube("lg", [(0, 0, 0)] * 3, .07, bpy.data.materials["feb"], BG.E, [1.2, 1, .7]) for _ in (0, 1)]
    AR = [K.tube("ar", [(0, 0, 0)] * 4, .065, bpy.data.materials["feb"], BG.E, [1.2, 1, .9, .6]) for _ in (0, 1)]

    def anim(t, lt, u):
        s = math.sin(lt * 5)
        bu(T, t, lt, b, -.35, .35, 1.25, look=(.9, -.2), wide=.4, brow=.1, tilt=.03 * s, nod=.05, arms=(1.75, 1.0), blink=9)
        bpy.context.view_layer.update()
        H = bpy.data.objects["b_head"].matrix_world
        TU.location = H @ Vector((.115, -.29, .27))
        TU.rotation_euler = (Vector((1.05, .35, .74)) - TU.location).to_track_quat("Z", "Y").to_euler()
        CR.location, CR.rotation_euler = (1.05, .35, .78), (.15, 0, lt)
        x = lerp(-3.9, 3.7, ease(seg(u, .06, .97)))
        hop = abs(math.sin(lt * 4))
        bow = math.sin(PI * seg(u, .52, .72))
        BG.E.location, BG.E.rotation_euler = (x, 2.9, 1.65 + .16 * hop - .15 * bow), (.45 * bow, .14 * math.sin(lt * 4), .35 * math.sin(lt * 1.5))
        BG.act(t, .3, .25)
        for i, (c, d) in enumerate(zip(LG, (-1, 1))):
            f = max(0, math.sin(lt * 4 + (d > 0) * PI))
            for p, w in zip(c.data.splines[0].bezier_points, ((d * .25, 0, -.85), (d * (.28 + .3 * f), -.2 * f, -1.2), (d * (.22 + .75 * f), -.3 * f, -1.55 + .45 * f))):
                p.co = w
        for i, (c, d) in enumerate(zip(AR, (-1, 1))):
            up = .5 + .5 * math.sin(lt * 4)
            for j, p in enumerate(c.data.splines[0].bezier_points):
                q = j / 3
                p.co = (d * (.92 + .60 * q * (1 - .4 * q * up)), -.1, .10 + 1.05 * q ** 1.3 * up)
        cam((lerp(.9, -.35, ease(u)), lerp(-2.7, -2.4, u), lerp(1.15, 1.35, u)), (.25, 1.0, 1.10), 23, roll=lerp(.05, -.05, u))
        return {}
    return anim
