"""The kit of film 33 «منارة بلا حارس»: Lake Maracaibo at night, the cloud that is a lighthouse, houses on stilts, a floating office, a keeper's cap.

Look: bottle green night, lemon and amber light from inside the cloud, honey lamps, rust roofs. Everything faces -y; a figure's (0, 0, 0) is the floor under it."""
import math
import random

try:
    import bpy
    import cola as CO
    import godwit as P
    import kit as K
    import lost as O
    import nerves as W
    import numpy as np
    import oklo as OK
    import rogue as U
    import taiga as A
    import theia as H
    import villa as V
    from club import bu, zi
    from rogue import RL, RR, CREAM, GOLD, IRON, PI, SAFF, TERRA, ball, box, cyl, ease, folk, glow, lerp, mat, ring, seg
    A.SKY.update({
        "nit33": ((.044, .074, .058), [(0, (.004, .020, .017)), (.27, (.060, .185, .125)), (.33, (.026, .105, .080)), (.50, (.009, .048, .044)), (1, (.003, .013, .016))], (-5, -6, 9), 1.15, (.80, 1, .84)),
        "day33": ((.150, .110, .050), [(0, (.10, .07, .03)), (.28, (.90, .66, .28)), (.34, (.50, .64, .44)), (.46, (.10, .46, .46)), (1, (.010, .17, .24))], (-6, -5, 8), 3.0, (1, .88, .62)),
        "dry33": ((.150, .115, .070), [(0, (.10, .07, .04)), (.28, (.62, .33, .085)), (.38, (.48, .27, .080)), (.65, (.30, .20, .075)), (1, (.15, .12, .055))], (5, -5, 9), 3.4, (1, .90, .70)),
        "dsk33": ((.070, .060, .036), [(0, (.03, .03, .02)), (.27, (.74, .32, .045)), (.33, (.42, .24, .065)), (.46, (.10, .13, .080)), (1, (.008, .040, .040))], (-6, -5, 7), 1.5, (1, .78, .48)),
        "dwn33": ((.120, .115, .070), [(0, (.08, .08, .05)), (.28, (.90, .56, .12)), (.35, (.56, .52, .20)), (.52, (.12, .30, .22)), (1, (.01, .09, .10))], (-7, 4, 4), 2.6, (1, .84, .54))})
except ImportError:                                                 # finish.py reads scene files outside Blender
    pass
PI = math.pi


# ---------------------------------------------------------------- the two
def ziad(loc=(0, 0, 0), rot=0.):
    """Ziad on the lake: a saffron jumper, deep green trousers."""
    z = U.ziad(loc, rot)
    for n, c, c2 in (("z_c25", (.56, .27, .030), (.42, .185, .018)), ("z_o25", (.020, .085, .065), (.014, .058, .046))):
        for m in bpy.data.materials:
            if m.name.startswith(n):
                for nd in m.node_tree.nodes:
                    if nd.type == "VALTORGB":
                        nd.color_ramp.elements[0].color, nd.color_ramp.elements[-1].color = (*c, 1), (*c2, 1)
                i = m.node_tree.nodes["Principled BSDF"].inputs["Base Color"]
                if not i.is_linked:
                    i.default_value = (*c, 1)
    return z


def capsule(par=None, s=1.):
    """The keeper's cap: bottle green, a black peak, a gold cord, a small gold lighthouse. Its rim at z = 0, radius .33."""
    E = K.empty("kcp", (0, 0, 0), par)
    E.scale = (s,) * 3
    g, bk = K.pbr("l_cap", (.018, .110, .060), .75, bump=.35, bscale=40, coat=.15), mat("l_pk", (.012, .012, .012), .15, coat=1.)
    V.lathe("kcp", [(.325, 0), (.335, .02), (.335, .11), (.34, .125), (.43, .20), (.445, .235), (.40, .265), (.20, .285), (0, .29)], g, E, n=90)
    V.lathe("kcb", [(.340, .015), (.346, .03), (.346, .095), (.340, .11)], mat("l_bnd", (.022, .034, .026), .5), E, n=90)
    a, r = np.meshgrid(np.linspace(-1.15, 1.15, 40), np.linspace(0, 1, 10))
    R = .32 + (.19 * np.cos(a) ** .7) * r
    o = K.mesh("kpk", np.stack([R * np.sin(a), -R * np.cos(a), .022 - .10 * r ** 1.3 * np.cos(a)], -1).reshape(-1, 3), OK.grid(40, 10), bk, E)
    o.modifiers.new("t", "SOLIDIFY").thickness = .014
    K.tube("kcd", [(.35 * math.sin(b), -.35 * math.cos(b), .045 + .012 * math.cos(3 * b)) for b in np.linspace(-1.3, 1.3, 14)], .011, GOLD(), E)
    for q in (-1, 1):
        ball(GOLD(), E, (.338 * q, -.10, .05), .022)
    L = K.empty("klh", (0, -.352, .075), E)
    V.lathe("klh", [(.030, 0), (.020, .07), (.028, .072), (.028, .080), (.016, .082), (.016, .105), (.022, .107), (0, .125)], GOLD(), L, n=24)
    for q in (-1, 1):
        for j in (-1, 0, 1):
            box(GOLD(), L, (q * .058, 0, .093 + .020 * j), (.045, .006, .007), (0, -q * .35 * j, 0), bevel=0)
    return E


def burghi(cap=True, badge=True):
    """Burghi the keeper: the cap (empty "kcp"), a rust neckerchief, a brass whistle on a cord."""
    import frost as X
    b = P.burghi(cap=False, pillow=False)
    H_, B = bpy.data.objects["b_head"], bpy.data.objects["b_body"]
    X.tie(B, (0, -.265, .40), 1.35, TERRA())
    if cap:
        c = capsule(H_, 1.0)
        c.location, c.rotation_euler = (0, .055, .345), (-.20, .08, 0)
    if badge:
        K.tube("wst", [(-.10, -.24, .40), (-.13, -.30, .30), (-.10, -.325, .235)], .006, SAFF(), B)
        w = K.empty("wst", (-.10, -.335, .20), B)
        ball(GOLD(), w, (0, 0, 0), .036)
        box(GOLD(), w, (.035, 0, .018), (.075, .030, .024), bevel=.004)
    return b


# ---------------------------------------------------------------- the lake and its houses
def air(look="nit33", k=1.):
    P.air(look, k)


def lake(k=1., look="nit33", y=(-3, 95), z=-.05, m=None, dirs=None, n=(210, 180)):
    """The still warm lake. Returns the Ocean: set(t, .04)."""
    P.air(look, k)
    a = dict(dirs=dirs) if dirs else {}
    return U.Ocean(m, (-55, 55), y, n, z, 0, pw=1.9, **a)


def house(loc=(0, 0, 0), s=1., rot=0., c=0, lit=True, porch=True):
    """A house on stilts: deck at z = .82, door and window face -y, a porch with a rail, a ladder to the water. Returns (E, window material)."""
    E = K.empty("stl", loc)
    E.scale, E.rotation_euler = (s,) * 3, (0, 0, rot)
    q = random.Random(17 * c + 3)
    for a in (-.62, 0, .62):
        for b in (-.95, -.05, .50):
            K.tube("stl", [(a, b, -.7), (a * .97 + q.uniform(-.02, .02), b * .97, .80)], .035, O.WOOD(1), E)
    for i in range(11):
        box(O.WOOD((i + c) % 3), E, (0, -1.02 + .155 * i, .82), (1.55, .145, .045))
    wall = K.pbr("l_wl%d" % (c % 4), ((.30, .105, .026), (.022, .135, .095), (.52, .29, .060), (.075, .150, .060))[c % 4], .8, bump=.5, bscale=9, col2=((.22, .070, .018), (.016, .095, .070), (.42, .21, .038), (.050, .110, .042))[c % 4], cscale=2.4)
    for i in range(6):
        box(wall, E, (0, .02, .91 + .135 * i), (1.16, .90, .130), bevel=.008)
    w = glow("l_win%d" % c, (1, .52, .13), 1.3 if lit else .0)
    box(w, E, (.28, -.435, 1.28), (.30, .02, .30), bevel=0)
    box(O.WOOD(2), E, (.28, -.45, 1.28), (.025, .02, .32), bevel=0)
    box(O.WOOD(2), E, (.28, -.45, 1.28), (.32, .02, .025), bevel=0)
    box(O.WOOD(1), E, (-.26, -.44, 1.17), (.32, .03, .64))
    ball(GOLD(), E, (-.15, -.465, 1.16), .018)
    for sd in (-1, 1):
        for i in range(5):
            v = (i + .5) / 5
            box((TERRA(), SAFF(), TERRA(), U.TEAL())[c % 4], E, (sd * .80 * (1 - v), .02, 1.70 + .42 * v + .012 * (i % 2)), (.215, 1.20, .035), (0, sd * .50, 0), bevel=.006)
    K.prim("cone", "stg", wall, E, loc=(0, .02, 1.88), rot=(0, 0, PI / 4), scale=(.80, .60, 1), radius1=.80, radius2=.0, depth=.42, vertices=4)
    if porch:
        for a in (-.74, -.25, .25, .74):
            cyl(O.WOOD(2), E, (a, -1.02, 1.02), .018, .36)
        K.tube("stl", [(-.76, -1.02, 1.20), (.76, -1.02, 1.20)], .018, O.WOOD(2), E)
        for a in (-1, 1):
            K.tube("stl", [(.12 * a - .45, -1.18, -.5), (.12 * a - .45, -1.08, .86)], .016, O.WOOD(0), E)
        for i in range(6):
            box(O.WOOD(0), E, (-.45, -1.17 + .015 * i, -.25 + .20 * i), (.25, .03, .025), bevel=0)
    if lit:
        ball(glow("l_lmp", (1, .62, .20), 4.), E, (.02, -.62, 1.55), (.035, .035, .05))
        K.tube("stl", [(.02, -.62, 1.60), (.02, -.55, 1.80)], .006, IRON(), E)
    return E, w


def village(k=1., lit=True, sp=None):
    """Seven houses left and right of a water street. Returns [(E, window material)]."""
    out = []
    for i, (x, y, r, c, s) in enumerate(sp or ((-3.1, 6.6, .45, 0, 1.), (3.2, 7.4, -.40, 1, 1.), (-4.4, 10.6, .35, 2, 1.05), (4.7, 11.4, -.35, 3, 1.), (-2.6, 14.5, .15, 1, 1.), (3.0, 16., -.15, 0, 1.05), (-6.5, 16.5, .3, 3, 1.1))):
        out.append(house((x, y, 0), s, r, c, lit))
        if lit and i < 4:
            K.light("POINT", (x * .86, y - 1.1, 1.5), 34 * k, (1, .62, .22), .12).visible_glossy = False
    return out


def canoe(s=1., c=1, lamp=True):
    """A long wooden canoe, bow at +x, water line at 0. Returns E."""
    E = K.empty("cno", (0, 0, 0))
    E.scale = (s,) * 3
    n = 30
    V_ = []
    for i in range(n):
        a = -1 + 2 * i / (n - 1)
        w = .34 * (1 - abs(a) ** 2.6) + .01
        up = .20 * abs(a) ** 3
        for y_, zz in ((-w, .28), (-w * .85, .10), (-w * .45, -.03), (w * .45, -.03), (w * .85, .10), (w, .28)):
            V_.append((1.35 * a, y_, zz + up))
    o = K.mesh("cno", V_, [(6 * i + j, 6 * i + 6 + j, 6 * i + 7 + j, 6 * i + 1 + j) for i in range(n - 1) for j in range(5)], O.WOOD(c), E)
    o.modifiers.new("s", "SOLIDIFY").thickness = .035
    for sd in (-1, 1):
        K.tube("cnr", [(1.35 * a, sd * (.34 * (1 - abs(a) ** 2.6) + .015), .285 + .20 * abs(a) ** 3) for a in np.linspace(-1, 1, 15)], .020, SAFF(), E)
    for x in (-.62, .62):
        box(O.WOOD(0), E, (x, 0, .20), (.16, .58, .03))
    if lamp:
        K.tube("cnl", [(1.18, 0, .40), (1.24, 0, .80), (1.36, 0, .92), (1.46, 0, .88)], .012, IRON(), E)
        ball(glow("l_clp", (1, .62, .20), 4.), E, (1.46, 0, .80), (.05, .05, .07))
    return E


def reeds(n=60, box_=((-4, 4), (2, 6)), z=0., seed=1, h=(.6, 1.5), gap=1.):
    """Reeds and cat-tails."""
    q = random.Random(seed)
    g, g2, br = mat("l_rd", (.055, .150, .035), .7), mat("l_rd2", (.13, .20, .040), .7), mat("l_ct", (.20, .075, .020), .9)
    for i in range(n):
        x, y = q.uniform(*box_[0]), q.uniform(*box_[1])
        if abs(x) < gap:
            continue
        a, b, l = q.uniform(-.2, .2), q.uniform(-.12, .12), q.uniform(*h)
        K.tube("rd", [(x, y, z - .3), (x + .3 * a, y, z + .5 * l), (x + a, y + b, z + l)], .014, (g, g2)[i % 2], None, [1.2, 1, .3])
        if i % 4 == 0:
            cyl(br, None, (x + a, y + b, z + l), .032, .18, (0, a, 0))


# ---------------------------------------------------------------- the cloud with light inside
def bolt(par, a, b, seed, r=.03, m=None, n=11, amp=.4):
    """A crooked fork of light from a to b. Returns its curves."""
    q = random.Random(seed)
    a, b = np.array(a, float), np.array(b, float)
    P0 = [a + (b - a) * i / (n - 1) + (np.array((q.uniform(-1, 1), .2 * q.uniform(-1, 1), .25 * q.uniform(-1, 1))) * amp if 0 < i < n - 1 else 0) for i in range(n)]
    P_ = [P0[0]] + [q_ for i in range(1, n - 1) for q_ in (P0[i] * .93 + P0[i - 1] * .07, P0[i], P0[i] * .93 + P0[i + 1] * .07)] + [P0[-1]]
    o = [K.tube("blt", [tuple(p) for p in P_], r, m, par, [1.4, 1, .6])]
    ln = np.linalg.norm(b - a) / 9
    for j in (n // 4, n // 2, 3 * n // 4):
        c = P0[j]
        d = c + np.array((q.choice((-1, 1)) * q.uniform(.6, 1.4), 0, -q.uniform(.5, 1.3))) * ln
        k = [c + (d - c) * i / 5 + np.array((q.uniform(-1, 1), 0, q.uniform(-1, 1))) * .13 * ln for i in range(6)]
        o.append(K.tube("blt", [tuple(p) for p in k], r * .55, m, par, [1, .3]))
    return o


def cloudmat(n=7, col=(.050, .066, .050), col2=(.105, .125, .085)):
    """Dark cloud that light shines through from inside: n lamps, each a soft ball of light in world space. Returns (material, [(place node, strength node)])."""
    m = K.pbr("l_cld", col, .97, bump=.8, bscale=1.6, col2=col2, cscale=.8)
    nt = m.node_tree
    N, L_ = nt.nodes.new, nt.links.new
    pb = nt.nodes["Principled BSDF"]
    geo = N("ShaderNodeNewGeometry")
    nz = N("ShaderNodeTexNoise")
    nz.inputs["Scale"].default_value, nz.inputs["Detail"].default_value = .55, 6
    L_(geo.outputs["Position"], nz.inputs["Vector"])
    mr = N("ShaderNodeMapRange")
    mr.inputs[1].default_value, mr.inputs[2].default_value, mr.inputs[3].default_value, mr.inputs[4].default_value = .36, .66, .10, 1.35
    L_(nz.outputs[0], mr.inputs[0])
    lw = N("ShaderNodeLayerWeight")
    lw.inputs[0].default_value = .35
    fc = N("ShaderNodeMapRange")                                       # the edges of every puff stay dark: the light comes through the thin middle
    fc.inputs[1].default_value, fc.inputs[2].default_value, fc.inputs[3].default_value, fc.inputs[4].default_value = 0, .75, 1., .12
    L_(lw.outputs["Facing"], fc.inputs[0])
    out, S = None, []
    for _ in range(n):
        d = N("ShaderNodeVectorMath")
        d.operation = "DISTANCE"
        L_(geo.outputs["Position"], d.inputs[0])
        g = N("ShaderNodeMath")                                        # (d / R) squared
        g.operation = "MULTIPLY"
        L_(d.outputs["Value"], g.inputs[0])
        g.inputs[1].default_value = .3
        p = N("ShaderNodeMath")
        p.operation = "POWER"
        L_(g.outputs[0], p.inputs[0])
        p.inputs[1].default_value = 1.8
        q = N("ShaderNodeMath")                                        # exp(-..) as 2.72 ** -x
        q.operation = "MULTIPLY"
        L_(p.outputs[0], q.inputs[0])
        q.inputs[1].default_value = -1
        e = N("ShaderNodeMath")
        e.operation = "EXPONENT"
        L_(q.outputs[0], e.inputs[0])
        k = N("ShaderNodeMath")
        k.operation = "MULTIPLY"
        L_(e.outputs[0], k.inputs[0])
        k.inputs[1].default_value = 0.
        S.append((d, g, k))
        if out is None:
            out = k
        else:
            u = N("ShaderNodeMath")
            L_(out.outputs[0], u.inputs[0])
            L_(k.outputs[0], u.inputs[1])
            out = u
    x = N("ShaderNodeMath")
    x.operation = "MULTIPLY"
    L_(out.outputs[0], x.inputs[0])
    L_(mr.outputs[0], x.inputs[1])
    y = N("ShaderNodeMath")
    y.operation = "MULTIPLY"
    L_(x.outputs[0], y.inputs[0])
    L_(fc.outputs[0], y.inputs[1])
    rp = N("ShaderNodeValToRGB")                                       # weak light is amber, strong light lemon
    e = rp.color_ramp.elements
    e[0].color, e[1].color = (1, .34, .030, 1), (1, .82, .36, 1)
    e[1].position = .75
    L_(y.outputs[0], rp.inputs[0])
    L_(rp.outputs[0], pb.inputs["Emission Color"])
    L_(y.outputs[0], pb.inputs["Emission Strength"])
    return m, S


class Storm:
    """The tall cloud at the end of the lake that lights itself from inside. set(t, k): k = 0 asleep .. 1 at work; returns the brightness now (0..1).
    hits = [(second or part, bolt number)]: bolts that must come (compared with the clock given as h)."""

    def __init__(self, c=(0, 36), s=1., h=17., seed=4, base=4.2, bolts=5, watt=1., light=True, w=1.5, n=95):
        q = random.Random(seed)
        self.s, self.seed = s, seed
        x0, y0 = c
        self.M, self.S = cloudmat()
        self.B = []
        for i in range(n):
            v = q.random() ** 1.1
            wd = lerp(6.0, 3.6, min(1, v / .5)) if v < .5 else lerp(3.6, 9.0, ((v - .5) / .5) ** 1.6)
            a = q.uniform(-1, 1)
            x, z = a * wd * w, base + v * h
            r = q.uniform(1.2, 2.3) * (1.15 - .35 * abs(a)) * (1. if v < .8 else .8)
            o = K.prim("ico_sphere", "cld", self.M, None, loc=(x0 + s * x, y0 + s * (q.uniform(-1.6, 1.2) + 1.8 * abs(a)), s * z), scale=(s * r * 1.2, s * r, s * r * (.95 if v < .85 else .55)), subdivisions=4)
            self.B.append(o)
            for j in range(7):
                b1, b2 = q.uniform(-1.4, 1.4), q.uniform(-.9, 1.3)
                k = q.uniform(.24, .52)
                K.prim("ico_sphere", "cld", self.M, o, loc=(.92 * math.sin(b1) * math.cos(b2), -.92 * math.cos(b1) * math.cos(b2), .92 * math.sin(b2)), scale=(k, k, k * .92), subdivisions=3)
        self.pos = []
        for i, (d, g, k) in enumerate(self.S):
            v = (i + .5) / len(self.S)
            p = (x0 + s * w * (3.6 + 3 * v) * math.sin(2.4 * i + seed), y0 - 2.2 * s, s * (base + .8 + v * h * .92))
            d.inputs[1].default_value = p
            g.inputs[1].default_value = 1 / (s * (2.5 + 1.0 * (i % 3)))
            self.pos.append(p)
        self.m = glow("l_blt", (1, .84, .42), 0.)
        self.bl = [bolt(None, (x0 + s * q.uniform(-4.6, 4.6), y0 - 2.6 * s, s * (base + .3)), (x0 + s * q.uniform(-6, 6), y0 - 3.2 * s, .0), 31 + 7 * seed + i, .055 * s, self.m, amp=.55 * s) for i in range(bolts)]
        self.w = watt * s * s
        self.L = []
        if light:
            l = K.light("AREA", (x0, y0 - 7 * s, s * (base + 3.5)), 0, (1, .84, .50), 5. * s, (x0 * .3, 4, .5))
            l.visible_glossy = l.visible_camera = False
            self.L.append(l)

    def rnd(self, a, b):
        return (math.sin(127.1 * a + 311.7 * b + 74.7 * self.seed) * 43758.5453) % 1

    def set(self, t, k=1., hits=(), h=None, rate=1.15, base=.012):
        tot = 0.
        for i, (d, g, m) in enumerate(self.S):
            x = t * rate + self.rnd(i, 1)
            c, v = math.floor(x), x % 1
            on = self.rnd(c, i + 3) < .62 * k
            f = math.exp(-4.5 * v) * (.62 + .38 * math.sin(2 * PI * (4 + 3 * self.rnd(c, i)) * v + 1)) * (.55 + .45 * self.rnd(c, 9 + i)) if on else 0.
            tot = max(tot, f)
            m.inputs[1].default_value = base + 1.15 * f
        bf = 0.
        for j, g in enumerate(self.bl):
            q_ = 0.
            for a, n in hits:
                v = ((h if h is not None else t) - a)
                if n == j and 0 <= v < .42:
                    q_ = (1 if int(v * 26) % 2 == 0 else .35) * (1 - .5 * v / .42)
            for o in g:
                o.hide_render = q_ == 0
            bf = max(bf, q_)
        H.power(self.m, 10 * bf)
        if bf:
            for i in (0, 1, 2):
                self.S[i][2].inputs[1].default_value = max(self.S[i][2].inputs[1].default_value, 1.15 * bf)
        f = max(tot * .55, bf)
        for l in self.L:
            l.data.energy = 2200 * self.w * f
        return f


# ---------------------------------------------------------------- the floating office
def raft(loc=(0, 0, 0), w=3.6, d=2.6):
    """A raft of planks on four barrels; deck at z = .0 of its empty."""
    E = K.empty("rft", loc)
    n = int(d / .20)
    for i in range(n):
        box(O.WOOD(i % 3), E, (0, -d / 2 + .20 * (i + .5), -.03), (w + .05 * math.sin(5 * i), .188, .055))
    for a in (-1, 1):
        for b in (-1, 1):
            cyl((U.TEAL(), SAFF())[(a * b + 1) // 2], E, (a * (w / 2 - .35), b * (d / 2 - .35), -.20), .17, .50, (0, PI / 2, 0))
    return E


def desk(par=None, loc=(0, 0, 0), w=1.15):
    """The keeper's desk, top at z = .74; a green lamp."""
    E = K.empty("dsk", loc, par)
    box(O.WOOD(0), E, (0, 0, .715), (w, .58, .05))
    for a in (-1, 1):
        box(O.WOOD(1), E, (a * (w / 2 - .17), 0, .35), (.30, .52, .69))
        for j in range(3):
            box(O.WOOD(2), E, (a * (w / 2 - .17), -.268, .14 + .21 * j), (.25, .02, .17))
            ball(GOLD(), E, (a * (w / 2 - .17), -.285, .14 + .21 * j), .016)
    box(O.WOOD(1), E, (0, .22, .42), (w - .5, .03, .52))
    return E


def lamp(par, loc, watt=10):
    """A banker's lamp with a green shade."""
    E = K.empty("blm", loc, par)
    cyl(GOLD(), E, (0, 0, .012), .070, .024)
    K.tube("blm", [(0, 0, .02), (0, .02, .20), (0, -.02, .29)], .010, GOLD(), E)
    V.lathe("bls", [(.115, 0), (.105, .04), (.05, .085), (0, .09)], K.pbr("l_shd", (.015, .20, .085), .12, coat=1., emit=(.03, .42, .16), es=.25), E, sx=1.35).location = (0, -.03, .26)
    ball(glow("l_blb", (1, .74, .34), 3.5), E, (0, -.03, .275), .030)
    if watt:
        K.light("POINT", (0, -.05, .24), watt, (1, .74, .36), .05, None, E).visible_glossy = False
    return E


class Register:
    """The attendance register: a big open book that lies on z = 0. Lines on the right page fill with little zigzags: set(n lines, turn 0..1)."""

    def __init__(self, par=None, loc=(0, 0, 0), s=1., rot=0., n=9, tilt=0.):
        E = self.E = K.empty("reg", loc, par)
        E.scale, E.rotation_euler = (s,) * 3, (tilt, 0, rot)
        box(K.pbr("l_lth", (.20, .035, .012), .5, bump=.4, bscale=30, coat=.3), E, (0, 0, .012), (.82, .58, .022), bevel=.006)
        pg = K.pbr("l_pgs", (.80, .68, .42), .85, bump=.1, bscale=40)
        for q in (-1, 1):
            n_, k = 24, 2
            V_ = [(q * .385 * i / (n_ - 1), y, .030 + .030 * math.sin(PI * min(1, i / (n_ - 1) * 1.25 + .02)) ** .8) for y in (-.265, .265) for i in range(n_)]
            o = K.mesh("pg", V_, OK.grid(n_, 2), pg, E)
            o.modifiers.new("t", "SOLIDIFY").thickness = .012
        ln = mat("l_lin", (.12, .30, .20), .8)
        self.Z = []
        z_ = lambda x: .031 + .030 * math.sin(PI * min(1, abs(x) / .385 * 1.25 + .02)) ** .8
        ink = mat("l_ink", (.012, .020, .016), .5)
        for q in (-1, 1):
            for j in range(n):
                y = .215 - .052 * j
                K.tube("ln", [(q * a, y, z_(a) + .001) for a in (.03, .10, .18, .27, .36)], .0011, ln, E)
                g = K.empty("sig", (q * .24, y + .012, z_(.24) + .003), E)
                K.tube("sig", [(-.080 + .026 * i, .012 * (-1) ** i, .001) for i in range(7)], .0035, ink, g)
                K.tube("sig", [(-.170 + .02 * i, .004 * (-1) ** i, .004) for i in range(4)], .0030, ink, g)
                self.Z.append(g)
        self.leaf = K.empty("lef", (0, 0, .036), E)
        self.lo = K.mesh("lef", np.zeros((40, 3)), OK.grid(20, 2), pg, self.leaf)
        self.set(2 * n)

    def set(self, n, turn=0.):
        for i, g in enumerate(self.Z):
            g.scale = (max(.001, min(1, n - i)), 1, 1) if n > i else (.0001,) * 3
        a = PI * turn
        x = np.linspace(0, .38, 20)
        b = a + .8 * math.sin(a) * (x / .38 - .5) * (1 if turn < .5 else -1) * .6
        px, pz = np.cumsum(np.cos(b)) * .02, np.cumsum(np.sin(b)) * .02
        A.put(self.lo, np.concatenate([np.stack([px, 0 * px + y, pz + .003], -1) for y in (-.262, .262)]))
        self.leaf.scale = (1, 1, 1) if 0 < turn < 1 else (.0001,) * 3


class Clock:
    """The time clock: a wooden case with a big dial, a slot for cards and a lever. set(hour, punch)."""

    def __init__(self, par=None, loc=(0, 0, 0), s=1., rot=0.):
        E = self.E = K.empty("tcl", loc, par)
        E.scale, E.rotation_euler = (s,) * 3, (0, 0, rot)
        box(O.WOOD(1), E, (0, 0, .62), (.56, .30, 1.24), bevel=.02)
        box(O.WOOD(0), E, (0, 0, 1.27), (.66, .38, .08), bevel=.02)
        box(O.WOOD(0), E, (0, 0, .04), (.66, .38, .08), bevel=.02)
        cyl(CREAM(), E, (0, -.155, .93), .215, .03, (PI / 2, 0, 0))
        ring(GOLD(), E, (0, -.17, .93), .218, .022, (PI / 2, 0, 0))
        for i in range(12):
            a = 2 * PI * i / 12
            box(O.INK(), E, (.175 * math.sin(a), -.173, .93 + .175 * math.cos(a)), (.012 + .008 * (i % 3 == 0), .004, .035), (0, a, 0), bevel=0)
        self.h, self.m = K.empty("hh", (0, -.180, .93), E), K.empty("mh", (0, -.186, .93), E)
        box(O.INK(), self.h, (0, 0, .050), (.020, .004, .115), bevel=0)
        box(O.INK(), self.m, (0, 0, .075), (.012, .004, .165), bevel=0)
        ball(GOLD(), E, (0, -.190, .93), .016)
        box(O.INK(), E, (0, -.153, .52), (.26, .01, .030), bevel=0)
        box(GOLD(), E, (0, -.156, .52), (.32, .012, .075), bevel=.006)
        box(O.INK(), E, (0, -.164, .52), (.25, .008, .028), bevel=0)
        self.lv = K.empty("lv", (.29, -.05, .62), E)
        cyl(GOLD(), self.lv, (.06, -.06, 0), .014, .17, (PI / 2, 0, 0))
        ball(TERRA(), self.lv, (.06, -.15, 0), .034)

    def set(self, h, punch=0.):
        self.h.rotation_euler.y, self.m.rotation_euler.y = 2 * PI * (h % 12) / 12, 2 * PI * (h % 1)
        self.lv.rotation_euler.x = .6 * punch


def note(png, w=.42, h=.30, par=None, loc=(0, 0, 0), rot=(0, 0, 0)):
    """A sheet with Burghi's hand writing (img/png)."""
    return OK.sign(png, w, h, par, loc, CREAM(), rot)


def kite(png=None, s=1.):
    """A diamond kite with a tail; faces -y. Returns (E, tail curve points setter)."""
    E = K.empty("kit", (0, 0, 0))
    E.scale = (s,) * 3
    for (a, b, c), m in (((((0, 0, .5), (.38, 0, .08), (0, 0, -.55))), SAFF()), ((((0, 0, .5), (-.38, 0, .08), (0, 0, -.55))), TERRA())):
        o = K.mesh("kit", [a, b, c], [(0, 1, 2)], m, E, smooth=False)
        o.modifiers.new("t", "SOLIDIFY").thickness = .01
    K.tube("kit", [(0, -.012, .5), (0, -.012, -.55)], .010, O.WOOD(0), E)
    K.tube("kit", [(-.38, -.012, .08), (0, -.03, .10), (.38, -.012, .08)], .010, O.WOOD(0), E)
    if png:
        note(png, .34, .24, E, (0, -.06, .04))
    T_ = K.tube("ktl", [(0, 0, -.55 - .13 * i) for i in range(9)], .008, CREAM(), E)
    bw = []
    for i in range(4):
        e = K.empty("ktb", (0, 0, -.7 - .22 * i), E)
        for q in (-1, 1):
            K.prim("cone", "ktb", (U.TEAL(), SAFF())[i % 2], e, loc=(q * .045, 0, 0), rot=(0, -q * PI / 2, 0), scale=(1, .4, 1), radius1=.045, radius2=.008, depth=.08, vertices=16)
        bw.append(e)

    def f(t):
        g = lambda v: (.10 * v * math.sin(3.2 * t - 3 * v), .05 * v * math.cos(2.6 * t - 2 * v), -.55 - 1.04 * v)
        A.pts(T_, [g(i / 8) for i in range(9)])
        for i, e in enumerate(bw):
            e.location, e.rotation_euler = g((i + 1) / 4.4), (0, .5 * math.sin(3 * t - i), 0)
    return E, f


# ---------------------------------------------------------------- the suspects
def cow(loc=(0, 0, 0), rot=0., s=1.):
    """A round patchy cow with a bell, eyes that look sideways. Returns (E, head, jaw)."""
    E = K.empty("cow", loc)
    E.scale, E.rotation_euler = (s,) * 3, (0, 0, rot)
    w = K.pbr("l_cow", (.78, .66, .46), .9, bump=.3, bscale=30, col2=(.26, .090, .024), cscale=1.9)
    ball(w, E, (0, .15, .78), (.42, .66, .40))
    for a in (-.24, .24):
        for b in (-.25, .55):
            cyl(w, E, (a, b, .28), .075, .56)
            cyl(O.INK(), E, (a, b, .04), .082, .09)
    h = K.empty("cwh", (0, -.52, 1.12), E)
    ball(w, h, (0, 0, .0), (.24, .26, .25))
    mz = K.pbr("l_muz", (.62, .33, .17), .55, coat=.4)
    j = K.empty("cwj", (0, -.20, -.12), h)
    ball(mz, j, (0, 0, 0), (.19, .13, .13))
    for q in (-1, 1):
        ball(O.INK(), j, (q * .07, -.115, .03), (.022, .015, .030))
        ball(O.IVOR(), h, (q * .105, -.215, .09), (.062, .040, .075))
        e = K.tube("cwr", [(q * .20, .02, .12), (q * .34, .0, .15), (q * .42, .02, .08)], .055, w, h, [1, 1.1, .2])
        K.tube("cwn", [(q * .10, .02, .22), (q * .19, .02, .32), (q * .15, .0, .42)], .030, CREAM(), h, [1, .8, .2])
    pu = []
    for q in (-1, 1):
        pu.append(ball(O.INK(), h, (q * .105, -.250, .09), (.028, .014, .040)))
    cyl(GOLD(), E, (0, -.52, .70), .075, .11)
    ball(GOLD(), E, (0, -.52, .635), .028)
    K.tube("cwt", [(0, .80, .92), (0, .95, .70), (.05, .96, .40)], .020, w, E)
    return E, h, j, pu


def owl(par=None, loc=(0, 0, 0), s=1.):
    """A small round owl. Returns (E, head)."""
    E = K.empty("owl", loc, par)
    E.scale = (s,) * 3
    m, c = K.pbr("l_owl", (.22, .115, .035), .95, bump=.9, bscale=26, col2=(.40, .24, .085), cscale=6), K.pbr("l_owb", (.62, .46, .22), .95, bump=.6, bscale=26)
    ball(m, E, (0, 0, .20), (.16, .15, .21))
    ball(c, E, (0, -.055, .18), (.115, .105, .16))
    h = K.empty("owh", (0, 0, .40), E)
    ball(m, h, (0, 0, .04), (.165, .15, .135))
    for q in (-1, 1):
        ball(c, h, (q * .068, -.085, .045), (.078, .060, .078))
        ball(glow("l_owe", (1, .60, .06), .9), h, (q * .068, -.128, .045), (.052, .026, .052))
        ball(O.INK(), h, (q * .064, -.148, .045), (.026, .014, .028))
        K.tube("ow", [(q * .09, 0, .13), (q * .13, -.01, .22)], .035, m, h, [1, .1])
        ball(m, E, (q * .155, 0, .20), (.045, .11, .16), (0, q * .15, 0))
        ball(SAFF(), E, (q * .06, -.10, .012), (.04, .05, .018))
    K.prim("cone", "ow", SAFF(), h, loc=(0, -.155, .010), rot=(PI / 2 + .6, 0, 0), radius1=.024, radius2=.002, depth=.06, vertices=16)
    return E, h


class Swamp:
    """The first suspect: a heap of mud and moss with reeds for hair, two heavy eyes and a wide mouth that blows bubbles. set(t, look, wide, blink, open, puff)."""

    def __init__(self, loc=(0, 0, 0), s=1.):
        E = self.E = K.empty("swp", loc)
        E.scale = (s,) * 3
        n, k = 90, 46
        a, v = np.meshgrid(np.linspace(0, 2 * PI, n), np.linspace(0, 1, k))
        r = .95 * np.cos(v * PI / 2) ** .55
        z = 1.05 * np.sin(v * PI / 2)
        x, y = r * np.cos(a), .75 * r * np.sin(a)
        d = 1 + .16 * CO.noise(2.6 * x + 3, 2.6 * z + 2 * y, 3)
        self.V0 = np.stack([x * d, y * d, z * d], -1).reshape(-1, 3)
        self.o = K.mesh("swp", self.V0, OK.grid(n, k), K.pbr("l_mud", (.060, .062, .020), .35, coat=.6, bump=1.1, bscale=5, col2=(.105, .150, .030), cscale=2.2), E)
        q = random.Random(5)
        for i in range(26):
            b = q.uniform(0, 2 * PI)
            p = (.34 * math.cos(b), .30 * math.sin(b), .98)
            K.tube("swh", [p, (p[0] * 1.5, p[1] * 1.4, 1.25 + q.uniform(0, .2)), (p[0] * 2.4, p[1] * 2, 1.32 + q.uniform(-.1, .35))], .012, mat("l_swh%d" % (i % 2), ((.10, .20, .030), (.19, .24, .040))[i % 2], .8), E, [1.2, 1, .2])
        self.ey = H.Eyes(E, .86, 1.05, gap=.30, z=.62, brow=mat("l_swb", (.12, .17, .030), .9))
        self.m = K.empty("swm", (0, -.735, .34), E)
        ball(mat("l_swi", (.012, .010, .005), .5), self.m, (0, 0, 0), (.24, .07, .10))
        K.tube("swl", [(.25 * math.cos(b), -.045 - .02 * abs(math.sin(b)), .105 * math.sin(b)) for b in np.linspace(0, 2 * PI, 25)], .034, mat("l_swp2", (.085, .105, .026), .4, coat=.6), self.m)
        self.b = ball(K.pbr("l_bub", (.24, .32, .11), .05, coat=1., alpha=.34), E, (0, -.95, .34), .1)

    def set(self, t, look=(0, 0), wide=.7, blink=9., open_=.2, puff=0., sad=0.):
        br = 1 + .025 * math.sin(1.9 * t)
        self.E.scale.z = self.E.scale.x * br
        self.ey.set(look, wide, blink, sad)
        self.m.scale = (1 - .45 * puff, 1, .18 + 1.0 * max(open_, .55 * puff))
        r = .02 + .30 * puff
        self.b.scale = (r,) * 3 if 0 < puff < 1 else (.0001,) * 3
        self.b.location = (0, -.78 - r, .34 + .10 * puff)


def stoneguy(loc=(0, 0, 0), s=1., rot=0.):
    """A lump of ore with a grim face. Returns (E, Eyes)."""
    E = K.empty("sgy", loc)
    E.scale, E.rotation_euler = (s,) * 3, (0, 0, rot)
    o = K.prim("ico_sphere", "sgy", K.pbr("l_ore", (.10, .085, .045), .9, bump=1.2, bscale=3, col2=(.21, .24, .060), cscale=2.4), E, loc=(0, 0, .42), scale=(.46, .38, .44), subdivisions=5)
    q = np.random.default_rng(4)
    v = np.array([p.co for p in o.data.vertices])
    f = np.array([(1 if j else 0) for j in range(1)])                                  # noqa: F841
    N = q.normal(size=(16, 3))
    N /= np.linalg.norm(N, axis=1)[:, None]
    for n_ in N:                                                                       # cut flat faces
        d = v @ n_ - .84
        v -= np.clip(d, 0, 9)[:, None] * n_
    A.put(o, v)
    e = H.Eyes(E, .36, .62, gap=.36, z=.10, brow=mat("l_sgb", (.05, .040, .020), .9))
    for y, *_ in e.e:
        y.location.z += .46
    K.tube("sgm", [(-.12, -.355, .27), (0, -.375, .295), (.12, -.355, .27)], .016, O.INK(), E)
    return E, e


# ---------------------------------------------------------------- mountains, balloons, cup
def ridgeland(look="dsk33", k=1., s=1., c=(0, 14), n=(230, 200), snow=True):
    """A horseshoe of mountains round the lake, open to us (the sea side). The lake lies at z = 0, radius 6 s round c. Returns the lake Ocean."""
    P.air(look, k)
    x, y = np.meshgrid(np.linspace(-17, 17, n[0]), np.linspace(-13, 19, n[1]))
    r, a = np.hypot(x, y), np.arctan2(x, -y)                               # a = 0 towards us
    w = np.clip((np.abs(a) - .55) / .5, 0, 1)
    w = w * w * (3 - 2 * w)
    f = CO.noise(.30 * x, .30 * y, 4) + .5 * CO.noise(.75 * x, .75 * y, 9)
    h = -.35 + w * (1.0 + 5.2 * np.exp(-((r - 11.5) / 3.4) ** 2) * (1 + .55 * f)) * np.clip((r - 6.2) / 2.2, 0, 1) + (1 - w) * -.4
    h = h + .22 * f * np.clip((r - 6.4) / 1.5, 0, 1) * w
    m = K.pbr("l_mtn", (.17, .070, .022), .9, bump=1.2, bscale=2.2, col2=(.30, .150, .045), cscale=.55)
    o = K.mesh("mtn", np.stack([c[0] + s * x, c[1] + s * y, s * h], -1).reshape(-1, 3), OK.grid(*n), m, None)
    if snow:
        o.data.materials.append(K.pbr("l_snw", (.74, .70, .54), .8, bump=.5, bscale=3))
        top = (h + .5 * CO.noise(1.3 * x, 1.3 * y, 2)).reshape(-1)
        for p in o.data.polygons:
            if min(top[i] for i in p.vertices) > 5.2:
                p.material_index = 1
    o = U.Ocean(None, (c[0] - 40 * s, c[0] + 40 * s), (c[1] - 40 * s, c[1] + 9 * s), (150, 150), .0, 0, pw=.8)
    return o


class Wind:
    """Streams of air as smooth tapered silk threads that run along a path. set(t, k): path(v, j) -> point; trail = length of a thread in v."""

    def __init__(self, path, n=26, m=46, col=(1, .62, .16), es=1.1, r=.045, sp=.22, name="wnd", trail=.20, alpha=1.):
        self.p, self.n, self.m, self.r, self.sp, self.tr = path, n, m, r, sp, trail
        c = self.c = 8
        F = [(k * m * c + i * c + j, k * m * c + i * c + (j + 1) % c, k * m * c + (i + 1) * c + (j + 1) % c, k * m * c + (i + 1) * c + j)
             for k in range(n) for i in range(m - 1) for j in range(c)]
        mt = K.pbr(name + "%.1f%.2f" % (es, col[2]), tuple(.8 * x for x in col), .6, emit=col, es=.42 * es, alpha=alpha)
        self.o = K.mesh(name, np.zeros((n * m * c, 3)), F, mt, None)
        self.o.visible_shadow = False
        self.q = np.random.default_rng(len(name) + n).random((n, 3))
        a = np.arange(c) * 2 * PI / c
        self.ca, self.sa = np.cos(a), np.sin(a)
        s = np.linspace(0, 1, m)                                               # 0 = head
        self.w = np.minimum(1, s / .06) ** .5 * (1 - s) ** .7

    def set(self, t, k=1.):
        n, m = self.n, self.m
        P_, R_ = np.zeros((n, m, 3)), np.zeros((n, m))
        for j in range(n):
            v0 = (self.q[j, 0] + self.sp * (.7 + .6 * self.q[j, 1]) * t) % (1 + self.tr)
            v = np.clip(v0 - np.linspace(0, self.tr, m), 0, 1)
            for i in range(m):
                P_[j, i] = self.p(float(v[i]), j)
            R_[j] = self.r * k * self.w
        T_ = np.gradient(P_, axis=1)
        T_ /= np.linalg.norm(T_, axis=2, keepdims=True) + 1e-9
        up = np.where(np.abs(T_[..., 2:3]) > .9, np.array((1., 0, 0)), np.array((0, 0, 1.)))
        A_ = np.cross(T_, up)
        A_ /= np.linalg.norm(A_, axis=2, keepdims=True) + 1e-9
        B_ = np.cross(T_, A_)
        X = P_[:, :, None] + R_[:, :, None, None] * (A_[:, :, None] * self.ca[None, None, :, None] + B_[:, :, None] * self.sa[None, None, :, None])
        self.o.data.vertices.foreach_set("co", X.astype("f").reshape(-1))
        self.o.data.update()


def balloon(s=1., col=None):
    """A weather balloon with a small box of instruments on a string; the knot at (0, 0, 0)."""
    E = K.empty("bln", (0, 0, 0))
    E.scale = (s,) * 3
    V.lathe("bln", [(.03, -.02), (.02, .02), (.10, .12), (.34, .42), (.46, .78), (.42, 1.08), (.24, 1.30), (0, 1.37)], K.pbr("l_bln", col or (.84, .66, .30), .25, coat=1., sss=.2), E, n=70)
    K.tube("bls", [(0, 0, 0), (.01, 0, -.35), (0, 0, -.70)], .007, CREAM(), E)
    box(U.TEAL(), E, (0, 0, -.80), (.20, .16, .18), bevel=.02)
    ball(glow("l_led", (1, .66, .10), 3.), E, (.04, -.085, -.77), .016)
    K.tube("bla", [(.07, 0, -.71), (.09, 0, -.55)], .005, IRON(), E)
    return E


def cup(par=None, loc=(0, 0, 0), s=1.):
    """The champion's cup, .9 high."""
    E = K.empty("cup", loc, par)
    E.scale = (s,) * 3
    V.lathe("cup", [(0, .0), (.20, 0), (.20, .08), (.16, .10), (.05, .16), (.04, .30), (.10, .36), (.25, .52), (.29, .72), (.31, .88), (.29, .88), (.26, .70), (.20, .52), (0, .46)], GOLD(), E, n=80)
    for q in (-1, 1):
        K.tube("cph", [(q * .28, 0, .80), (q * .46, 0, .78), (q * .44, 0, .60), (q * .24, 0, .50)], .024, GOLD(), E)
    B = [bolt(E, (.02, -.30, .80), (-.02, -.265, .55), 3, .012, TERRA(), n=5, amp=.07)]
    return E, B


# ---------------------------------------------------------------- the two in the canoe
def pair(c, z, b, T, t, lt, x=0., y=3.4, yaw=0., zl=None, zr=None, zk=None, **k):
    """The canoe with the two in it: bow at the right."""
    s = .03 * math.sin(1.6 * t)
    c.location, c.rotation_euler = (x, y, .02 + s), (.035 * math.sin(1.2 * t), .03 * math.sin(1.05 * t), yaw)
    ca, sa = math.cos(yaw), math.sin(yaw)
    z.location = (x - .55 * ca, y - .55 * sa, .07 + s)
    zi(T, t, z, zl or RL, zr or RR, 1, **(zk or {}))
    bu(T, t, lt, b, x + .45 * ca, y + .45 * sa, k.pop("rot", -.1), z=.09 + s, **k)


def key(k=1., tgt=(0, 3.2, 1.)):
    K.light("AREA", (-2.2, -.4, 2.6), 96 * k, (1, .82, .56), 1., tgt).visible_glossy = False
    K.light("AREA", (2.6, 1.0, 1.8), 26 * k, (.50, 1, .72), 1., tgt).visible_glossy = False


def oar(par=None):
    o = K.empty("oar", (0, 0, 0), par)
    K.tube("oar", [(0, 0, 1.0), (0, 0, -.55)], .020, O.WOOD(0), o)
    ball(O.WOOD(1), o, (0, 0, -.72), (.085, .018, .20))
    return o


def hen(loc=(0, 0, 0), rot=0., s=1.):
    """A village hen; returns its empty."""
    import court as CT
    return CT.hen(loc, rot, s)["root"]
