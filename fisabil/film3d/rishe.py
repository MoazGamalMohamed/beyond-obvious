"""The kit of film 42 «لص البيض»: Rishe, the feathered dinosaur with the handbag, her nest and her chick; a tiny newspaper with a very large press.

Look: lamp gold on ink-black iron and walnut; brick desert under an apricot sky; bottle-green plaster. No light blue, no pink.
"""
import math
import random

try:
    import bpy
    import eel as E41
    import godwit as P
    import kit as K
    import lost as O
    import numpy as np
    import oklo as OK
    import rogue as U
    import taiga as A
    import villa as V
    from eel import Splash, specs                                                                     # noqa: F401
    from mathutils import Vector
    from milpa import glow
    from post import CREAM, INK, LEATHER, PAPER, TOM, hb, keylight                            # noqa: F401
    from rogue import GOLD, IRON, RL, RR, ball, box, cyl, ease, lerp, mat, ring, seg          # noqa: F401
    A.SKY.update({
        "pre42": ((.070, .052, .030), [(0, (.030, .018, .008)), (.4, (.13, .075, .028)), (1, (.040, .030, .016))], (-4, -4, 6), .8, (1, .80, .50)),
        "gob42": ((.120, .082, .048), [(0, (.24, .090, .030)), (.27, (1., .50, .14)), (.42, (.66, .46, .17)), (1, (.10, .28, .20))], (5, -3, 6), 2.6, (1, .82, .54)),
        "dus42": ((.055, .044, .030), [(0, (.060, .024, .010)), (.27, (.62, .24, .055)), (.40, (.20, .14, .060)), (1, (.012, .050, .045))], (-5, 2, 4), 1.1, (1, .74, .42)),
        "ngt42": ((.045, .048, .034), [(0, (.016, .012, .008)), (.27, (.16, .095, .030)), (.38, (.035, .060, .042)), (1, (.004, .020, .022))], (-4, -4, 6), .7, (1, .84, .52)),
        "grn42": ((.080, .084, .050), [(0, (.030, .040, .020)), (.4, (.17, .28, .13)), (1, (.06, .13, .08))], (3, -5, 6), .9, (1, .86, .60)),
        "bak42": ((.110, .080, .045), [(0, (.14, .060, .022)), (.4, (.66, .38, .13)), (1, (.34, .22, .09))], (-3, -5, 6), 1.2, (1, .82, .54))})
except ImportError:                                                 # finish.py reads scene files outside Blender
    pass
PI = math.pi


def WALN(n=0):
    return O.WOOD(n % 3)


# ---------------------------------------------------------------- the two
def ziad(loc=(0, 0, 0), rot=0.):
    """Ziad the reporter: a brick-red jumper, a mustard scarf, moss trousers."""
    z = U.ziad(loc, rot)
    for n, c, c2 in (("z_c25", (.30, .070, .032), (.22, .050, .024)), ("z_o25", (.080, .095, .040), (.058, .070, .030))):
        for m in bpy.data.materials:
            if m.name.startswith(n):
                for nd in m.node_tree.nodes:
                    if nd.type == "VALTORGB":
                        nd.color_ramp.elements[0].color, nd.color_ramp.elements[-1].color = (*c, 1), (*c2, 1)
                i = m.node_tree.nodes["Principled BSDF"].inputs["Base Color"]
                if not i.is_linked:
                    i.default_value = (*c, 1)
    return z


def burghi(visor=True, bow=True):
    """Burghi, editor in chief: a green eyeshade with a leather band, a pencil behind the ear, a tomato bow tie."""
    b = P.burghi(cap=False, pillow=False)
    H_, B = bpy.data.objects["b_head"], bpy.data.objects["b_body"]
    if visor:
        h = K.empty("vis", (0, .05, .325), H_)
        h.rotation_euler = (-.24, 0, 0)
        V.lathe("vis", [(.268, -.025), (.280, -.025), (.280, .035), (.268, .035)], LEATHER(), h, n=60, sy=1.08)
        g = K.pbr("v_shd", (.045, .24, .080), .12, coat=1., alpha=.90)
        a, c = np.meshgrid(np.linspace(-1.35, 1.35, 30), np.linspace(0, 1, 8))
        r = .275 + .23 * c * np.cos(a * .95).clip(0, 1) ** .5
        K.mesh("vis", np.stack([r * np.sin(a), -1.08 * r * np.cos(a), .010 - .075 * c], -1).reshape(-1, 3), OK.grid(30, 8), g, h).modifiers.new("s", "SOLIDIFY").thickness = .012
        cyl(U.SAFF(), h, (.300, -.02, .0), .013, .30, (PI / 2 - .25, 0, .1))
        K.prim("cone", "vis", INK(), h, loc=(.285, -.170, .037), rot=(PI / 2 + PI - .25 + PI, 0, .1), radius1=.013, radius2=.002, depth=.03, vertices=12)
    if bow:
        for s in (-1, 1):
            ball(TOM(), B, (s * .075, -.185, .420), (.070, .030, .048), (0, s * .15, 0))
        ball(mat("v_kn", (.42, .050, .020), .7), B, (0, -.205, .420), (.024, .022, .028))
    return b


# ---------------------------------------------------------------- the dinosaur
def FEA(n=0):
    return mat("v_fe%d" % (n % 4), ((.44, .20, .050), (.66, .44, .12), (.17, .10, .042), (.060, .19, .090))[n % 4], .9, bump=.6, bscale=30, sss=.05)


def BODY():
    return K.pbr("v_bod", (.44, .205, .055), .92, bump=1.2, bscale=20, col2=(.27, .125, .042), cscale=3.)


def SKIN():
    return K.pbr("v_ski", (.58, .42, .17), .5, coat=.4, bump=.4, bscale=30)


def TEAL(n=0):
    """The green that leans to blue: the shell of her eggs."""
    return K.pbr("v_egg%d" % n, ((.040, .185, .140), (.060, .24, .165), (.030, .145, .120))[n % 3], .45, bump=.35, bscale=34, coat=.35, col2=((.075, .26, .180), (.090, .30, .19), (.055, .20, .155))[n % 3], cscale=4.)


class Rishe:
    """The lady with the handbag, about 1.5 high, faces us at yaw 0. put(...) every frame:
    loc, yaw, crouch 0..1 (1 = sits on a nest), head (dx, dy, dz), look, wide, blink, brow, jaw 0..1, wing 0 folded .. 1 spread, lift (wings up), fan 0..1, step (phase of a walk) or None, tilt, nod, turn (head), bag."""

    def __init__(self, bag=True, s=1., name="rsh", crest=None, tache=False, neck=(.045, .19, .095)):
        self.n = name
        self.E = K.empty(name, (0, 0, 0))
        self.E.scale = (s,) * 3
        E, fm, sk = self.E, BODY(), SKIN()
        nm = K.pbr("v_nk" + name, neck, .9, bump=1., bscale=22, col2=tuple(1.7 * q for q in neck), cscale=3.)
        self.B = K.empty(name + "b", (0, 0, 0), E)
        ball(fm, self.B, (0, .10, 0), (.25, .37, .245), (.18, 0, 0))
        ball(FEA(1), self.B, (0, -.12, -.03), (.185, .20, .19))
        for i in range(26):                                                              # a coat of short feathers
            a, q = 2.4 * i, i / 25
            ball(FEA((i * 3) % 3), self.B, (.225 * math.cos(a) * (1 - .3 * q), -.16 + .58 * q, .225 * math.sin(a) * (1 - .25 * q)), (.050, .10, .018), (.35, 0, 0))
        self.N = K.tube(name + "n", [(0, 0, 0)] * 8, .115, nm, E, [1.35, 1.2, 1.05, .95, .88, .84, .84, .9])
        H_ = self.H = K.empty(name + "h", (0, 0, 0), E)
        ball(sk, H_, (0, 0, 0), (.150, .185, .150))
        ball(nm, H_, (0, .07, .01), (.146, .15, .146))
        for s_ in (-1, 1):
            ball(sk, H_, (s_ * .06, -.13, -.055), (.085, .10, .070))
        self.up = V.lathe(name + "k", [(0, 0), (.040, .012), (.082, .060), (.100, .125), (.080, .17)], INK(), H_, n=30, sx=.85, sy=1.)
        self.up.location, self.up.rotation_euler = (0, -.292, -.110), (-.95, 0, 0)
        self.J = K.empty(name + "j", (0, -.12, -.095), H_)
        ball(INK(), self.J, (0, -.085, -.018), (.060, .085, .028), (.10, 0, 0))
        V.lathe(name + "c", [(0, .25), (.045, .235), (.095, .13), (.125, 0)], crest or TOM(), H_, n=40, sx=.40, sy=1.35).location = (0, .0, .095)
        self.ey = []
        for s_ in (-1, 1):
            w = ball(CREAM(), H_, (s_ * .105, -.110, .050), (.066, .062, .078))
            p = ball(INK(), H_, (0, 0, 0), .03)
            g = ball(K.pbr("v_gl", (1, 1, .92), .1, emit=(1, 1, .9), es=1.), H_, (0, 0, 0), .008)
            li = ball(nm, H_, (s_ * .105, -.106, .054), (.072, .068, .084))
            br = hb(INK(), H_, (0, 0, 0), (.050, .010, .011), bevel=.005)
            self.ey.append((s_, w, p, g, li, br))
        if tache:
            for s_ in (-1, 1):
                K.tube(name + "t", [(s_ * .01, -.335, -.10), (s_ * .07, -.33, -.085), (s_ * .13, -.31, -.105), (s_ * .17, -.29, -.06)], .024, INK(), H_, [1.2, 1.2, .8, .2])
        self.L = []
        for s_ in (-1, 1):
            t_ = K.tube(name + "g", [(0, 0, 0)] * 5, .075, fm, E, [1.35, 1.15, .7, .48, .42])
            sh = K.tube(name + "g", [(0, 0, 0)] * 4, .036, sk, E, [1., .95, .9, 1.])
            F = K.empty(name + "f", (0, 0, 0), E)
            for a in (-.45, 0, .45):
                K.tube(name + "f", [(0, .02, .02), (.06 * math.sin(a), -.07, .026), (.13 * math.sin(a), -.16, .012)], .023, sk, F, [1.1, 1., .7])
                ball(INK(), F, (.142 * math.sin(a), -.178, .010), (.012, .026, .012), (0, 0, a))
            self.L.append((s_, t_, sh, F))
        self.W = []
        for s_ in (-1, 1):
            w = K.empty(name + "w", (0, 0, 0), E)
            w.rotation_mode = "YXZ"
            K.tube(name + "w", [(0, 0, 0), (s_ * .24, -.02, .02), (s_ * .50, -.04, -.01)], .052, fm, w, [1.3, 1., .6])
            for i in range(13):
                f = i / 12
                ball(FEA(i), w, (s_ * (.04 + .54 * f), .02 - .010 * (i % 2), -.12 - .06 * math.sin(PI * f)), (.052, .016, .15 + .11 * math.sin(PI * (.15 + .7 * f))), (0, -s_ * (.05 + .62 * f), 0))
            for a in (-.3, .1):
                K.tube(name + "w", [(s_ * .50, -.04, -.01), (s_ * .57, -.10, -.01 + .05 * a), (s_ * .60, -.15, -.05 + .1 * a)], .013, sk, w, [1.1, 1., .5])
            self.W.append((s_, w))
        self.T = K.tube(name + "l", [(0, 0, 0)] * 6, .12, fm, E, [1.5, 1.2, .95, .75, .6, .5])
        self.fan = []
        for i in range(11):
            f = K.empty(name + "q", (0, 0, 0), E)
            ball(FEA((3, 1, 0)[i % 3]), f, (0, .0, .24), (.062, .013, .22))
            ball(FEA(1 if i % 3 != 1 else 2), f, (0, -.010, .38), (.038, .010, .055))
            self.fan.append(f)
        self.bag = None
        if bag:
            G_ = self.bag = K.empty(name + "g0", (0, 0, 0), E)
            handbag(G_)

    def put(self, t, loc=(0, 3, 0), yaw=0., crouch=0., head=(0, 0, 0), look=(0, 0), wide=.7, blink=9., brow=0., jaw=0., wing=0., lift=0., fan=0., step=None, tilt=0., nod=0., turn=0., lean=0., wing2=None):
        E = self.E
        E.location, E.rotation_euler = loc, (0, lean, yaw)
        ph = step if step is not None else 0.
        go = step is not None
        br = .008 * math.sin(2.1 * t)
        bz = lerp(.66, .24, crouch) + br + (.022 * abs(math.sin(ph)) if go else 0)
        self.B.location = (.018 * math.sin(ph) if go else 0, 0, bz)
        self.B.rotation_euler = (lerp(.0, -.05, crouch), 0, 0)
        hx, hy, hz = head
        bob = .035 * math.sin(2 * ph) if go else 0
        hd = Vector((hx, -.36 + hy + bob, bz + lerp(.70, .62, crouch) + hz + br))
        nb = Vector((0, -.16, bz + .10))
        A.pts(self.N, [tuple(nb.lerp(hd, j / 7) + Vector((0, (.10 - .20 * (j / 7)) * math.sin(PI * j / 7), .02 * math.sin(PI * j / 7)))) for j in range(8)])
        self.H.location, self.H.rotation_euler = hd, (nod, tilt, turn)
        self.J.rotation_euler.x = .55 * jaw
        sq = .06 if blink % 3.1 < .12 else 1.
        for s_, w, p, g, li, b_ in self.ey:
            k = .85 + .22 * wide
            w.scale = (.066 * k, .062, .078 * k)
            p.location = (s_ * .105 + .026 * look[0], -.158 - .006 * k, .050 + .026 * look[1])
            p.scale = (.026 + .004 * wide, .018, (.034 + .004 * wide) * max(.12, sq))
            g.location = (p.location.x - .010, -.178, p.location.z + .014)
            g.scale = (.008 * (sq > .5) + .0001,) * 3
            d = 1 - sq
            li.location = (s_ * .105, -.106 - .010 * d, .054 + (.040 * (1 - .55 * wide)) * (1 - d))
            li.scale = (.071 * k, .062 + .012 * d, .080 * k)
            li.location.y += .022 * (1 - d) * (.4 + wide)
            b_.location, b_.rotation_euler = (s_ * .105, -.158, .142 + .022 * wide + .012 * max(0, brow)), (0, s_ * .42 * brow, 0)
        for s_, th, sh, F in self.L:
            q = ph + (PI if s_ > 0 else 0)
            fy = lerp(.06, -.12, crouch) + (.20 * math.cos(q) if go else 0)
            fz = .10 * max(0, math.sin(q)) if go else 0.
            hip, ank = Vector((s_ * .13, .10, bz - .06)), Vector((s_ * lerp(.15, .24, crouch), fy + .05, .15 * (1 - .6 * crouch) + fz))
            kn = hip.lerp(ank, .5) + Vector((s_ * (.02 + .12 * crouch), -.16 - .06 * crouch, .08 * (1 - crouch)))
            A.pts(th, [hip.lerp(kn, 0), hip.lerp(kn, .5) + Vector((0, -.02, 0)), kn, kn.lerp(ank, .5), ank])
            ft = Vector((ank.x, fy - .02, fz + .02))
            A.pts(sh, [kn.lerp(ank, .8), ank, ank.lerp(ft, .5), ft])
            F.location, F.rotation_euler = ft, (.35 * fz / .1 if go else 0, 0, s_ * -.12)
        for s_, w in self.W:
            k = wing if (wing2 is None or s_ < 0) else wing2
            w.location = (s_ * .20, -.08, bz + .13)
            w.rotation_euler = (0, s_ * (lerp(1.12, .10, k) - .85 * lift * (k > .01) + .03 * math.sin(2 * t + s_)), -s_ * lerp(-.45, .10, k))
            w.scale = (lerp(.80, 1., k),) * 3
        tb = Vector((0, .40, bz + .02))
        tp = Vector((.06 * math.sin(1.7 * t), lerp(.95, .62, fan), bz + lerp(.12, .46, fan)))
        A.pts(self.T, [tuple(tb.lerp(tp, j / 5) + Vector((0, 0, -.05 * math.sin(PI * j / 5)))) for j in range(6)])
        for i, f in enumerate(self.fan):
            a = (i - 5) / 5
            f.location = tp + Vector((0, .01 * (i % 3), 0))
            f.rotation_euler = (lerp(-1.25, -.10, fan), a * lerp(.35, 1.25, fan) + .04 * math.sin(3 * t + i), 0)
            f.scale = (1, 1, lerp(.8, 1.15, fan))
        if self.bag:
            s_, w = self.W[0]
            an = lerp(1.12, .10, wing)
            q = lerp(.80, 1., wing) * .50
            self.bag.location = (-.20 - q * math.cos(an) * .92, -.24, bz + .10 - q * math.sin(an) + .85 * lift * .4)
            self.bag.rotation_euler = (0, .08 * math.sin(2.3 * t), 0)

    def beak(self):
        """The tip of the beak in the world."""
        bpy.context.view_layer.update()
        return self.H.matrix_world @ Vector((0, -.32, -.08))


def handbag(par=None, loc=(0, 0, 0), s=1.):
    """A stiff old handbag; its origin is where it is held. Returns (E, lid)."""
    E = K.empty("hbg", loc, par)
    E.scale = (s,) * 3
    m = K.pbr("v_bag", (.32, .055, .025), .45, bump=.5, bscale=40, coat=.4)
    v, F = [], []
    for z, w, d in ((-.42, .155, .080), (-.40, .165, .088), (-.24, .150, .070), (-.17, .125, .035)):
        v += [(-w, -d, z), (w, -d, z), (w, d, z), (-w, d, z)]
    for r in range(3):
        F += [(4 * r + i, 4 * r + (i + 1) % 4, 4 * r + 4 + (i + 1) % 4, 4 * r + 4 + i) for i in range(4)]
    F.append((3, 2, 1, 0))
    o = K.mesh("hbg", v, F, m, E, smooth=False)
    o.modifiers.new("b", "BEVEL").width = .018
    lid = K.empty("hbl", (0, .035, -.17), E)
    hb(O.BRASS(), lid, (0, -.035, .008), (.130, .040, .012), bevel=.006)
    for q in (-.016, .016):
        ball(O.BRASS(), lid, (q, -.078, .020), .015)
    K.tube("hbg", [(-.10, -.01, -.17), (-.09, -.01, -.06), (-.04, 0, .0), (.04, 0, .0), (.09, -.01, -.06), (.10, -.01, -.17)], .013, LEATHER(), E)
    return E, lid


# ---------------------------------------------------------------- eggs, nest, chick
def egg(par=None, loc=(0, 0, 0), s=1., rot=(0, 0, 0), n=0, m=None):
    """A long egg with fine ribs; it stands upright at rot 0. One of hers is .18 long: s = 1 is that size."""
    E = K.empty("egg", loc, par)
    E.scale, E.rotation_euler = (s,) * 3, rot
    a, c = np.meshgrid(np.linspace(0, 2 * PI, 49), np.linspace(0, 1, 40))
    z = -.09 * np.cos(PI * c)
    r = .041 * np.sin(PI * c) ** .72 * (1 - .10 * np.cos(PI * c) * -1)
    r = r * (1 + .012 * np.sin(24 * a) * np.sin(PI * c))
    K.mesh("egg", np.stack([r * np.cos(a), r * np.sin(a), z], -1).reshape(-1, 3), OK.grid(49, 40), m or TEAL(n), E)
    return E


class Nest:
    """A ring of eggs in a rim of sand with an empty heart. .eggs = the list of empties; s = 1 fits Rishe (egg ring about 1 m wide)."""

    def __init__(self, loc=(0, 3, 0), n=16, r=.46, s=1., rows=2, es=1.55, m=None, col=((.40, .165, .055), (.52, .24, .080)), par=None):
        self.E = K.empty("nst", loc, par)
        self.E.scale = (s,) * 3
        V.lathe("nst", [(0, .015), (r - .16, .03), (r + .02, .06), (r + .20, .15), (r + .36, .09), (r + .56, 0)], K.pbr("v_nst", col[0], .95, bump=1., bscale=14, col2=col[1], cscale=2.), self.E, n=80)
        self.eggs = []
        for q in range(rows):
            k = n // rows
            for i in range(k):
                a = 2 * PI * (i + .5 * q) / k
                rr = r + .085 * q
                e = egg(self.E, (rr * math.cos(a), rr * math.sin(a), .13 + .055 * q), es, (0, 0, 0), i + q, m)
                e.rotation_mode = "ZYX"
                e.rotation_euler = (0, 1.05 - .15 * q, a)
                self.eggs.append(e)


class Chick:
    """A chick as big as a fist, all fluff and beak. put(loc, yaw, t, look, wide, blink, jaw, hop, turn)."""

    def __init__(self, s=1., name="chk", shell=False):
        E = self.E = K.empty(name, (0, 0, 0))
        E.scale = (s,) * 3
        fm = K.pbr("v_chk", (.70, .46, .13), .95, bump=1.4, bscale=26, col2=(.52, .30, .080), cscale=4.)
        ball(fm, E, (0, .02, .10), (.105, .115, .10))
        r = random.Random(4)
        for i in range(30):
            a, q = 2.4 * i, r.uniform(-.7, .95)
            c = math.sqrt(1 - q * q)
            ball(fm, E, (.10 * c * math.cos(a), .02 + .11 * c * math.sin(a), .10 + .095 * q), (.020, .020, .032), (q - 1.2, 0, a + PI / 2))
        H_ = self.H = K.empty(name + "h", (0, -.045, .235), E)
        ball(fm, H_, (0, 0, 0), (.090, .088, .084))
        for a in (-.4, 0, .4):
            ball(TOM() if a == 0 else fm, H_, (.03 * a, .02, .085), (.012, .014, .040), (-.3, a, 0))
        V.lathe(name, [(0, 0), (.020, .008), (.040, .035), (.038, .070)], INK(), H_, n=24).location = (0, 0, 0)
        k = H_.children[-1]
        k.location, k.rotation_euler = (0, -.135, -.045), (-1.15, 0, 0)
        self.J = K.empty(name + "j", (0, -.065, -.030), H_)
        ball(INK(), self.J, (0, -.030, -.010), (.026, .036, .012))
        self.ey = []
        for s_ in (-1, 1):
            w = ball(CREAM(), H_, (s_ * .048, -.062, .020), .036)
            p = ball(INK(), H_, (0, 0, 0), .016)
            self.ey.append((s_, w, p))
            ball(fm, E, (s_ * .10, .0, .11), (.020, .055, .035), (.2, 0, s_ * .3))
            for a in (-.4, 0, .4):
                K.tube(name + "f", [(s_ * .045, .0, .035), (s_ * .045, -.01, .010), (s_ * .045 + .045 * math.sin(a), -.065, .008)], .008, SKIN(), E)
        self.S = None
        if shell:
            self.S = K.mesh(name + "s", *_half(), TEAL(1), H_)
            self.S.location = (0, .01, .045)

    def put(self, loc=(0, 3, 0), yaw=0., t=0., look=(0, 0), wide=1., blink=9., jaw=0., hop=0., turn=0., tilt=0., nod=0., k=1.):
        self.E.location = (loc[0], loc[1], loc[2] + .06 * abs(math.sin(hop)))
        self.E.rotation_euler = (0, 0, yaw)
        self.H.rotation_euler = (nod, tilt, turn)
        self.J.rotation_euler.x = .75 * jaw
        sq = .08 if blink % 2.7 < .12 else 1.
        for s_, w, p in self.ey:
            w.scale = (.036 * (.85 + .2 * wide),) * 2 + (.036 * (.85 + .2 * wide) * max(.2, sq),)
            p.location = (s_ * .048 + .012 * look[0], -.090 - .004 * wide, .020 + .012 * look[1])
            p.scale = (.016, .012, .019 * sq)


def _half(r=.092, h=.075, n=25):
    """Half an egg shell with a zigzag edge, as a hat."""
    v, f = [], []
    for j in range(9):
        q = j / 8 * PI / 2
        for i in range(n):
            a = 2 * PI * i / (n - 1)
            z = h * math.sin(q) if j else (.018 if i % 2 else -.014)
            v.append((r * math.cos(q) * math.cos(a), r * math.cos(q) * math.sin(a), z))
    for j in range(8):
        for i in range(n - 1):
            f.append((j * n + i, j * n + i + 1, (j + 1) * n + i + 1, (j + 1) * n + i))
    return v, f


# ---------------------------------------------------------------- the newspaper
def page(par=None, loc=(0, 0, 0), s=1., rot=(0, 0, 0), kind="thief", old=False):
    """A front page, .60 x .80: a headline of thick strokes, a picture (thief: a dinosaur with a mask and an egg; nest: a dinosaur on a ring; heart), columns. Faces us (-y)."""
    E = K.empty("pag", loc, par)
    E.scale, E.rotation_euler = (s,) * 3, rot
    hb(mat("v_old", (.56, .42, .18), .95, bump=.5, bscale=20) if old else CREAM(), E, (0, 0, 0), (.30, .004, .40), bevel=.002)
    k = lambda m, x, z, w, h, r=0.: hb(m, E, (x, -.0065, z), (w, .0015, h), (0, r, 0), bevel=0)
    r = random.Random(3)
    x = -.25
    while x < .24:                                                                      # the headline: thick strokes
        w = r.uniform(.028, .060)
        k(INK(), min(x + w, .25 - w / 2), .325, w * .8, .028)
        x += 2 * w + .012
    for q, z in enumerate((.262, .250)):
        k(TOM() if q == 0 else INK(), 0, z, .265, .003)
    k(mat("v_pic", (.62, .44, .15) if kind == "thief" else (.10, .24, .13), .9), 0, .09, .200, .135)
    d = lambda m, x, z, a, b_, an=0.: ball(m, E, (x, -.010, z), (a, .004, b_), (0, an, 0))
    if kind == "thief":
        d(BODY(), .02, .055, .075, .055)
        d(BODY(), -.045, .115, .022, .060, -.4)
        d(BODY(), -.070, .165, .036, .030)
        k(INK(), -.075, .172, .042, .010)
        d(TOM(), -.055, .200, .014, .024)
        d(BODY(), .125, .075, .070, .016, -.3)
        for q in (-.01, .05):
            k(BODY(), q, -.015, .008, .035)
        d(TEAL(1), -.115, .075, .022, .032)
        d(TEAL(1), .02, .100, .030, .018)
    elif kind == "nest":
        d(BODY(), .0, .080, .095, .050)
        d(BODY(), .0, .145, .020, .050)
        d(BODY(), .0, .190, .034, .028)
        d(TOM(), .0, .218, .014, .020)
        for q in range(7):
            d(TEAL(q), -.135 + .045 * q, .022 + .010 * abs(q - 3) * .5, .017, .027)
        for q in (-1, 1):
            d(FEA(1), q * .115, .066, .055, .022, q * .45)
    for c in range(3):
        for j in range(9):
            k(INK(), -.177 + .177 * c - (.02 if j == 8 else 0), -.085 - .030 * j, .072 if j < 8 else .045, .0045)
    return E


class Press:
    """The big press: a black iron frame, two brass drums, a flywheel, belts, and paper that runs through. set(a, out): a = angle, out = length of paper."""

    def __init__(self, loc=(0, 5, 0), s=1., par=None):
        E = self.E = K.empty("prs", loc, par)
        E.scale = (s,) * 3
        ir = K.pbr("v_irn", (.022, .032, .026), .38, metal=.75, bump=.25, bscale=20, coat=.3)
        for x in (-1, 1):
            hb(ir, E, (x * 1.15, 0, .95), (.10, .55, .95), bevel=.05)
            hb(O.BRASS(), E, (x * 1.15, -.56, 1.0), (.055, .02, .60), bevel=.01)
            ball(O.BRASS(), E, (x * 1.15, -.15, 2.02), .13)
            hb(ir, E, (x * 1.15, 0, .06), (.20, .72, .06), bevel=.03)
        hb(ir, E, (0, .1, 1.95), (1.2, .22, .08), bevel=.04)
        self.D = []
        for z, r, y, d in ((1.38, .34, -.05, 1), (.70, .30, -.10, -1), (1.02, .11, -.42, 1)):
            R_ = K.empty("prr", (0, y, z), E)
            cyl(O.BRASS() if d > 0 else ir, R_, (0, 0, 0), r, 2.1, (0, PI / 2, 0), 60)
            for i in range(10 if r > .2 else 0):
                q = 2 * PI * i / 10
                hb(INK() if d > 0 else O.BRASS(), R_, (0, r * math.cos(q), r * math.sin(q)), (.98, .018, .012), (q, 0, 0), bevel=.004)
            self.D.append((R_, d * .3 / r))
        self.F = K.empty("prf", (1.42, -.05, 1.15), E)
        ring(TOM(), self.F, (0, 0, 0), .62, .050, (0, PI / 2, 0))
        cyl(O.BRASS(), self.F, (0, 0, 0), .10, .18, (0, PI / 2, 0))
        for i in range(6):
            cyl(TOM(), self.F, (0, 0, 0), .026, 1.22, (PI * i / 6 * 1., 0, 0))
        self.pap = K.mesh("prp", np.zeros((60 * 2, 3)), OK.grid(2, 60), CREAM(), E)
        self.P = [page(E, (0, 0, 0), .72, kind="nest") for _ in range(4)]
        self.y0 = -.45

    def set(self, a, out=1., pages=True, kindshow=True):
        for R_, k in self.D:
            R_.rotation_euler.x = a * k
        self.F.rotation_euler.x = -a * .55
        s = np.linspace(0, 1, 60)
        y = -.42 - 1.0 * s * out
        z = .92 - .50 * (s * out) ** 1.6 + .012 * np.sin(20 * s - 4 * a)
        A.put(self.pap, np.stack([np.stack([np.full(60, -.72), y, z], -1), np.stack([np.full(60, .72), y, z], -1)], 1).reshape(-1, 3))
        for i, p in enumerate(self.P):
            f = (i / 4 + .10 * a) % 1
            q = f * out
            p.location = (-.36 + .72 * (i % 2), -.42 - 1.0 * q - .02, .93 - .50 * q ** 1.6 + .012)
            p.rotation_euler = (-PI / 2 + .75 * q, 0, 0)
            p.scale = ((.55 if pages and .06 < f < .93 else .0001),) * 3


def newsroom(k=1., press=True, y=6.3, w=6.5, h=3.5, look="pre42"):
    """The printing house by night: walnut and bottle-green plaster, shelves of type, hanging pages, lamps. Returns the press (or None)."""
    P.air(look, .8 * k)
    fl = K.pbr("v_flo", (.17, .080, .030), .55, bump=.4, bscale=6, coat=.35, col2=(.11, .052, .022), cscale=1.5)
    for i in range(-14, 15):
        hb(fl, None, (.5 * i, 2.5, -.03), (.243, 6.5, .03), bevel=.006)
    hb(mat("v_wal", (.052, .105, .058), .9, bump=.35, bscale=5, col2=(.040, .082, .046)), None, (0, y + .1, h / 2), (w, .1, h / 2), bevel=0)
    hb(WALN(0), None, (0, y - .05, .55), (w, .06, .55), bevel=.01)
    hb(WALN(1), None, (0, y - .10, 1.13), (w, .09, .035), bevel=.01)
    for s in (-1, 1):                                                                   # cabinets of type
        for i in range(5):
            for j in range(9):
                hb(WALN((i + j) % 3), None, (s * (2.6 + .62 * i), y - .45, .16 + .235 * j), (.295, .30, .105), bevel=.012)
                ball(O.BRASS(), None, (s * (2.6 + .62 * i), y - .77, .16 + .235 * j), (.045, .022, .018))
    K.tube("lin", [(-5.5 + 1.1 * i, y - .9, 3.02 - .10 * math.sin(PI * ((i * .5) % 1))) for i in range(11)], .008, INK(), None)
    for x, y_, q in ((-1.9, 2.3, 1.), (1.9, 2.3, 1.), (0, 4.0, .8)):
        lamp(x, y_, 2.62, 46 * k * q)
    if press:
        return Press((0, y - 1.2, 0), 1.05)
    return None


def lamp(x, y, z, watt=40, s=1.):
    """A green enamel shade on a cord with a warm bulb."""
    cyl(INK(), None, (x, y, z + 1.2), .008, 2.3)
    V.lathe("shd", [(.03, .16), (.07, .14), (.24, .02), (.26, 0), (.235, .008), (.06, .12)], K.pbr("v_ena", (.030, .16, .070), .25, coat=1.), None, n=50).location = (x, y, z)
    ball(glow("v_blb", (1, .66, .26), 5.), None, (x, y, z + .02), .055)
    K.light("SPOT", (x, y, z), watt * 6, (1, .76, .42), .15, (x, y + .01, 0), angle=125, blend=.8).visible_glossy = False


def desk(loc=(0, 2.4, 0), w=.95, rot=0.):
    """The editor's desk: walnut, a green leather top, an inkwell, a bell, a stack of proofs."""
    E = K.empty("dsk", loc)
    E.rotation_euler = (0, 0, rot)
    hb(WALN(0), E, (0, 0, .70), (w, .42, .035), bevel=.012)
    hb(mat("v_lth", (.030, .110, .055), .6, bump=.3, bscale=40), E, (0, -.02, .738), (w - .10, .34, .004), bevel=.002)
    for s in (-1, 1):
        hb(WALN(1), E, (s * (w - .22), .02, .34), (.20, .36, .34), bevel=.012)
        for j in range(3):
            hb(WALN(2), E, (s * (w - .22), -.345, .13 + .20 * j), (.17, .012, .085), bevel=.008)
            ball(O.BRASS(), E, (s * (w - .22), -.365, .13 + .20 * j), .016)
    V.lathe("ink", [(0, 0), (.05, 0), (.055, .03), (.03, .055), (.03, .07), (.02, .07)], K.pbr("v_iw", (.03, .09, .06), .1, coat=1.), E, n=30).location = (w - .22, .16, .742)
    V.lathe("bel", [(0, .055), (.03, .05), (.05, .02), (.055, 0)], O.BRASS(), E, n=30).location = (-w + .24, .14, .742)
    return E


# ---------------------------------------------------------------- the desert
def gobi(k=1., look="gob42", cliffs=True, tgt=(0, 3, 1.), flat=6.5, col=((.46, .175, .055), (.58, .27, .085)), seed=2):
    """Red sand with ripples and burning cliffs."""
    P.air(look, k, tgt)
    a, c = np.meshgrid(np.linspace(-40, 40, 170), np.linspace(-4, 60, 170))
    z = .20 * np.sin(.55 * a + .25 * c) * np.clip((c - flat) / 4, 0, 1) + 1.2 * np.clip((c - flat - 5) / 14, 0, 1) * (1 + np.sin(.33 * a + .1 * c)) + .010 * np.sin(11 * c + 2.2 * np.sin(1.3 * a)) * np.clip((16 - c) / 8, 0, 1)
    m = K.pbr("v_san", col[0], .95, bump=.5, bscale=18, col2=col[1], cscale=.8)
    K.mesh("san", np.stack([a, c, z], -1).reshape(-1, 3), OK.grid(170, 170), m, None)
    if cliffs:
        r = np.random.default_rng(seed)
        cm = K.pbr("v_cli", (.52, .165, .045), .95, bump=1., bscale=4, col2=(.66, .33, .11), cscale=1.4)
        for i in range(9):
            x, w, h = -26 + 6.4 * i + r.uniform(-1, 1), r.uniform(3.2, 5.), r.uniform(2.6, 5.6)
            g, q = np.meshgrid(np.linspace(0, 2 * PI, 60), np.linspace(0, 1, 26))
            rr = 1 - .24 * q + .07 * np.sin(7 * g + i) * (1 - .5 * q) + .035 * np.sign(np.sin(22 * q))
            o = K.mesh("cli", np.stack([x + w * rr * np.cos(g), 33 + 1.4 * w * rr * np.sin(g) * .6, h * q ** .8], -1).reshape(-1, 3), OK.grid(60, 26), cm, None)
            V.lathe("cap", [(0, h), (.76 * w, h - .02)], cm, None, n=40, sy=.84).location = (x, 33, 0)
            del o
    return m


def num(txt, size=.4, par=None, loc=(0, 0, 0), m=None):
    return U.number(txt, size, m or O.BRASS(), par, loc)


def dust(n=160, seed=3, box_=((-5, 5), (1, 9), (0, 3)), col=(.80, .52, .22), es=.25, r=.010):
    """Golden dust in the light. Returns f(t, v)."""
    import nerves as W
    D = W.Dots(n, col, es, "v_dst")
    q = np.random.default_rng(seed).random((n, 4))
    lo, hi = np.array([b[0] for b in box_]), np.array([b[1] for b in box_])

    def f(t, v=(.05, 0, .02)):
        p = (q[:, :3] + np.array(v)[None] * t * (.5 + q[:, 3:]) / (hi - lo) * 3) % 1
        D.set(lo + p * (hi - lo) + .05 * np.sin(1.1 * t + 9 * q[:, :3]), r * (.4 + q[:, 3]))
    return f


class Car:
    """An open touring car of the twenties, 2.6 long, drives to the left at yaw 0. set(loc, yaw, a, t): a = wheel angle."""

    def __init__(self, s=1., c=0, load=True, name="car"):
        E = self.E = K.empty(name, (0, 0, 0))
        E.scale = (s,) * 3
        m = K.pbr("v_car%d" % c, ((.10, .16, .070), (.34, .20, .070), (.24, .060, .030))[c % 3], .4, coat=.5, bump=.2, bscale=12)
        self.C = K.empty(name, (0, 0, 0), E)
        C = self.C
        hb(m, C, (.35, 0, .62), (.85, .42, .16), bevel=.05)
        hb(m, C, (-.85, 0, .70), (.42, .30, .20), bevel=.06)                              # the bonnet
        hb(O.BRASS(), C, (-1.29, 0, .70), (.025, .27, .22), bevel=.015)
        for i in range(6):
            hb(INK(), C, (-1.32, -.20 + .08 * i, .70), (.004, .010, .18), bevel=0)
        for x in (.10, .80):
            hb(LEATHER(), C, (x, 0, .80), (.22, .36, .05), bevel=.03)
            hb(LEATHER(), C, (x + .20, 0, .98), (.05, .36, .18), (0, .15, 0), .03)
        hb(K.pbr("v_wsc", (.75, .80, .60), .05, coat=1., alpha=.35), C, (-.38, 0, 1.02), (.008, .36, .17), (0, .2, 0), .004)
        hb(O.BRASS(), C, (-.34, 0, 1.20), (.010, .37, .010), (0, .2, 0), .003)
        ring(INK(), C, (-.20, -.17, .95), .12, .012, (0, 1.1, 0))
        for y in (-1, 1):
            o = ball(O.BRASS(), C, (-1.24, y * .36, .80), .085)
            ball(glow("v_hl", (1, .72, .30), 2.5), C, (-1.30, y * .36, .80), (.030, .062, .062))
            del o
            hb(m, C, (.10, y * .50, .46), (.62, .09, .018), bevel=.01)
            for x in (-.88, .92):
                K.tube(name, [(x - .42, y * .49, .42), (x - .28, y * .49, .72), (x, y * .49, .82), (x + .28, y * .49, .72), (x + .42, y * .49, .46)], .030, m, C)
        if load:
            r = random.Random(c)
            for i in range(4):
                hb(WALN(i), C, (1.18 - .02 * i, r.uniform(-.1, .1), .74 + .21 * i), (.24, .30 - .03 * i, .10), (0, 0, r.uniform(-.2, .2)), .015)
            cyl(mat("v_blk", (.52, .16, .040), .95), C, (1.10, 0, 1.62), .10, .66, (PI / 2, 0, 0))
        self.W = []
        for x in (-.88, .92):
            for y in (-1, 1):
                w = K.empty(name, (x, y * .50, .36), E)
                ring(INK(), w, (0, 0, 0), .31, .050, (PI / 2, 0, 0))
                cyl(O.BRASS(), w, (0, 0, 0), .055, .13, (PI / 2, 0, 0))
                for i in range(6):
                    cyl(U.SAFF(), w, (0, 0, 0), .014, .60, (0, PI * i / 6, 0))
                self.W.append(w)

    def set(self, loc, yaw=0., a=0., t=0., j=1.):
        self.E.location, self.E.rotation_euler = loc, (0, 0, yaw)
        self.C.location.z = .025 * j * abs(math.sin(7 * t))
        self.C.rotation_euler = (.02 * j * math.sin(5 * t), .030 * j * math.sin(6.1 * t), 0)
        for w in self.W:
            w.rotation_euler.y = -a


class Camel:
    """A Bactrian camel with two humps and a low opinion of us, 1.9 high, walks to the left at yaw 0. put(...)."""

    def __init__(self, s=1., name="cml", load=True):
        E = self.E = K.empty(name, (0, 0, 0))
        E.scale = (s,) * 3
        m = K.pbr("v_cam", (.44, .24, .080), .95, bump=.9, bscale=24, col2=(.32, .165, .055), cscale=3.)
        d = K.pbr("v_cam2", (.20, .10, .040), .95, bump=1., bscale=26)
        self.B = K.empty(name, (0, 0, 1.12), E)
        ball(m, self.B, (0, 0, 0), (.66, .33, .34))
        for x in (-.26, .30):
            ball(m, self.B, (x, 0, .30), (.17, .15, .27))
            ball(d, self.B, (x, 0, .50), (.085, .085, .10))
        if load:
            for y in (-1, 1):
                hb(WALN(1), self.B, (.02, y * .37, .02), (.24, .10, .19), bevel=.015)
            for x in (-.12, .16):
                K.tube(name, [(x, -.47, .10), (x, -.30, .30), (x, 0, .36), (x, .30, .30), (x, .47, .10)], .013, TOM(), self.B)
            ball(mat("v_blk", (.52, .16, .040), .95), self.B, (.02, 0, .27), (.13, .30, .055))
        self.N = K.tube(name, [(0, 0, 0)] * 7, .115, m, E, [1.6, 1.3, 1.05, .9, .85, .85, .9])
        ball(d, self.B, (-.58, 0, -.12), (.12, .13, .22))
        H_ = self.H = K.empty(name, (0, 0, 0), E)
        ball(m, H_, (0, 0, 0), (.17, .125, .13))
        ball(m, H_, (-.17, 0, -.05), (.14, .095, .085))
        ball(d, H_, (.05, 0, .12), (.10, .09, .05))
        self.J = K.empty(name, (-.06, 0, -.09), H_)
        ball(m, self.J, (-.12, 0, -.015), (.12, .075, .035))
        self.ey = []
        for y in (-1, 1):
            ball(m, H_, (.13, y * .10, .10), (.045, .022, .040), (y * -.5, 0, 0))
            ball(CREAM(), H_, (-.055, y * .095, .055), (.052, .040, .052))
            p = ball(INK(), H_, (0, 0, 0), (.024, .016, .024))
            li = ball(m, H_, (-.052, y * .097, .075), (.058, .045, .045))
            ball(INK(), H_, (-.295, y * .035, -.025), (.010, .012, .008))
            self.ey.append((y, p, li))
        self.L = [(x, y, K.tube(name, [(0, 0, 0)] * 5, .075, m, E, [1.4, .95, .85, .6, .75]), ball(d, E, (0, 0, 0), (.095, .075, .045))) for x in (-.42, .44) for y in (-.17, .17)]
        self.T = K.tube(name, [(.62, 0, 1.18), (.74, 0, 1.0), (.75, 0, .78)], .022, d, E, [1, .8, 1.6])

    def put(self, t, loc, yaw=0., ph=0., go=1., look=(0, 0), wide=.4, jaw=None, turn=0., nod=0.):
        self.E.location, self.E.rotation_euler = loc, (0, 0, yaw)
        bz = 1.12 + .030 * go * math.sin(2 * ph)
        self.B.location.z, self.B.rotation_euler = bz, (0, .03 * go * math.sin(2 * ph + 1), 0)
        hd = Vector((-1.06 + .05 * go * math.sin(2 * ph), .18 * turn, 1.74 + nod + .03 * math.sin(1.5 * t)))
        a = Vector((-.50, 0, bz + .02))
        A.pts(self.N, [tuple(a.lerp(hd, j / 6) + Vector((-.12 * math.sin(PI * j / 6), 0, -.20 * math.sin(PI * j / 6)))) for j in range(7)])
        self.H.location, self.H.rotation_euler = hd, (0, -.10, turn)
        self.J.rotation_euler = (.0, .10, .28 * math.sin(6 * t) if jaw is None else jaw)
        for y, p, li in self.ey:
            p.location = (-.075 + .02 * look[0], y * .128, .050 + .018 * look[1])
            li.location.z = .055 + .055 * wide
        for i, (x, y, o, f) in enumerate(self.L):
            q = ph + (0, PI, PI, 0)[i]
            dx, dz = -.20 * go * math.cos(q), .12 * go * max(0, math.sin(q))
            A.pts(o, [(x, y, bz - .10), (x + .3 * dx, y, .80), (x + .5 * dx - .02, y, .55 + .4 * dz), (x + .9 * dx, y, .28 + dz), (x + dx, y, .07 + dz)])
            f.location = (x + dx - .02, y, .045 + dz)


class Bones:
    """The skeleton as it was found, seen from above: sits on the ring of eggs, arms round it, head beside. Lies in the plane z = 0 of its empty; 1.7 wide."""

    def __init__(self, loc=(0, 3, 0), s=1., rot=0., head=True, name="bon", n=14, eggs=True):
        E = self.E = K.empty(name, loc)
        E.scale, E.rotation_euler = (s,) * 3, (0, 0, rot)
        m = K.pbr("v_bon", (.66, .52, .27), .7, bump=.8, bscale=18, col2=(.50, .36, .16), cscale=4.)
        t = lambda P_, r, tp=None: K.tube(name, P_, r, m, E, tp)
        k = lambda p, r: ball(m, E, p, r)
        t([(.0, .42, .10), (.02, .20, .17), (0, 0, .19), (-.02, -.18, .17), (0, -.30, .15)], .030)
        for i in range(12):
            k((.01 * math.sin(i), .42 - .065 * i, .15 + .04 * math.sin(PI * i / 11)), (.042, .026, .034))
        for s_ in (-1, 1):
            for i in range(7):
                y = .16 - .062 * i
                t([(0, y, .17), (s_ * .13, y - .01, .19 - .01 * i), (s_ * .21, y - .05, .12), (s_ * .20, y - .10, .07)], .013, [1.1, 1., .8, .5])
            t([(s_ * .20, -.26, .13), (s_ * .46, -.32, .14), (s_ * .60, -.12, .12)], .028, [1.2, .9, 1.1])   # arms round the ring
            t([(s_ * .60, -.12, .12), (s_ * .66, .10, .12), (s_ * .60, .28, .10)], .021, [1.1, .9, 1.])
            for a in (-.35, 0, .35):
                t([(s_ * .60, .28, .10), (s_ * (.56 + .10 * a), .40, .09), (s_ * (.48 + .20 * a), .52, .05)], .013, [1., .9, .3])
            k((s_ * .20, -.26, .13), (.045, .045, .035))
            t([(s_ * .06, .30, .15), (s_ * .26, .12, .15), (s_ * .20, .44, .10)], .034, [1.2, .9, 1.1])      # legs folded
            t([(s_ * .20, .44, .10), (s_ * .16, .60, .07)], .020)
            for a in (-.4, 0, .4):
                t([(s_ * .16, .60, .07), (s_ * .16 + .12 * a, .72, .04)], .013, [1, .4])
        t([(0, .42, .10), (.10, .66, .07), (.26, .84, .05), (.44, .92, .04)], .026, [1.2, 1., .6, .25])
        if head:
            t([(0, -.30, .15), (.08, -.46, .13), (.24, -.54, .11), (.36, -.50, .11)], .030, [1., .9, .9, 1.])
            H_ = self.H = K.empty(name, (.46, -.46, .13), E)
            H_.rotation_euler = (0, 0, .6)
            ball(m, H_, (0, 0, 0), (.115, .085, .070))
            ball(INK(), H_, (.03, -.055, .035), (.036, .034, .028))
            ball(m, H_, (.11, 0, -.02), (.070, .050, .045))
            V.lathe(name, [(0, .13), (.04, .11), (.07, 0)], m, H_, n=20, sx=.4).location = (-.02, .01, .05)
            ball(INK(), H_, (.165, 0, -.03), (.022, .030, .028))
        self.eggs = []
        if eggs:
            for i in range(n):
                a = 2 * PI * i / n
                e = egg(E, (.44 * math.cos(a), .06 + .44 * math.sin(a), .045), 1.55, (0, 0, 0), i, K.pbr("v_ston", (.42, .235, .105), .9, bump=1., bscale=16, col2=(.30, .165, .075), cscale=3.))
                e.rotation_mode = "ZYX"
                e.rotation_euler = (0, 1.35, a)
                self.eggs.append(e)
