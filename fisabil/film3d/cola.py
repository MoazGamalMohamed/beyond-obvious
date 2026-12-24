"""Kit of film 28: the fish who will not die. The coelacanth, deep bottle teal with cream spots, golden eyes, fins on stalks: a strict lady of a hundred years.

Colours: a honey kitchen, a harbour in southern summer, a hall of stone by torch, honey clouds, a bottle green night sea with gold lamps."""
import math
import random

import bpy
import cast as C
import frost as X
import godwit as P
import kit as K
import lost as O
import nerves as W
import neigh as G
import numpy as np
import radio as D
import rain as R
import taiga as A
import villa as V
import wire as I_

PI = math.pi
seg, ease, lerp = K.seg, K.ease, K.lerp
mat = R.mat


def skin(name="c_skn", col=(.010, .082, .118), spot=(.80, .66, .40), k=9., cut=.30, rough=.32):
    """Scaly deep teal with cream spots of every size."""
    m = K.pbr(name, col, rough, coat=.45, bump=.35, bscale=46, kind="voronoi")
    nt = m.node_tree
    n = lambda q: nt.nodes.new(q)
    tc, v, no, ad, r = n("ShaderNodeTexCoord"), n("ShaderNodeTexVoronoi"), n("ShaderNodeTexNoise"), n("ShaderNodeMath"), n("ShaderNodeValToRGB")
    v.inputs["Scale"].default_value, no.inputs["Scale"].default_value = k, 3.1
    ad.operation, ad.inputs[1].default_value = "MULTIPLY", 1.5
    mx = n("ShaderNodeMath")
    mx.operation = "ADD"
    nt.links.new(tc.outputs["Object"], v.inputs["Vector"])
    nt.links.new(tc.outputs["Object"], no.inputs["Vector"])
    nt.links.new(no.outputs[0], ad.inputs[0])
    nt.links.new(v.outputs["Distance"], mx.inputs[0])
    nt.links.new(ad.outputs[0], mx.inputs[1])
    e = r.color_ramp.elements
    e[0].position, e[1].position = cut + .66, cut + .70
    e[0].color, e[1].color = (*spot, 1), (*col, 1)
    nt.links.new(mx.outputs[0], r.inputs[0])
    nt.links.new(r.outputs[0], nt.nodes["Principled BSDF"].inputs["Base Color"])
    return m


XS = np.array([-.500, -.485, -.44, -.36, -.26, -.14, .0, .14, .27, .37, .45, .50])
HS = np.array([.012, .042, .078, .108, .128, .140, .142, .130, .106, .086, .070, .050])
WS = np.array([.010, .040, .070, .088, .096, .098, .092, .078, .056, .038, .024, .012])
ZS = np.array([-.020, -.016, -.006, .002, .006, .008, .006, .004, .0, .0, .0, .0])


def fan(par, m, m2, n=11, L=.13, a0=-.9, a1=.9, r0=.012, sweep=0., th=.0045):
    """A fin fan in the x-z plane that opens towards +x: a skin and its rays."""
    V, F = [], []
    for i in range(n):
        a = lerp(a0, a1, i / (n - 1))
        l = L * (1 - .16 * abs(2 * i / (n - 1) - 1) ** 2) * (1 + sweep * (i / (n - 1) - .5)) * (1 - .05 * (i % 2))
        d = np.array([math.cos(a), 0, math.sin(a)])
        p, q = d * r0, d * l
        V += [p, p * .5 + q * .5, q]
        K.tube("cry", [p, p * .5 + q * .5, q * 1.01], .0034, m2, par, [1.3, 1, .5])
    for i in range(n - 1):
        for j in range(2):
            F.append((3 * i + j, 3 * i + j + 1, 3 * i + j + 4, 3 * i + j + 3))
    K.mesh("cfn", V, F, m, par).modifiers.new("t", "SOLIDIFY").thickness = th


def cola(par=None, s=1., m=None, dead=False, stone=False, glasses=False):
    """The fish, one long, swims towards -x. E, act(t, swim, fins, mouth, look, blink, tail, brow): swim 0..1 wave, fins 0..1 walking stroke, look (-1..1 forward-back, up)."""
    E = K.empty("cla", (0, 0, 0), par)
    E.scale = (s,) * 3
    if stone:
        m = K.pbr("c_stn", (.34, .255, .150), .85, bump=.9, bscale=20, col2=(.20, .150, .090), cscale=5)
        mf = mr = m
    else:
        m = m or skin()
        mf = K.pbr("c_fin", (.016, .125, .155), .40, coat=.3, sss=.2)
        mr = K.pbr("c_ray", (.09, .27, .27), .40, coat=.4)
    B = K.empty("clb", (0, 0, 0), E)
    n, c = 72, 40
    x = np.linspace(-.5, .5, n) ** 1
    x = -.5 + (np.linspace(0, 1, n) ** 1.25)
    h, w, z0 = (np.interp(x, XS, q) for q in (HS, WS, ZS))
    a = np.linspace(0, 2 * PI, c, endpoint=False)
    sq = lambda q, p: np.sign(q) * np.abs(q) ** p
    BX = np.repeat(x, c)
    BY = (w[:, None] * sq(np.cos(a), .9)[None]).ravel()
    BZ = (z0[:, None] + h[:, None] * sq(np.sin(a), .95)[None]).ravel()
    F = [(i * c + j, i * c + (j + 1) % c, (i + 1) * c + (j + 1) % c, (i + 1) * c + j) for i in range(n - 1) for j in range(c)]
    F += [tuple(range(c))[::-1], tuple((n - 1) * c + j for j in range(c))]
    body = K.mesh("cbd", np.column_stack([BX, BY, BZ]), F, m, B)
    # jaw
    J = K.empty("cjw", (-.355, 0, -.045), B)
    K.prim("uv_sphere", "cjw", m, J, loc=(-.068, 0, -.018), scale=(.088, .056, .030), segments=36, ring_count=24)
    mo = K.prim("uv_sphere", "cmo", K.pbr("c_mth", (.055, .014, .010), .5, coat=.4) if not stone else m, B, loc=(-.418, 0, -.046), scale=(.066, .050, .020), segments=30, ring_count=20)
    # gill cover
    for q in (-1, 1):
        K.tube("cgl", [(-.235, q * .080, .085), (-.205, q * .100, .02), (-.215, q * .090, -.055), (-.255, q * .060, -.095)], .0055, mr, B, [.4, 1, 1, .4])
    # eyes: gold rings, a pale gold ball, a big pupil
    EY = []
    for q in (-1, 1):
        e = K.empty("cey", (-.392, q * .066, .030), B)
        e.rotation_euler = (0, 0, -q * .42)
        if stone:
            K.prim("torus", "cey", m, e, rot=(PI / 2, 0, 0), major_radius=.026, minor_radius=.006, major_segments=36)
            EY.append((e, e, e, q))
            continue
        ball = K.prim("uv_sphere", "cey", K.pbr("c_eye", (.95, .74, .30), .06, coat=1., emit=(1, .70, .18), es=.10), e, scale=(.047, .027, .050), segments=36, ring_count=24)
        pu = K.prim("uv_sphere", "cpu", K.pbr("5k", (.01, .01, .02), .04, coat=1.), e, loc=(0, q * .019, 0), scale=(.022, .012, .025), segments=28, ring_count=18)
        K.prim("uv_sphere", "cgt", K.pbr("5w", (1, 1, 1), .08, coat=1., emit=(1, 1, 1), es=.12), pu, loc=(-.35, q * .75, .40), scale=(.26, .30, .24), segments=14, ring_count=10)
        lid = K.empty("cld", (0, 0, 0), e)
        up = K.prim("uv_sphere", "cld", m, lid, loc=(0, 0, .0), scale=(.052, .031, .055), segments=36, ring_count=24)
        K.keep(up, lambda p: p.z > .15)
        EY.append((e, pu, lid, q))
    # fins on stalks
    ST = {}

    def stalk(name, at, rot, L=.085, r=.026, fl=.13, a=.85, side=0, mirror=False, k=11):
        p = K.empty("cs" + name, at, B)
        p.rotation_euler = rot
        K.prim("uv_sphere", "cst", m, p, loc=(L * .45, 0, 0), scale=(L * .72, r * .62, r), segments=28, ring_count=18)
        t = K.empty("cf" + name, (L * .92, 0, 0), p)
        fan(t, mf, mr, k, fl, -a, a, .006)
        ST[name] = (p, t, rot)
    for q, nm in ((-1, "pr"), (1, "pl")):
        stalk(nm, (-.190, q * .082, -.052), (0, .75, q * .75), .10, .030, .135)
    for q, nm in ((-1, "vr"), (1, "vl")):
        stalk(nm, (.055, q * .050, -.110), (0, .85, q * .45), .075, .024, .105)
    stalk("d2", (.160, 0, .112), (0, -.62, 0), .075, .025, .115)
    stalk("an", (.205, 0, -.102), (0, .62, 0), .075, .025, .110)
    D1 = K.empty("cd1", (-.120, 0, .128), B)
    D1.rotation_euler = (0, -.35, 0)
    fan(D1, mf, mr, 8, .150, .20, 1.45, .004, .1)
    # tail: two fans and the little tassel in the middle
    TL = K.empty("ctl", (.40, 0, 0), B)
    for q in (-1, 1):
        for i in range(12):
            f = i / 11
            x0 = .0 + .085 * f
            z_ = q * (.066 - .035 * f)
            an = lerp(1.12, .20, f)
            l = .150 + .02 * math.sin(PI * f)
            K.tube("cry", [(x0, 0, z_), (x0 + l * .5 * math.cos(an), 0, z_ + q * l * .5 * math.sin(an)), (x0 + l * math.cos(an), 0, z_ + q * l * math.sin(an))], .0034, mr, TL, [1.3, 1, .5])
        V, F2 = [], []
        for i in range(12):
            f = i / 11
            x0, z_, an, l = .085 * f, q * (.066 - .035 * f), lerp(1.12, .20, f), .150 + .02 * math.sin(PI * f)
            V += [(x0, 0, z_ * .6), (x0 + l * math.cos(an), 0, z_ + q * l * math.sin(an))]
        F2 = [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(11)]
        K.mesh("cfn", V, F2, mf, TL).modifiers.new("t", "SOLIDIFY").thickness = .0045
    K.prim("uv_sphere", "cts", m, TL, loc=(.150, 0, 0), scale=(.085, .010, .020), segments=26, ring_count=16)
    t_ = K.empty("ctt", (.215, 0, 0), TL)
    fan(t_, mf, mr, 7, .062, -.8, .8, .004)
    if glasses:
        g = O.GOLD()
        for q in (-1, 1):
            K.prim("torus", "cgs", g, B, loc=(-.398, q * .100, .030), rot=(PI / 2, 0, -q * .42), major_radius=.056, minor_radius=.0040, major_segments=44)
            K.tube("cgs", [(-.352, q * .098, .034), (-.25, q * .108, .045)], .003, g, B)
        K.tube("cgs", [(-.432, -.076, .040), (-.500, -.03, .052), (-.500, .03, .052), (-.432, .076, .040)], .003, g, B)

    def bend(px, t, k, tail):
        g = np.clip((np.asarray(px, float) + .25) / .75, 0, 1.4) ** 1.7
        return k * .085 * g * np.sin(5.2 * np.asarray(px, float) - 3.4 * t) + tail * .16 * g * g

    def act(t, swim=.6, fins=1., mouth=0., look=(0, 0), blink=9., tail=0., brow=.0, spread=1., f=1.5, rate=1.):
        y = bend(BX, t * rate, swim, tail)
        A.put(body, np.column_stack([BX, BY + y, BZ]))
        sl = lambda q: float((bend(q + .01, t * rate, swim, tail) - bend(q - .01, t * rate, swim, tail)) / .02)
        for nm, (p, tt, r0) in ST.items():
            q = 1 if nm[1] == "l" else -1
            ph = {"pr": 0, "pl": PI, "vr": PI, "vl": 0, "d2": .4, "an": .4 + PI * .5}[nm]
            a = math.sin(t * f * 2 + ph) * fins
            x_ = {"p": -.19, "v": .055, "d": .16, "a": .205}[nm[0]]
            base = {"pr": -.082, "pl": .082, "vr": -.05, "vl": .05}.get(nm, 0)
            p.location.y = base + float(bend(x_, t * rate, swim, tail))
            if nm in ("d2", "an"):
                p.rotation_euler = (0, r0[1], .75 * a + sl(x_))
                tt.rotation_euler = (0, 0, .5 * math.sin(t * f * 2 + ph - .9) * fins)
            else:
                p.rotation_euler = (q * .35 * a, r0[1] + .50 * a, r0[2] + q * .30 * math.cos(t * f * 2 + ph) * fins)
                tt.rotation_euler = (.55 * math.sin(t * f * 2 + ph - 1.) * fins * q, .25 * math.sin(t * f * 2 + ph - 1.) * fins, 0)
        D1.scale = (1, 1, max(.12, spread))
        D1.location.y = float(bend(-.12, t * rate, swim, tail))
        TL.location.y = float(bend(.40, t * rate, swim, tail))
        TL.rotation_euler.z = 1.1 * sl(.42)
        t_.rotation_euler.z = .6 * math.sin(5 * t) * (.3 + swim)
        J.rotation_euler = (0, -.62 * mouth, 0)
        mo.scale = (.066, .050, .020 * (1 + 1.7 * mouth))
        mo.location.z = -.046 - .016 * mouth
        if stone:
            return
        bl = .0 if blink > .16 or blink < 0 else math.sin(PI * blink / .16)
        for e, pu, lid, q in EY:
            pu.location = (-.017 * look[0], q * .019, .016 * look[1])
            lid.rotation_euler = (q * 1.55 * bl + q * (-.18 + .75 * max(0, brow)), 0, 0)
    E["n"] = 1
    act(0)
    return E, act


# ---------------------------------------------------------------- the people
def burghi(tie=True, snorkel=True):
    """The interpreter for bubbles: a saffron bow tie, a brass snorkel over one ear."""
    b = P.burghi(cap=False, pillow=False)
    H, B = bpy.data.objects["b_head"], bpy.data.objects["b_body"]
    if tie:
        X.tie(B, (0, -.265, .40), 1.25, G.SAFF())
    if snorkel:
        K.tube("snr", [(-.05, -.330, .02), (-.20, -.300, -.02), (-.335, -.15, .02), (-.375, -.03, .18), (-.375, .0, .42), (-.33, .02, .56)], .024, O.BRASS(), H)
        K.prim("cylinder", "snr", P.RUST(), H, loc=(-.327, .021, .57), rot=(0, .55, 0), radius=.030, depth=.07, vertices=30, bevel=.006)
        K.tube("snr", [(-.36, .02, .10), (-.25, -.10, .29), (0, -.12, .345), (.25, -.10, .29), (.35, .02, .10), (.33, .12, .02)], .011, G.INK(), H)
    return b


KINDS = dict(
    lady=dict(skin=(.80, .50, .36), cloth=(.045, .24, .17), pants=(.1, .1, .1), hair=(.20, .085, .030), w=.92, h=1.06),
    expert1=dict(skin=(.80, .50, .36), cloth=(.42, .27, .11), pants=(.14, .09, .05), hair=(.52, .42, .28), w=.92, h=1.10),
    clerk2=dict(skin=(.30, .155, .085), cloth=(.86, .54, .10), pants=(.05, .20, .15), hair=(.03, .025, .02), w=1.0, h=1.04),
    clerk1=dict(skin=(.62, .36, .22), cloth=(.060, .19, .145), pants=(.06, .09, .07), hair=(.09, .045, .02), w=1.04, h=1.08),
    mason=dict(skin=(.55, .31, .18), cloth=(.62, .50, .30), pants=(.07, .15, .12), hair=(.10, .055, .03), w=1.12, h=1.08))


def folk(kind, loc=(0, 0, 0), rot=0., s=1.):
    """lady = Marjorie, expert1 = Professor Smith, clerk2 = the fisherman, clerk1 = airman, mason = chairman or porter."""
    I_.KIND.update(KINDS)
    if kind == "expert1":
        F_ = I_.Folk(kind, loc, rot, s)
        ha = K.pbr("fhexpert1", KINDS[kind]["hair"], .6, bump=.6, bscale=36, coat=.15)
        for i in range(18):
            a = -2.4 + 4.8 * i / 17
            K.prim("ico_sphere", "hrs", ha, F_.H, loc=(.215 * math.sin(a), .06 - .13 * math.cos(a) * -1, .36 + .05 * (i % 3)), subdivisions=3, radius=.070)
        return F_
    return I_.Folk(kind, loc, rot, s)


# ---------------------------------------------------------------- paper
def cert(par=None, w=.42, h=.56, word="s28_dead.png", old=True, loc=(0, 0, 0), rot=(0, 0, 0)):
    """The certificate, faces -y: the painted word, five thin lines, the round stamp, a drawing of the fish."""
    E = K.empty("crt", loc, par)
    E.rotation_euler = rot
    n, m = 26, 32
    q = random.Random(5)
    V_ = [((i / n - .5) * w + .004 * q.uniform(-1, 1) * (i in (0, n)), .012 * math.sin(3 * i / n * PI) * math.sin(2.2 * j / m * PI), (j / m - .5) * h + .004 * q.uniform(-1, 1) * (j in (0, m))) for j in range(m + 1) for i in range(n + 1)]
    K.mesh("cr", V_, [(j * (n + 1) + i, j * (n + 1) + i + 1, (j + 1) * (n + 1) + i + 1, (j + 1) * (n + 1) + i) for j in range(m) for i in range(n)], K.pbr("c_ppr", (.72, .57, .32), .85, sss=.1, bump=.3, bscale=16, col2=(.60, .44, .22), cscale=3), E).modifiers.new("t", "SOLIDIFY").thickness = .004
    D.picture("crw" + word[:9], word, w * .86, w * .86 * .35, E, 0., (0, -.018, h * .32))
    for i in range(5):
        K.prim("cube", "cr", G.INK(), E, loc=(-.02 * (i % 2), -.016, h * (.13 - .075 * i)), scale=(w * (.36 - .05 * (i % 3)), .002, .0035), size=2)
    r = P.RUST() if word == "s28_dead.png" else mat("c_grn", (.03, .26, .15), .5)
    e = K.empty("crs", (w * .24, -.018, -h * .30), E)
    e.rotation_euler = (0, -.25, 0)
    for a in (.062, .046):
        K.prim("torus", "cr", r, e, rot=(PI / 2, 0, 0), major_radius=a * w / .42, minor_radius=.0035, major_segments=48)
    K.prim("uv_sphere", "cr", r, e, scale=(.026 * w / .42, .003, .012 * w / .42), segments=24, ring_count=12)
    K.mesh("cr", [(.020, 0, 0), (.036, 0, .012), (.036, 0, -.012)], [(0, 1, 2)], r, e, smooth=False)
    return E


class Bub:
    """Bubbles that rise from a point which can move: set(t, (x, y, z), k)."""

    def __init__(self, n=40, h=.9, r=.016, w=.10, seed=1, m=(.50, .90, .72)):
        self.q, self.h, self.r, self.w = np.random.default_rng(seed).random((n, 4)), h, r, w
        self.D = W.Dots(n, m, .35, "cbb%d" % seed)

    def set(self, t, p, k=1.):
        q = self.q
        f = (q[:, 0] + t * (.35 + .25 * q[:, 1])) % 1
        self.D.set(np.column_stack([p[0] + self.w * (q[:, 2] - .5) * (1 + 2 * f) + .02 * np.sin(9 * f + 7 * q[:, 1]), p[1] + self.w * (q[:, 1] - .5), p[2] + self.h * f]), self.r * (.4 + q[:, 3]) * np.minimum(1, 8 * f) * (f < .94) * k)


def basin(k=1.):
    """The kitchen sink under the wall: ivory enamel, a brass swan neck tap. Water top at z = 1.02. Returns drop."""
    P.kitchen(.85 * k, win=None)
    m = mat("g_tub", (.84, .78, .60), .14, coat=1.)
    K.prim("cube", "ctr", O.WOOD(1), None, loc=(0, 1.75, .42), scale=(2.6, .50, .42), size=2)
    for i in range(6):
        K.prim("cube", "ctr", mat("g_dgr", (.030, .20, .13), .4, coat=.7), None, loc=(-2.1 + .84 * i, 1.235, .42), scale=(.37, .02, .34), size=2, bevel=.01)
        K.prim("uv_sphere", "ctr", O.GOLD(), None, loc=(-1.84 + .84 * i, 1.20, .62), radius=.022, segments=20, ring_count=14)
    for x, y, a, c in ((0, 1.27, .74, .045), (0, 2.18, .74, .045), (-.70, 1.72, .045, .46), (.70, 1.72, .045, .46)):
        K.prim("cube", "snk", m, None, loc=(x, y, .97), scale=(a, c, .13 if a > .1 else .128), size=2, bevel=.035)
    K.tube("snk", [(0, 2.36, 1.05), (0, 2.36, 1.62), (0, 2.28, 1.78), (0, 2.10, 1.82), (0, 1.93, 1.76), (0, 1.89, 1.62)], .032, O.BRASS(), None)
    for s in (-1, 1):
        K.tube("snk", [(s * .20, 2.36, 1.05), (s * .20, 2.36, 1.18)], .026, O.BRASS(), None)
        for a in range(4):
            K.prim("uv_sphere", "snk", O.IVOR() if s < 0 else P.RUST(), None, loc=(s * .20 + .055 * math.cos(a * PI / 2 + .4), 2.36 + .055 * math.sin(a * PI / 2 + .4), 1.20), radius=.024, segments=20, ring_count=14)
        K.tube("snk", [(s * .20, 2.36, 1.10), (0, 2.36, 1.10)], .022, O.BRASS(), None)
    n = 90
    X_, Y_ = np.meshgrid(np.linspace(-.67, .67, n), np.linspace(1.30, 2.15, n))
    o = K.mesh("swt", np.zeros((n * n, 3)), [(j * n + i, j * n + i + 1, (j + 1) * n + i + 1, (j + 1) * n + i) for j in range(n - 1) for i in range(n - 1)], K.pbr("g_swt", (.02, .20, .14), .04, coat=1.), None)

    def f(t, hits=(), at=(0, 1.89)):
        r = np.hypot(X_ - at[0], Y_ - at[1])
        Z_ = 1.02 + .004 * np.sin(9 * X_ + 3 * t)
        for h in hits:
            q = t - h
            if q > 0:
                Z_ = Z_ + .022 * np.exp(-2.6 * q) * np.sin(38 * (r - .55 * q)) * np.exp(-((r - .55 * q) / .10) ** 2)
        A.put(o, np.stack([X_, Y_, Z_], -1).reshape(-1, 3))
    return f


def noise(x, y, seed=1, octaves=3):
    """K.fbm for whole arrays."""
    return np.vectorize(K.fbm, otypes=[float])(x, y, seed, octaves)
