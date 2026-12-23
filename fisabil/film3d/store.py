"""Kit of film 20: the store inside the thunder cloud. A department store comedy: the rising air is a lift without a stop button.

Burghi is the lift boy: a tomato red pill box hat with a chin strap, gold buttons, a little cape collar. Ziad: a brown leather flying jacket with a sheepskin collar, sand trousers.
Colours: storm green and lemon cloud, brass, amber lamps, tomato red, saffron silk."""
import math
import random

import bpy
import cast as C
import clinic as M
import hotel as H_
import kit as K
import nerves as W
import numpy as np
import radio as D
import rain as R
import space3 as S3
import taiga as A
import villa as V
from mathutils import Matrix, Vector

PI = math.pi
seg, ease, lerp = K.seg, K.ease, K.lerp
mat = R.mat
CREAM, BRASS, BLACK, LEATH, WOOD, STEEL, PAPER, INK = A.CREAM, A.BRASS, A.BLACK, A.LEATH, A.WOOD, A.STEEL, A.PAPER, A.INK
RED = lambda: mat("t_re", (.60, .045, .012), .6, coat=.3)
GOLD = lambda: mat("t_go", (.95, .50, .10), .25, .9)
SAFF = lambda: mat("t_sa", (.86, .36, .020), .7, sss=.1)
SILK = lambda: mat("t_si", (.86, .76, .50), .7, sss=.1)
CARP = lambda: mat("t_ca", (.34, .030, .012), .95, bump=.5, bscale=60)
SUIT = lambda: mat("t_su", (.16, .19, .055), .85, bump=.4, bscale=30)
ICE = lambda: mat("t_ic", (.62, .86, .74), .12, coat=1., sss=.35)
FROST = lambda: mat("t_fr", (.86, .92, .80), .7, sss=.3, bump=.4, bscale=30)
AMB = lambda: K.pbr("t_am", (1, .60, .16), .4, emit=(1, .46, .07), es=2.2)
AIR = lambda: K.pbr("t_ai", (1, .52, .10), .6, emit=(1, .34, .03), es=.9)


# ---------------------------------------------------------------- the two
def pillbox(par=None, s=1.):
    """The hat; origin = the rim, .17 high."""
    E = K.empty("phat", (0, 0, 0), par)
    E.scale = (s,) * 3
    V.lathe("ph", [(.168, .0), (.180, .010), (.186, .16), (.176, .176), (.09, .182), (0, .182)], RED(), E, n=70)
    for z in (.022, .150):
        K.prim("torus", "ph", GOLD(), E, loc=(0, 0, z), major_radius=.186, minor_radius=.010, major_segments=70)
    K.prim("uv_sphere", "ph", GOLD(), E, loc=(0, 0, .190), radius=.024, segments=24, ring_count=14)
    K.prim("cylinder", "ph", GOLD(), E, loc=(0, -.187, .086), rot=(PI / 2, 0, 0), radius=.034, depth=.012, vertices=40, bevel=.004)
    K.tube("ph", [(0, -.197, .066), (0, -.199, .104)], .006, RED(), E)
    K.tube("ph", [(-.013, -.197, .090), (0, -.199, .106), (.013, -.197, .090)], .005, RED(), E)
    return E


def burghi(hat=True):
    """The lift boy. The hat is the empty "phat" (head space)."""
    b = C.robot()
    H, B = bpy.data.objects["b_head"], bpy.data.objects["b_body"]
    if hat:
        E = pillbox(H)
        E.location, E.rotation_euler = (.07, .0, .405), (-.06, .20, 0)
    V.lathe("jk", [(.125, .455), (.165, .465), (.262, .405), (.292, .345), (.284, .335), (.250, .385), (.150, .440)], RED(), B, n=80, sy=.96)
    K.prim("torus", "jk", GOLD(), B, loc=(0, 0, .342), scale=(1, .96, 1), major_radius=.289, minor_radius=.009, major_segments=80)
    for s in (-1, 1):
        for i in range(3):
            K.prim("uv_sphere", "bt", GOLD(), B, loc=(s * (.080 - .010 * i), -.300 - .016 * i, .28 - .075 * i), radius=.019, segments=18, ring_count=12)
    return b


def ziad(loc=(0, 0, 0), rot=0.):
    """Ziad in a flying jacket. S3.wear(z) after K.face() (club.zi does it)."""
    z = C.ziad(loc, rot)
    m, m2 = K.pbr("z_fly", (.17, .062, .018), .42, coat=.4, bump=.5, bscale=22, col2=(.24, .095, .028), cscale=5), K.pbr("z_tr20", (.030, .095, .060), .85, bump=.3, bscale=40)
    for o in bpy.data.objects:
        if o.type != "MESH":
            continue
        n = o.name.lower()
        if "shirt" in n or any(k in n for k in ("pant", "trouser", "jean")):
            for sl in o.material_slots:
                sl.material = m if "shirt" in n else m2
        if "snow_body" in n:
            o.data.materials.append(m)
            k = len(o.data.materials) - 1
            for p in o.data.polygons:
                if .14 < abs(p.center.x) < .60 and p.center.z > .9:
                    p.material_index = k
    bpy.context.view_layer.update()
    E = K.empty("zfl", (0, 0, 0))
    fur = K.pbr("z_fur", (.52, .32, .13), 1., bump=1.4, bscale=44, sss=.2)
    P = [(.115 * math.sin(a) * 1.08, .018 - .108 * math.cos(a) * (1. if math.cos(a) > 0 else 1.05), .008 - .045 * max(0, math.cos(a))) for a in np.linspace(.32, 2 * PI - .32, 11)]
    K.tube("zf", P, .036, fur, E, [.7, 1.1, 1.2, 1.1, .7])
    K.tube("zf", [(0, -.120, -.06), (0, -.158, -.20), (0, -.158, -.36)], .006, GOLD(), E)
    K.prim("uv_sphere", "zf", RED(), E, loc=(0, -.070, -.01), scale=(.075, .050, .050), segments=30, ring_count=18)
    S3.HATS[z.name] = (E, z.pose.bones["FK-Head"].matrix.inverted() @ Matrix.Translation((0, -.004, 1.478)))
    return z


# ---------------------------------------------------------------- skies
A.SKY.update({
    "edge": ((.022, .036, .032), [(0, (.10, .06, .02)), (.27, (.50, .17, .02)), (.315, (1., .40, .03)), (.36, (.80, .42, .07)), (.43, (.20, .30, .15)), (.55, (.025, .15, .13)), (.75, (.004, .045, .055)), (1, (.001, .007, .009))], (-9, 1, 3.6), 3.6, (1, .58, .22)),
    "cell": ((.050, .075, .052), [(0, (.012, .028, .020)), (.30, (.09, .16, .09)), (.48, (.24, .30, .13)), (.70, (.07, .15, .095)), (1, (.02, .055, .040))], (4, -6, 9), 1.1, (1, .92, .66)),
    "milk": ((.075, .090, .060), [(0, (.32, .22, .06)), (.30, (1., .62, .16)), (.40, (.78, .64, .25)), (.56, (.28, .52, .33)), (1, (.03, .30, .27))], (-7, -6, 8), 2.4, (1, .86, .54)),
    "cellar": ((.075, .042, .018), [(0, (.06, .025, .008)), (.32, (.60, .24, .040)), (.46, (.42, .19, .040)), (.7, (.14, .085, .030)), (1, (.03, .030, .016))], (-5, -5, 7), 1.3, (1, .70, .34)),
    "volt": ((.020, .040, .036), [(0, (.004, .012, .012)), (.32, (.030, .075, .058)), (.5, (.020, .060, .055)), (1, (.004, .018, .022))], (6, -5, 8), .55, (.70, 1, .82)),
    "stars": ((.022, .036, .034), [(0, (.05, .05, .03)), (.28, (.36, .20, .055)), (.33, (.20, .20, .09)), (.46, (.030, .085, .075)), (.7, (.006, .030, .034)), (1, (.001, .008, .011))], (-9, 8, 5), 1.0, (1, .74, .44)),
    "pine": ((.018, .028, .022), [(0, (.004, .010, .007)), (.30, (.035, .060, .038)), (.45, (.022, .045, .034)), (1, (.004, .015, .014))], (7, -4, 9), .6, (.74, 1, .80)),
    "wash": ((.105, .125, .080), [(0, (.18, .24, .09)), (.29, (.98, .78, .36)), (.38, (.66, .72, .38)), (.58, (.20, .50, .40)), (1, (.03, .26, .27))], (-8, -5, 8), 3.0, (1, .85, .52)),
})
air, key = A.air, A.key


# ---------------------------------------------------------------- cloud
CM = {"lemon": ((.76, .67, .43), (.80, .56, .20), .05), "storm": ((.150, .195, .175), (.42, .46, .26), .035), "dark": ((.036, .052, .054), (.10, .16, .14), .03), "steam": ((.62, .27, .070), (.90, .36, .04), .06), "ice": ((.36, .56, .40), (.30, .60, .42), .04)}


def cmat(k="lemon"):
    a, b, e = CM[k]
    return mat("t_c" + k, a, 1., bump=.15, bscale=6., sss=.12, emit=b, es=e)


def protos(k="lemon", n=3):
    """Hidden cauliflower balls of radius 1, to be copied."""
    out = []
    for i in range(n):
        nm = "pf_%s%d" % (k, i)
        if nm in bpy.data.objects:
            out.append(bpy.data.objects[nm])
            continue
        o = K.prim("ico_sphere", nm, cmat(k), None, subdivisions=6)
        for v in o.data.vertices:
            c = v.co.normalized()
            q = abs(K.fbm(c.x * 1.9 + i * 7, c.y * 1.9, c.z * 1.9, 1))          # |noise| = round heads with sharp valleys
            p = abs(K.fbm(c.x * 4.4, c.y * 4.4 + i * 5, c.z * 4.4, 1))
            w = abs(K.fbm(c.x * 9.5, c.y * 9.5 + i * 3, c.z * 9.5, 1))
            g = lambda x, k: 1 - (1 - min(1, x * k)) ** 2                          # flat on top: heads, not thorns
            v.co = c * (.74 + .26 * g(q, 2.4) + .105 * g(p, 2.4) + .040 * g(w, 2.4))
        o.hide_render = True
        out.append(o)
    return out


def puff(loc, r, k="lemon", par=None, i=0, rot=None, name="puf"):
    P = protos(k)
    o = bpy.data.objects.new(name, P[i % len(P)].data)
    K.link(o, par)
    o.location = loc
    o.scale = (r,) * 3 if isinstance(r, (int, float)) else r
    q = random.Random(i * 13 + 5)
    o.rotation_euler = rot or (q.uniform(-.5, .5), q.uniform(-.5, .5), q.uniform(0, 6.28))
    return o


def tower(loc=(0, 30, -6), s=1., k="lemon", anvil=True, seed=1, H=17., par=None):
    """A thunder cloud with its flat top; about H high, the tower about .45 H wide. Origin = its foot."""
    E = K.empty("tow", loc, par)
    E.scale = (s,) * 3
    q = random.Random(seed)
    n = 80
    for i in range(n):
        u = (i + .5) / n
        a = i * 2.4
        r = H * (.20 + .07 * math.sin(u * 9 + seed) - .06 * u)
        puff((r * math.cos(a) * q.uniform(.55, 1), .7 * r * math.sin(a), H * .90 * u), H * q.uniform(.075, .15), k if k == "dark" or u > .62 else "storm" if u > .30 else "dark", E, i)
    if anvil:
        for i in range(70):
            a, d = i * 2.4, math.sqrt((i + .5) / 70)
            R_ = H * .72
            puff((R_ * d * math.cos(a) + H * .08, .62 * R_ * d * math.sin(a), H * (.93 + .035 * d) + q.uniform(-.2, .2)), (H * q.uniform(.10, .15), H * .12, H * .050 * (1.35 - .8 * d)), k, E, i + 200, (0, 0, a))
    return E


class Shaft:
    """The inside of the cloud round the lift: walls of billows that stream past. set(way) = how far we have climbed."""

    def __init__(self, k="storm", r=5.2, n=90, span=16., seed=1, front=-1.4, c=(0, 0), size=(1.1, 2.1), k2=None):
        q = random.Random(seed)
        self.span, self.O = span, []
        for i in range(n):
            a = q.uniform(-.12 * PI, 1.12 * PI)
            y = c[1] + r * math.sin(a) * q.uniform(.95, 1.25)
            x = c[0] + r * math.cos(a) * q.uniform(.95, 1.25)
            if y < front:
                y = front
            self.O.append((puff((x, y, 0), q.uniform(*size), k2 if k2 and i % 3 == 0 else k, None, i), span * (i * .618 % 1), q.uniform(-.1, .1)))

    def set(self, way=0., t=0.):
        for o, z, w in self.O:
            o.location.z = (z - way) % self.span - self.span / 2 + 1.
            o.rotation_euler.z += 0


def floor(k="lemon", seed=1, size=(60, 44), y=14, amp=.45, flat=2.2, n=260, z=0.):
    """A floor of cloud: flat where one stands, billows behind. Returns h(x, y)."""
    def h(x, y_):
        d = math.hypot(x * .8, y_ - .8)
        f = seg(d, flat, flat + 3.)
        q = abs(K.fbm(x * .55, y_ * .55, seed, 1)) * 2.4
        p = abs(K.fbm(x * 1.6, y_ * 1.6, seed + 3, 2)) * 1.6 - .3
        return z + f * (amp * 1.9 * q + .35 * p - .3) + .05 * p * (1 - f)
    K.terrain("cfl", cmat(k), size, n, lambda a, b: h(a, b + y), None).location = (0, y, 0)
    return h


def bank(P, k="lemon", seed=1):
    """Puffs at [(x, y, z, r)]."""
    return [puff(p[:3], p[3], k, None, i + seed) for i, p in enumerate(P)]


# ---------------------------------------------------------------- the lift
class Lift:
    """A brass cage, open to -y: floor at z 0, 2.5 high, radius r. dial(k 0..1), lever(k), lamp power(k), gate(k 0 open .. 1 shut)."""

    def __init__(self, loc=(0, 0, 0), r=1.25, par=None, lamp=60, open_=1.0):
        E = self.E = K.empty("lif", loc, par)
        self.r = r
        g = GOLD()
        K.prim("cylinder", "lf", CARP(), E, loc=(0, 0, -.03), radius=r, depth=.06, vertices=90)
        V.lathe("lf", [(r - .01, -.10), (r + .05, -.09), (r + .06, -.01), (r + .01, .015), (r - .02, .005)], g, E, n=90)
        V.lathe("lf", [(r + .02, 2.34), (r + .07, 2.36), (r + .07, 2.50), (r + .01, 2.52), (r - .03, 2.44)], g, E, n=90)
        n = 26
        a0 = -PI / 2 + open_
        for i in range(n + 1):
            a = a0 + (2 * PI - 2 * open_) * i / n
            x, y = r * math.cos(a), r * math.sin(a)
            K.tube("lf", [(x, y, 0), (x, y, 1.2), (x, y, 2.38)], .034 if i in (0, n) else .012, g, E)
            if i < n:
                b = a0 + (2 * PI - 2 * open_) * (i + 1) / n
                x2, y2 = r * math.cos(b), r * math.sin(b)
                m = ((x + x2) / 2 * 1.005, (y + y2) / 2 * 1.005)
                for s in (0, 1):
                    K.tube("lf", [((x, x2)[s], (y, y2)[s], .16), (*m, .48), ((x2, x)[s], (y2, y)[s], .80)], .009, g, E)
        for z in (.12, .84, 1.95):
            K.tube("lf", [(r * math.cos(a), r * math.sin(a), z) for a in np.linspace(a0, a0 + 2 * PI - 2 * open_, 26)], .017, g, E)
        for i in range(10):
            a = 2 * PI * i / 10
            K.tube("lf", [(r * math.cos(a), r * math.sin(a), 2.50), (.72 * r * math.cos(a), .72 * r * math.sin(a), 2.84), (.12 * math.cos(a), .12 * math.sin(a), 3.02)], .018, g, E)
        K.prim("uv_sphere", "lf", g, E, loc=(0, 0, 3.05), radius=.13, segments=36, ring_count=20)
        self.LP = K.prim("uv_sphere", "lf", AMB(), E, loc=(0, 0, 2.52), scale=(.17, .17, .12), segments=40, ring_count=24)
        self.LP.visible_shadow = False
        self.L = K.light("POINT", (0, -.1, 2.22), lamp, (1, .72, .36), .18, None, E)
        self.pw = lamp
        F = self.F = K.empty("dia", (0, -r - .055, 2.50), E)
        K.mesh("lf", [(0, 0, 0)] + [(.50 * math.cos(a), 0, .50 * math.sin(a)) for a in np.linspace(0, PI, 41)], [(0, i + 2, i + 1) for i in range(40)], CREAM(), F, smooth=False)
        K.tube("lf", [(.50 * math.cos(a), -.005, .50 * math.sin(a)) for a in np.linspace(0, PI, 21)], .024, g, F)
        K.tube("lf", [(-.50, -.005, 0), (0, -.005, 0), (.50, -.005, 0)], .024, g, F)
        for i in range(11):
            a = PI * (.06 + .88 * i / 10)
            K.tube("lf", [(.40 * math.cos(a), -.010, .40 * math.sin(a)), (.46 * math.cos(a), -.010, .46 * math.sin(a))], .009, RED() if i < 2 else INK(), F)
        self.N = K.empty("nee", (0, -.02, 0), F)
        K.tube("lf", [(0, 0, -.04), (0, 0, .18), (0, 0, .39)], .016, RED(), self.N, [1.2, 1, .25])
        K.prim("uv_sphere", "lf", g, F, loc=(0, -.02, 0), radius=.036, segments=24, ring_count=14)
        S = K.empty("lev", (r * .60, r * .42, 0), E)
        K.prim("cylinder", "lf", g, S, loc=(0, 0, .40), radius=.045, depth=.80, vertices=30)
        K.prim("cylinder", "lf", g, S, loc=(0, 0, .86), rot=(PI / 2, 0, 0), radius=.15, depth=.10, vertices=60, bevel=.012)
        self.V = K.empty("lv", (0, -.07, .86), S)
        K.tube("lf", [(0, 0, 0), (0, -.02, .15), (0, -.02, .28)], .017, STEEL(), self.V)
        K.prim("uv_sphere", "lf", RED(), self.V, loc=(0, -.02, .31), radius=.048, segments=28, ring_count=16)

    def dial(self, k):
        self.N.rotation_euler.y = lerp(-PI / 2 * .88, PI / 2 * .88, k)

    def lever(self, k):
        self.V.rotation_euler.y = lerp(-.9, .9, k)

    def power(self, k):
        self.L.data.energy = self.pw * k
        bpy.data.materials[AMB_NAME()].node_tree.nodes["Principled BSDF"].inputs["Emission Strength"].default_value = 2.2 * k


def AMB_NAME():
    return next(m.name for m in bpy.data.materials if m.name.startswith("t_am"))


def bell(par=None, loc=(0, 0, 0), s=1.):
    """The counter bell of the lift."""
    E = K.empty("bel", loc, par)
    E.scale = (s,) * 3
    V.lathe("bl", [(.13, 0), (.135, .02), (.10, .03)], WOOD(), E, n=50)
    V.lathe("bl", [(.105, .035), (.100, .06), (.075, .105), (.03, .125), (0, .127)], GOLD(), E, n=60)
    K.prim("cylinder", "bl", GOLD(), E, loc=(0, 0, .14), radius=.012, depth=.05, vertices=20)
    K.prim("uv_sphere", "bl", RED(), E, loc=(0, 0, .168), scale=(.022, .022, .012), segments=20, ring_count=12)
    return E


# ---------------------------------------------------------------- the customer
class Pilot(A.Man):
    """William Rankin: olive flying suit, saffron vest, cream helmet with a red stripe, visor up. pose(t, arms, legs) for a man in the air."""

    def __init__(self, loc=(0, 0, 0), rot=0., s=1., helmet=True, mask=False):
        super().__init__(loc, rot, (.105, .115, .045), hat=None, beard=None, s=s, pants=(.090, .100, .040), skin=(.62, .34, .18))
        E, H = self.E, self.H
        V.lathe("pv", [(.262, .92), (.268, 1.0), (.235, 1.20), (.150, 1.33)], SAFF(), E, n=60, sy=.86)
        for q in (-1, 1):
            K.tube("ps", [(q * .13, -.150, 1.30), (q * .13, -.215, 1.08), (q * .10, -.235, .90)], .020, LEATH(), E)
            K.tube("ps", [(q * .13, .150, 1.30), (q * .13, .215, 1.08), (q * .10, .235, .90)], .020, LEATH(), E)
        K.prim("cube", "ps", LEATH(), E, loc=(0, .27, 1.08), scale=(.17, .075, .17), size=2, bevel=.05)
        self.box = K.prim("cylinder", "ps", GOLD(), E, loc=(.0, -.235, 1.10), rot=(PI / 2, 0, 0), radius=.052, depth=.03, vertices=40, bevel=.006)
        self.HM = None
        if helmet:
            G = self.HM = K.empty("hlm", (0, 0, 0), H)
            helm(G)
        if mask:
            K.prim("uv_sphere", "pm", BLACK(), H, loc=(0, -.155, .070), scale=(.062, .050, .058), segments=30, ring_count=18)
            K.tube("pm", [(0, -.19, .05), (.05, -.24, -.08), (.10, -.20, -.22)], .020, BLACK(), H)

    def pose(self, t, arms=((-.42, -.18, 1.62), (.42, -.18, 1.62)), kick=.5, sp=3., bend=0.):
        for s, p in zip((-1, 1), arms):
            self.arm(s, p)
        for c, b, s in self.LG:
            f = kick * math.sin(t * sp + (s > 0) * 2.6)
            kn = Vector((s * .13, -.14 * f - .18 * bend - .05, .40 + .16 * bend))
            ft = Vector((s * (.14 + .04 * kick), .14 * f + .10 * bend, .10 + .10 * bend))
            for q, v in zip(c.data.splines[0].bezier_points, (Vector((s * .10, 0, .72)), kn, ft)):
                q.co = v
            b.location = ft + Vector((0, -.04, -.02))


def helm(G):
    c = K.pbr("t_he", (.80, .72, .50), .25, coat=.8)
    o = K.prim("uv_sphere", "hl", c, G, loc=(0, .02, .160), scale=(.192, .190, .205), segments=70, ring_count=44)
    import bmesh
    bm = bmesh.new()
    bm.from_mesh(o.data)
    bmesh.ops.delete(bm, geom=[f for f in bm.faces if (lambda p: p.y < -.42 and p.z < .42 and abs(p.x) < .80 or p.z < -.80)(f.calc_center_median())], context="FACES")
    bm.to_mesh(o.data)
    o.modifiers.new("s", "SOLIDIFY").thickness = .06
    K.tube("hl", [(0, .02 + .198 * -math.cos(a), .160 + .212 * math.sin(a)) for a in np.linspace(.50, PI - .1, 13)], .022, RED(), G)
    for s in (-1, 1):
        K.prim("cylinder", "hl", RED(), G, loc=(s * .190, .02, .13), rot=(0, PI / 2, 0), radius=.052, depth=.03, vertices=40, bevel=.006)
    v = K.prim("uv_sphere", "hl", K.pbr("t_vi", (.05, .025, .008), .06, coat=1.), G, loc=(0, -.012, .268), rot=(-.55, 0, 0), scale=(.172, .182, .075), segments=50, ring_count=30)
    return v


class Chute:
    """Saffron and cream silk; the origin is where the lines meet (the shoulders). set(open 0..1, t, wob); glow(k) = the lamp."""

    def __init__(self, par=None, R_=1.7, H=2.6, n=16, loc=(0, 0, 0), m=8):
        E = self.E = K.empty("chu", loc, par)
        self.R, self.H, self.n, self.m = R_, H, n, m
        self.g = 6
        self.na = n * self.g
        v = [(0, 0, 0)] * (self.na * (m + 1))
        f = [(j * self.na + i, j * self.na + (i + 1) % self.na, (j + 1) * self.na + (i + 1) % self.na, (j + 1) * self.na + i) for j in range(m) for i in range(self.na)]
        self.M = [K.pbr("ch%d" % i, c, .75, sss=.2, emit=c, es=.04) for i, c in enumerate(((.88, .36, .020), (.86, .74, .46)))]
        self.o = K.mesh("chm", v, f, self.M[0], E)
        self.o.data.materials.append(self.M[1])
        for k, p in enumerate(self.o.data.polygons):
            p.material_index = ((k % self.na) // self.g) % 2
        self.LN = [K.tube("chl", [(0, 0, 0)] * 2, .0055, CREAM(), E) for _ in range(n)]
        self.set(1.)

    def set(self, k=1., t=0., wob=.0, flat=0.):
        n, m, g = self.na, self.m, self.g
        a = np.arange(n) * 2 * PI / n
        j = np.arange(m + 1) / m                                  # 0 = the top, 1 = the rim
        b = .5 * PI * j * 1.04
        r = self.R * (np.sin(b)[:, None] * lerp(.13, 1., k)) * (1 - .05 * np.cos(a * self.n)[None] * j[:, None]) * (1 + wob * .10 * np.sin(a * 3 + t * 5)[None] * j[:, None])
        r = r + (1 - k) * .05 * np.sin(a * 5 + t * 14)[None] * j[:, None]
        h = self.H + lerp(self.R * 1.5, self.R * .66 * (1 - flat), k) * np.cos(b)[:, None] + wob * .10 * np.sin(a * 2 - t * 6)[None] * j[:, None]
        sw = (1 - k) * .22 * np.sin(h * 3 - t * 9)
        P = np.stack([r * np.cos(a)[None] + sw, r * np.sin(a)[None] + sw * .6, h * np.ones_like(r)], -1)
        A.put(self.o, P.reshape(-1, 3))
        for i, l in enumerate(self.LN):
            q = P[-1, (i * g) % n]
            A.pts(l, [(0, 0, 0), q])

    def glow(self, k):
        for m in self.M:
            m.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"].default_value = .04 + k


class Jet:
    """A silver navy jet with a big mouth; nose to -y, 7 long. dead(k) = smoke is made by the scene."""

    def __init__(self, loc=(0, 0, 0), s=1., par=None):
        E = self.E = K.empty("jet", loc, par)
        E.scale = (s,) * 3
        sk = mat("t_je", (.50, .47, .36), .32, .75, bump=.10, bscale=3)
        B = K.empty("jb", (0, 0, 0), E)
        B.rotation_euler.x = PI / 2
        V.lathe("je", [(.02, 3.6), (.16, 3.35), (.33, 2.7), (.44, 1.8), (.50, .6), (.50, -1.4), (.44, -2.6), (.34, -3.2), (.29, -3.2), (.25, -2.9), (0, -2.8)], sk, B, n=70, sx=.86, sy=1.)
        V.lathe("je", [(.23, 3.02), (.33, 3.04), (.42, 2.2), (.40, 1.0)], sk, B, n=60, sx=1.1, sy=.8).location = (0, -.34, 0)
        K.prim("uv_sphere", "je", BLACK(), E, loc=(0, -3.0, -.34), scale=(.24, .04, .18), segments=40, ring_count=20)
        self.hot = K.prim("uv_sphere", "je", K.pbr("jeh", (1, .30, .03), .5, emit=(1, .20, .01), es=1.5), E, loc=(0, 2.95, 0), scale=(.25, .10, .28), segments=30, ring_count=20)
        self.CN = K.empty("jc", (0, -1.75, .46), E)
        K.prim("uv_sphere", "je", K.pbr("t_gl", (.10, .20, .13), .04, coat=1., alpha=.55), self.CN, scale=(.27, .74, .28), segments=50, ring_count=30)
        K.tube("je", [(-.26, 0, .02), (0, 0, .285), (.26, 0, .02)], .022, sk, self.CN)
        for q in (-1, 1):
            K.mesh("je", [(q * .3, -.75, .30), (q * 2.7, 1.25, .16), (q * 2.7, 1.85, .16), (q * .3, 1.35, .30)], [(0, 1, 2, 3)], sk, E).modifiers.new("s", "SOLIDIFY").thickness = .07
            K.mesh("je", [(q * .3, 2.15, -.1), (q * 1.25, 3.0, -.16), (q * 1.25, 3.35, -.16), (q * .3, 3.05, -.1)], [(0, 1, 2, 3)], sk, E).modifiers.new("s", "SOLIDIFY").thickness = .05
            K.prim("cylinder", "je", RED(), E, loc=(q * 2.05, 1.05, .21), radius=.24, depth=.10, vertices=50).rotation_euler.y = q * .058
        K.mesh("je", [(0, 1.0, .42), (0, 2.45, 1.70), (0, 3.15, 1.70), (0, 2.95, .34)], [(0, 1, 2, 3)], sk, E).modifiers.new("s", "SOLIDIFY").thickness = .07
        K.mesh("je", [(0, 2.62, 1.60), (0, 2.50, 1.45), (0, 3.09, 1.45), (0, 3.13, 1.60)], [(0, 1, 2, 3)], RED(), E).modifiers.new("s", "SOLIDIFY").thickness = .085


# ---------------------------------------------------------------- things of the floors
class Bolt:
    """A flash from a to b with branches. on(k) = its light; k 0 hides it."""
    N = 0

    def __init__(self, a, b, seed=1, r=.035, jag=.16, n=13, branches=5, par=None, col=(.50, .92, 1), watt=900):
        q = random.Random(seed)
        Bolt.N += 1
        self.m = K.pbr("blt%d" % Bolt.N, col, .4, emit=col, es=6.)
        a, b = Vector(a), Vector(b)
        L = (b - a).length
        P = [a.lerp(b, i / (n - 1)) + (Vector([q.uniform(-1, 1) for _ in range(3)]) * jag * L * .28 if 0 < i < n - 1 else Vector()) for i in range(n)]
        self.O = []
        self.path(P, r, par)
        for i in range(branches):
            j = q.randrange(2, n - 3)
            d = (b - a).normalized() * L * q.uniform(.10, .26) + Vector([q.uniform(-1, 1) for _ in range(3)]) * L * .16
            Q = [P[j] + d * (k / 4) + Vector([q.uniform(-1, 1) for _ in range(3)]) * L * .025 * (k > 0) for k in range(5)]
            self.path(Q, r * .45, par)
        c = a.lerp(b, .5)
        self.l = K.light("POINT", c, 0, col, .3, None, par)
        self.w = watt
        self.on(0)

    def path(self, P, r, par):
        for i in range(len(P) - 1):
            o = K.tube("blt", [P[i], P[i].lerp(P[i + 1], .5), P[i + 1]], r, self.m, par)
            o.visible_shadow = False
            self.O.append(o)

    def on(self, k):
        for o in self.O:
            o.hide_render = k < .04
        self.m.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"].default_value = 7. * k
        self.l.data.energy = self.w * k


def stone(loc=(0, 0, 0), r=.2, seed=1, par=None, m=None, spikes=.0, sub=5):
    """A hail stone, lumpy."""
    o = K.prim("ico_sphere", "hs", m or FROST(), par, loc=loc, subdivisions=sub)
    for v in o.data.vertices:
        c = v.co.normalized()
        v.co = c * r * (1 + .16 * K.fbm(c.x * 2.6 + seed, c.y * 2.6, c.z * 2.6, 3) + spikes * max(0, K.fbm(c.x * 4.4, c.y * 4.4 + seed, c.z * 4.4, 2)))
    return o


def halfstone(loc=(0, 0, 0), r=.4, par=None, rings=6, rot=(0, 0, 0)):
    """A stone cut in two; the cut looks to -y and shows its rings, milk and glass."""
    E = K.empty("hhs", loc, par)
    E.rotation_euler = rot
    o = stone((0, 0, 0), r, 4, E, None, .10)
    import bmesh
    bm = bmesh.new()
    bm.from_mesh(o.data)
    bmesh.ops.bisect_plane(bm, geom=bm.verts[:] + bm.edges[:] + bm.faces[:], plane_co=(0, 0, 0), plane_no=(0, -1, 0), clear_outer=True)
    bm.to_mesh(o.data)
    gl, ml = K.pbr("t_hg", (.10, .36, .27), .05, coat=1.), K.pbr("t_hm", (.88, .90, .74), .5, sss=.2)
    self_ = []
    for i in range(rings):
        q = 1 - i / rings
        n = 90
        P = [(0, -.004 - .004 * i, 0)] + [(r * q * (1 + .06 * K.fbm(math.cos(a) * 1.4 + 3, math.sin(a) * 1.4, 1, 2)) * math.cos(a), -.004 - .004 * i, r * q * (1 + .06 * K.fbm(math.cos(a) * 1.4 + 3, math.sin(a) * 1.4, 1, 2)) * math.sin(a)) for a in np.linspace(0, 2 * PI, n, endpoint=False)]
        self_.append(K.mesh("hr", P, [(0, 1 + j, 1 + (j + 1) % n) for j in range(n)], (ml, gl)[i % 2], E, smooth=False))
    E["n"] = rings
    return E, self_


def belt(x0, x1, y, z, w=.34, par=None):
    """A brass conveyor with legs and rollers."""
    E = K.empty("con", (0, y, z), par)
    c = (x0 + x1) / 2
    K.prim("cube", "co", K.pbr("t_be", (.030, .050, .036), .7, bump=.5, bscale=30), E, loc=(c, 0, 0), scale=((x1 - x0) / 2, w, .035), size=2, bevel=.03)
    for s in (-1, 1):
        K.prim("cube", "co", GOLD(), E, loc=(c, s * (w + .03), -.01), scale=((x1 - x0) / 2, .022, .07), size=2, bevel=.008)
    n = int((x1 - x0) / .5)
    for i in range(n + 1):
        x = x0 + .2 + (x1 - x0 - .4) * i / n
        K.prim("cylinder", "co", STEEL(), E, loc=(x, 0, -.07), rot=(PI / 2, 0, 0), radius=.05, depth=2 * w, vertices=30)
        if i % 3 == 0:
            for s in (-1, 1):
                K.prim("cylinder", "co", GOLD(), E, loc=(x, s * w, -z / 2 - .05), radius=.026, depth=z, vertices=20)
    return E


class Scale:
    """A big brass balance: pans at x -L and +L, beam at H. set(k): -1 left side down .. 1 right side down. pan(s) = world height of a pan."""

    def __init__(self, loc=(0, 0, 0), H=2.6, L=1.6, r=.85, par=None):
        E = self.E = K.empty("scl", loc, par)
        self.H, self.L = H, L
        g = GOLD()
        V.lathe("sc", [(.55, 0), (.56, .06), (.30, .12), (.10, .22), (.07, .5), (.055, H - .2), (.08, H - .1), (.05, H + .15), (0, H + .22)], g, E, n=60)
        self.B = K.empty("scb", (0, 0, H), E)
        K.tube("sc", [(-L, 0, 0), (-L * .5, 0, .10), (0, 0, .04), (L * .5, 0, .10), (L, 0, 0)], .050, g, self.B, [.7, 1.2, 1.4, 1.2, .7])
        self.P = []
        for s in (-1, 1):
            p = K.empty("scp", (0, 0, 0), E)
            V.lathe("sc", [(0, -.10), (r * .6, -.07), (r, .0), (r + .02, .015), (r - .02, .02), (r * .6, -.045), (0, -.075)], g, p, n=80)
            for i in range(3):
                a = PI / 2 + 2 * PI * i / 3
                K.tube("sc", [(r * math.cos(a), r * math.sin(a), 0), (0, 0, 1.35)], .010, g, p)
            self.P.append((p, s))
        self.set(0)

    def set(self, k):
        a = .42 * k
        self.B.rotation_euler.y = a
        for p, s in self.P:
            p.location = (s * self.L * math.cos(a), 0, self.H - s * self.L * math.sin(a) - 1.35)


class Car:
    """A round family car of 1959; nose to -y, 3.9 long. lamps(k), roll(d)."""

    def __init__(self, loc=(0, 0, 0), rot=0., col=(.04, .26, .17), s=1.):
        E = self.E = K.empty("car", loc)
        E.rotation_euler.z, E.scale = rot, (s,) * 3
        m = mat("cr%.2f%.2f" % col[:2], col, .22, coat=1.)
        ch, gl = STEEL(), K.pbr("t_cg", (.05, .075, .045), .05, coat=1.)
        o = K.prim("cube", "ca", m, E, loc=(0, 0, .56), scale=(.80, 1.95, .24), size=2, bevel=.17)
        K.prim("cube", "ca", m, E, loc=(0, .25, .98), scale=(.62, .92, .27), size=2, bevel=.20)
        K.prim("cube", "ca", gl, E, loc=(0, .25, .98), scale=(.635, .72, .17), size=2, bevel=.08)
        K.prim("cube", "ca", gl, E, loc=(0, .25, .98), scale=(.50, .935, .17), size=2, bevel=.08)
        for y in (-1.98, 1.98):
            K.prim("cube", "ca", ch, E, loc=(0, y, .40), scale=(.84, .06, .07), size=2, bevel=.04)
        for i in range(7):
            K.prim("cube", "ca", ch, E, loc=(-.30 + .10 * i, -1.95, .60), scale=(.018, .03, .10), size=2, bevel=.008)
        self.LM = K.pbr("cl%d" % id(self), (1, .82, .46), .4, emit=(1, .72, .32), es=3.)
        self.S = []
        for q in (-1, 1):
            K.prim("uv_sphere", "ca", ch, E, loc=(q * .56, -1.88, .64), scale=(.17, .10, .17), segments=30, ring_count=18)
            K.prim("uv_sphere", "ca", self.LM, E, loc=(q * .56, -1.945, .64), scale=(.13, .06, .13), segments=30, ring_count=18)
            K.prim("uv_sphere", "ca", K.pbr("t_rl", (.9, .04, .01), .4, emit=(1, .04, .005), es=.8), E, loc=(q * .62, 1.95, .62), scale=(.09, .04, .09), segments=24, ring_count=14)
            l = K.light("SPOT", (q * .56, -2.1, .66), 0, (1, .80, .46), .06, None, E, angle=48, blend=.6)
            l.rotation_euler = (PI / 2 - .06, 0, PI)
            self.S.append(l)
        self.W = []
        for x in (-.76, .76):
            for y in (-1.22, 1.22):
                w = K.empty("wh", (x, y, .33), E)
                K.prim("cylinder", "ca", BLACK(), w, rot=(0, PI / 2, 0), radius=.33, depth=.20, vertices=50, bevel=.04)
                K.prim("cylinder", "ca", CREAM(), w, rot=(0, PI / 2, 0), radius=.235, depth=.212, vertices=50)
                K.prim("cylinder", "ca", ch, w, rot=(0, PI / 2, 0), radius=.15, depth=.23, vertices=8, bevel=.02)
                self.W.append(w)

    def lamps(self, k=1.):
        for l in self.S:
            l.data.energy = 900 * k
        self.LM.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"].default_value = .2 + 2.6 * k

    def roll(self, d):
        for w in self.W:
            w.rotation_euler.x = d / .33


class Glider:
    """The arched wing of a paraglider, 7 wide; the origin is the pilot. ice(k) whitens it."""

    def __init__(self, loc=(0, 0, 0), par=None, s=1.):
        E = self.E = K.empty("gli", loc, par)
        E.scale = (s,) * 3
        n, W_ = 27, 3.4
        self.M = [K.pbr("gl%d" % i, c, .6, sss=.1) for i, c in enumerate(((.82, .16, .015), (.90, .52, .04)))]
        P, F = [], []
        for i in range(n):
            a = lerp(-1.05, 1.05, i / (n - 1))
            c = .62 * math.cos(a * .95) ** .6
            x, z = W_ * math.sin(a) / math.sin(1.05), 3.1 - 1.7 * (1 - math.cos(a))
            nx, nz = math.sin(a), math.cos(a)
            b = .05 * (i % 2)
            for y, h in ((-c, 0.), (-c * .8, .15 + b), (-c * .2, .20 + b), (c, 0.), (-c * .2, -.03)):
                P.append((x + nx * h, y, z + nz * h))
        for i in range(n - 1):
            for j in range(5):
                F.append((i * 5 + j, i * 5 + (j + 1) % 5, (i + 1) * 5 + (j + 1) % 5, (i + 1) * 5 + j))
        o = K.mesh("gl", P, F, self.M[0], E)
        o.data.materials.append(self.M[1])
        for k, p in enumerate(o.data.polygons):
            p.material_index = (k // 5) // 3 % 2
        for i in range(0, n, 2):
            for j in (0, 3):
                K.tube("gll", [(.16 * (1 if P[i * 5][0] > 0 else -1), 0, .25), P[i * 5 + j]], .006, CREAM(), E)

    def ice(self, k):
        for m, c in zip(self.M, ((.82, .16, .015), (.90, .52, .04))):
            m.node_tree.nodes["Principled BSDF"].inputs["Base Color"].default_value = (*[lerp(a, b, .8 * k) for a, b in zip(c, (.70, .82, .70))], 1)


def ewa(loc=(0, 0, 0), rot=0., s=1.):
    """Ewa: an amber suit, a cream helmet, seated in a harness."""
    m = A.Man(loc, rot, (.72, .30, .020), hat=None, beard=None, s=s, pants=(.12, .15, .07), skin=(.66, .38, .22))
    K.prim("uv_sphere", "ew", K.pbr("t_eh", (.10, .34, .20), .3, coat=.8), m.H, loc=(0, .028, .195), scale=(.182, .178, .165), segments=50, ring_count=30)
    K.tube("ew", [(-.14, -.02, .10), (-.09, -.08, -.02), (0, -.11, -.045), (.09, -.08, -.02), (.14, -.02, .10)], .011, LEATH(), m.H)
    K.prim("cube", "ew", LEATH(), m.E, loc=(0, .24, .92), scale=(.22, .10, .30), size=2, bevel=.07)
    for q in (-1, 1):
        K.tube("ew", [(q * .12, -.16, 1.30), (q * .13, -.225, 1.05), (q * .11, -.24, .85)], .018, LEATH(), m.E)
    m.EL = [K.prim("uv_sphere", "ew", m_skin(m), m.H, loc=(q * .055, -.134, .172), scale=(.036, .022, .037), segments=24, ring_count=14) for q in (-1, 1)]
    m.asleep = lambda k: [setattr(o, "hide_render", k < .5) for o in m.EL]
    return m


def m_skin(m):
    return mat("ms0.66", (.66, .38, .22), .55, sss=.12)


def snowdots(n=500, box=((-3, 3), (-1, 4), (0, 3.5)), seed=1, r=(.006, .016), col=(.86, .92, .74), es=.35, name="sno"):
    """Grains in a stream of air. set(t, v up, wind)."""
    q = np.random.default_rng(seed)
    D_ = W.Dots(n, col, es, name)
    b = np.array(box, float)
    P, r_, v = q.random((n, 3)), q.uniform(*r, n), q.uniform(.7, 1.3, n)

    def f(t, up=1.6, wind=.3, k=1.):
        z = (P[:, 2] + t * up * v / (b[2, 1] - b[2, 0])) % 1
        x = (P[:, 0] + wind * z * .2 + .02 * np.sin(z * 14 + P[:, 1] * 30)) % 1
        D_.set(np.column_stack([b[0, 0] + x * (b[0, 1] - b[0, 0]), b[1, 0] + P[:, 1] * (b[1, 1] - b[1, 0]), b[2, 0] + z * (b[2, 1] - b[2, 0])]), r_ * k * np.minimum(1, 8 * np.minimum(z, 1 - z)) + 1e-5)
    return f


def warm(n=1100, box=((-2.6, 2.6), (-.4, 3.4), (-.4, 4.4)), seed=1, name="war", col=(1, .17, .004), es=.72, r=(.008, .022)):
    """The warm air itself: amber beads that run upwards."""
    return snowdots(n, box, seed, r, col, es, name)


def clouds(z=-9., k=1., seed=4, y=46, size=(150, 110), m="lemon"):
    """The white sea far below: big heads of cauliflower with deep blue-green valleys. Same call as taiga.clouds."""
    def h(a, b):
        p = K.fbm(a * .07 + 3, b * .07, seed, 3)
        g = lambda v, k: 1 - (1 - np.minimum(1, abs(v) * k)) ** 2                  # flat on top, a crease between: heads, not peaks
        q = g(K.fbm(a * .20, b * .20 + 5, seed + 1, 1), 2.4)
        r = g(K.fbm(a * .58, b * .58, seed + 2, 1), 2.4)
        w = g(K.fbm(a * 1.4, b * 1.4, seed + 5, 1), 2.4)
        return z + 2.0 * p + 3.0 * q + 1.1 * r + .42 * w - 3.2
    K.terrain("cld", cmat(m), size, 420, h, None).location = (0, y, 0)
