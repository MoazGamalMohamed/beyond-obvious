"""Kit of film 22: the knight and the sleeping dragon. A fairy tale in a mine, then inside the last dream of an armoured dinosaur.

Burghi is a knight in kitchen armour: a pot on his head with the handle behind, a lid as a shield, a colander on the chest, a soup spoon as a sword. Ziad is his squire and scholar: an ochre jacket, moss trousers, a cream neck scarf.
Colours: copper red for the sleeper, lamp gold and black rock; fern green and honey; river ochre; clear sea blue green.
The animals are sculpted in sculpt22.py (assets/n22_*, h22_*)."""
import math
import os
import random

import bpy
import cast as C
import clinic as M
import court as J
import hotel as H_
import kit as K
import nerves as W
import numpy as np
import rain as R
import space3 as S3
import store as I
import taiga as A
import villa as V
from mathutils import Matrix, Vector

PI = math.pi
seg, ease, lerp = K.seg, K.ease, K.lerp
mat = R.mat
CREAM, BRASS, BLACK, LEATH, STEEL, PAPER, INK, GOLD = A.CREAM, A.BRASS, A.BLACK, A.LEATH, A.STEEL, A.PAPER, A.INK, I.GOLD
COPPER = lambda: K.pbr("d_cop", (.62, .22, .07), .24, metal=1., bump=.05, bscale=20)
TIN = lambda: K.pbr("d_tin", (.50, .50, .44), .30, metal=1., bump=.10, bscale=12)
ENAM = lambda: mat("d_ena", (.025, .13, .075), .18, coat=1.)
ROCK = lambda: mat("d_roc", (.085, .060, .036), .95, bump=1., bscale=6, col2=(.045, .034, .022), cscale=3)
WALN = lambda: mat("d_wal", (.115, .042, .016), .42, coat=.5, bump=.25, bscale=5)
AMB = lambda: K.pbr("d_amb", (1, .60, .16), .4, emit=(1, .46, .07), es=2.0)
GIPS = lambda: mat("d_gip", (.74, .67, .52), .95, bump=.9, bscale=34)
HORN = lambda: mat("d_hor", (.52, .27, .095), .5, coat=.4, bump=.3, bscale=30)
MUD = lambda: mat("d_mud", (.17, .125, .070), .9, bump=.8, bscale=5, col2=(.105, .080, .046), cscale=1.4)

A.SKY.update({
    "burnt": ((.075, .060, .028), [(0, (.16, .10, .035)), (.29, (.50, .25, .055)), (.34, (.92, .52, .13)), (.44, (.60, .42, .13)), (.60, (.16, .32, .18)), (1, (.02, .13, .11))], (-9, 1, 6.5), 2.9, (1, .70, .32)),
    "honey": ((.105, .095, .050), [(0, (.20, .18, .06)), (.28, (.92, .60, .20)), (.36, (.86, .66, .28)), (.52, (.42, .52, .28)), (.75, (.10, .38, .28)), (1, (.02, .22, .20))], (-8, -5, 7), 3.1, (1, .80, .44)),
    "eve": ((.060, .050, .028), [(0, (.06, .05, .02)), (.28, (.52, .18, .030)), (.36, (.74, .32, .06)), (.52, (.22, .22, .10)), (.75, (.03, .12, .09)), (1, (.006, .05, .05))], (-9, 3, 4), 1.5, (1, .56, .22)),
    "ash": ((.095, .095, .062), [(0, (.16, .15, .09)), (.29, (.66, .58, .34)), (.42, (.46, .50, .32)), (.7, (.18, .33, .25)), (1, (.05, .19, .17))], (-7, -4, 9), 2.2, (1, .86, .58)),
    "flood": ((.045, .055, .042), [(0, (.05, .06, .03)), (.29, (.34, .28, .12)), (.42, (.14, .19, .13)), (.7, (.035, .085, .072)), (1, (.010, .034, .034))], (-7, -3, 8), 1.4, (.95, .92, .62)),
    "open": ((.085, .110, .095), [(0, (.10, .22, .18)), (.29, (.70, .78, .52)), (.42, (.24, .58, .48)), (.72, (.03, .32, .33)), (1, (.008, .16, .20))], (7, -6, 9), 3.3, (1, .90, .64)),
    "snowd": ((.080, .095, .085), [(0, (.22, .26, .22)), (.29, (.74, .72, .54)), (.44, (.40, .52, .44)), (.75, (.10, .27, .26)), (1, (.03, .15, .17))], (-8, -4, 6), 2.4, (1, .86, .62)),
})
air, key = A.air, A.key


# ---------------------------------------------------------------- the two
def burghi(pot=True, colander=True):
    """The knight. Loose parts are empties: "kpot" (head), "kcol" (chest); they can be thrown."""
    b = C.robot()
    H, B = bpy.data.objects["b_head"], bpy.data.objects["b_body"]
    if pot:
        E = K.empty("kpot", (0, .02, .375), H)
        E.rotation_euler = (-.08, .07, 0)
        V.lathe("kp", [(.322, .0), (.335, .006), (.335, .020), (.312, .026), (.300, .20), (.285, .232), (.24, .245), (0, .248)], COPPER(), E, n=90, sy=.94)
        V.lathe("kp", [(.300, .0), (.295, .20), (0, .215)], TIN(), E, n=60, sy=.94)
        for a in (-1, 1):                                                    # rivets of the handle
            K.prim("uv_sphere", "kp", BRASS(), E, loc=(a * .035, .292, .13), radius=.013, segments=14, ring_count=8)
        K.tube("kp", [(0, .285, .13), (0, .36, .145), (0, .48, .175), (0, .56, .185)], .024, INK(), E, [.8, 1, 1.1, .9])
        K.prim("torus", "kp", BRASS(), E, loc=(0, .585, .187), rot=(0, PI / 2, 0), major_radius=.022, minor_radius=.006, major_segments=24)
        K.tube("kp", [(0, .0, .245), (.0, -.02, .32), (.03, .04, .40), (.05, .13, .42)], .030, mat("d_plu", (.50, .060, .012), .95, bump=1., bscale=50), E, [.5, 1.1, 1.2, .2])     # a duster as a plume
    if colander:
        G = K.empty("kcol", (0, -.02, .23), B)
        v, f = [], []
        m, n = 14, 44
        for j in range(m):
            th = 1.18 * j / (m - 1)
            for i in range(n):
                a = 2 * PI * i / n
                v.append((.285 * math.sin(th) * math.cos(a), -.262 * math.cos(th) - .012, .275 * math.sin(th) * math.sin(a)))
        f = [(j * n + i, (j + 1) * n + i, (j + 1) * n + (i + 1) % n, j * n + (i + 1) % n) for j in range(m - 1) for i in range(n)]
        o = K.mesh("kc", v, f, TIN(), G)
        o.modifiers.new("s", "SOLIDIFY").thickness = .008
        for th, c in ((.24, 6), (.48, 12), (.72, 16)):
            for i in range(c):
                a = 2 * PI * i / c
                p = Vector((.285 * math.sin(th) * math.cos(a), -.262 * math.cos(th) - .012, .275 * math.sin(th) * math.sin(a)))
                K.prim("uv_sphere", "kc", INK(), G, loc=p + Vector((0, -.004, 0)), scale=(.013, .006, .013), segments=14, ring_count=8)
        K.tube("kc", [(.285 * math.sin(1.18) * math.cos(a), -.262 * math.cos(1.18) - .012, .275 * math.sin(1.18) * math.sin(a)) for a in np.linspace(0, 2 * PI, 41)], .010, BRASS(), G)
        for s in (-1, 1):
            K.tube("kc", [(s * .17, -.16, .20), (s * .17, .0, .275), (s * .15, .16, .22)], .013, LEATH(), G)
    return b


def lid(par=None, s=1.):
    """The shield: the enamel lid of a pot, knob to -y."""
    E = K.empty("lid", (0, 0, 0), par)
    E.scale = (s,) * 3
    o = V.lathe("ld", [(0, .075), (.10, .070), (.20, .046), (.245, .014), (.262, .012), (.262, .0), (.24, .0), (0, .055)], ENAM(), E, n=90)
    o.rotation_euler.x = PI / 2
    K.prim("torus", "ld", BRASS(), E, rot=(PI / 2, 0, 0), loc=(0, -.006, 0), major_radius=.262, minor_radius=.008, major_segments=90)
    K.prim("uv_sphere", "ld", BRASS(), E, loc=(0, -.105, 0), radius=.032, segments=28, ring_count=18)
    K.prim("cylinder", "ld", BRASS(), E, loc=(0, -.080, 0), rot=(PI / 2, 0, 0), radius=.013, depth=.03, vertices=20)
    for a in range(5):                                                       # an oak leaf sunk in the enamel: the coat of arms is a soup plate and steam
        K.prim("uv_sphere", "ld", CREAM(), E, loc=(.145 * math.sin(a * 2 * PI / 5), -.066, .145 * math.cos(a * 2 * PI / 5)), scale=(.018, .006, .018), segments=16, ring_count=8)
    return E


def spoon(par=None, s=1.):
    """The sword: a long soup spoon, handle at the origin, bowl up (+z)."""
    E = K.empty("spn", (0, 0, 0), par)
    E.scale = (s,) * 3
    K.tube("sp", [(0, 0, -.14), (0, .004, .0), (0, .010, .30), (0, 0, .52)], .014, TIN(), E, [1.5, .9, .7, 1.])
    v, f = [], []
    n, m = 30, 9
    for j in range(m):
        r = j / (m - 1)
        for i in range(n):
            a = 2 * PI * i / n
            v.append((.075 * r * math.cos(a), .040 * (1 - r * r), .61 + .105 * r * math.sin(a)))
    f = [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for j in range(m - 1) for i in range(n)]
    o = K.mesh("sp", v, f, TIN(), E)
    o.modifiers.new("s", "SOLIDIFY").thickness = .008
    return E


def ziad(loc=(0, 0, 0), rot=0.):
    """The scholar. S3.wear(z) after K.face() (club.zi does it)."""
    z = C.ziad(loc, rot)
    m, m2 = K.pbr("z_och", (.40, .185, .020), .85, bump=.5, bscale=60, sss=.05), K.pbr("z_mos", (.045, .070, .028), .85, bump=.3, bscale=40)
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
    E = K.empty("zsc", (0, 0, 0))
    m3 = mat("d_scf", (.70, .60, .38), .95, bump=.7, bscale=70)
    for i, (zz, r) in enumerate(((0, .104), (.038, .096))):
        K.prim("torus", "zs", m3, E, loc=(0, .012, zz), rot=(.16, -.06 * (-1) ** i, 0), scale=(1.08, 1, 1), major_radius=r, minor_radius=.029, major_segments=50)
    K.tube("zs", [(-.05, -.10, .0), (-.075, -.150, -.05), (-.070, -.165, -.13), (-.080, -.160, -.20)], .032, m3, E, [.8, 1, 1, .9])
    S3.HATS[z.name] = (E, z.pose.bones["FK-Head"].matrix.inverted() @ Matrix.Translation((0, -.006, 1.480)))
    return z


# ---------------------------------------------------------------- the sleeper
def _skin(name, rough=.55, bump=.55, scale=30., coat=.15, sss=.05, tint=None):
    m = J.skin(name, rough, bump, scale, coat, sss)
    if tint:                                                                 # (colour, amount): stone, gypsum or water over the painted skin
        nt = m.node_tree
        mx = nt.nodes.new("ShaderNodeMix")
        mx.data_type = "RGBA"
        mx.inputs[0].default_value = tint[1]
        mx.inputs[7].default_value = (*tint[0], 1)
        nt.links.new(next(n for n in nt.nodes if n.type == "VERTEX_COLOR").outputs[0], mx.inputs[6])
        nt.links.new(mx.outputs[2], nt.nodes["Principled BSDF"].inputs["Base Color"])
    return m


class Nodo:
    """Borealopelta, 5.4 m, faces -y, stands on z = 0 of its root E.

    set(t, walk=None, look=(yaw, pitch), jaw=0, lid=0..1 closed, breathe=1, tail=0, crouch=0, eye=(x, z)); walk = metres walked (None = stands).
    kind: "live" copper red; "stone" grey brown fossil; front=True keeps only the front half (as it was found), broken at the hip."""

    def __init__(self, loc=(0, 0, 0), rot=0., s=1., kind="live", front=False, legs=True, par=None):
        E = self.E = K.empty("nodo", loc, par)
        E.rotation_euler.z, E.scale = rot, (s,) * 3
        B = self.B = K.empty("nbd", (0, 0, 0), E)
        st_ = kind == "stone"
        sk = _skin("n_sk" + kind, .85 if st_ else .55, .7, 30., .0 if st_ else .15, .0 if st_ else .05, ((.15, .105, .062), .72) if st_ else None)
        ar = _skin("n_ar" + kind, .75 if st_ else .42, .35, 40., .0 if st_ else .35, .0, ((.24, .165, .095), .62) if st_ else None)
        self.sk, self.ar = sk, ar
        body, arm = J.beast("n22_body", sk, B), J.beast("n22_armour", ar, B)
        if front:
            f = lambda c: c.y < .98 + .10 * K.fbm(c.x * 5, c.z * 5, 3, 3)
            K.keep(body, f), K.keep(arm, f)
        self.H = K.empty("nhd", (0, -1.52, .84), B)
        J.beast("n22_head", sk, self.H)
        self.J = K.empty("njw", (0, -.12, -.085), self.H)
        J.beast("n22_jaw", sk, self.J)
        self.EY, self.LD = [], []
        ew, ir, bk = K.pbr("n_ew", (.30, .16, .05), .2, coat=1.), K.pbr("n_ir", (.75, .32, .03), .1, coat=1., emit=(1, .40, .03), es=.10), K.pbr("n_bk", (.004, .003, .002), .04, coat=1.)
        lm = K.pbr("n_lid" + kind, (.20, .14, .085) if st_ else (.20, .055, .018), .6, bump=.4, bscale=60)
        for q in (-1, 1):
            e = K.empty("ney", (q * .178, -.285, .070), self.H)
            e.rotation_euler.z = q * 1.05
            e.scale = (1.35,) * 3
            K.prim("uv_sphere", "ne", ew, e, scale=(.050, .044, .050), segments=36, ring_count=22)
            p = K.empty("npu", (0, 0, 0), e)
            K.prim("uv_sphere", "ne", ir, p, loc=(0, -.030, 0), scale=(.031, .020, .031), segments=30, ring_count=18)
            K.prim("uv_sphere", "ne", bk, p, loc=(0, -.043, 0), scale=(.015, .010, .020), segments=20, ring_count=12)
            K.prim("uv_sphere", "ne", K.pbr("n_gl", (1, .95, .85), .1, emit=(1, .95, .8), es=1.2), p, loc=(.012, -.050, .012), radius=.0055, segments=12, ring_count=8)
            self.EY.append(p)
            for up in (1, -1):
                l = K.empty("nli", (0, 0, 0), e)
                o = K.prim("uv_sphere", "nl", lm, l, scale=(.0600, .0585, .0600), segments=36, ring_count=24)
                K.keep(o, lambda c, up=up: c.z * up > -.02)
                self.LD.append((l, up))
        self.LG = []
        if legs:
            for nm, y, z, ph in (("n22_fore", -.45, .72, 0.), ("n22_hind", 1.12, .76, .5)):
                if front and y > 0:
                    continue
                for q in (-1, 1):
                    e = K.empty("nlg", (q * .50, y, z), E)
                    J.beast(nm, sk, e)
                    self.LG.append((e, ph + (.0 if q < 0 else .5), q, z))

    def set(self, t, walk=None, look=(0, 0), jaw=0., lid=.18, breathe=1., tail=0., crouch=0., eye=(0, 0), stiff=0., low=.3):
        br = math.sin(t * 1.25) * breathe
        bob = 0.
        for e, ph, q, z in self.LG:
            if walk is not None:
                a = (walk / 1.05 + ph) % 1                                    # 60 percent of the step on the ground
                sw = lerp(-1, 1, a / .6) if a < .6 else lerp(1, -1, ease((a - .6) / .4))
                up = math.sin(PI * (a - .6) / .4) if a > .6 else 0
                e.rotation_euler = (.42 * sw - .25 * up, 0, 0)
                e.location.z = z + .07 * up + .03 * abs(sw) * 0
            else:
                e.rotation_euler = (stiff * (.35 if e.location.y < 0 else -.30), q * stiff * -.35, 0)
                e.location.z = z
        if walk is not None:
            bob = .018 * math.sin(2 * PI * walk / 1.05 * 2)
            self.B.rotation_euler = (0, .022 * math.sin(2 * PI * walk / 1.05), .018 * math.sin(2 * PI * walk / 1.05))
        else:
            self.B.rotation_euler = (0, 0, 0)
        self.B.location.z = bob - crouch + .006 * br
        self.B.scale = (1 + .012 * br, 1, 1 + .010 * br)
        self.H.rotation_euler = (look[1] + .03 * br, 0, look[0])
        self.J.rotation_euler.x = jaw
        for p in self.EY:
            p.rotation_euler = (eye[1] * .5, 0, eye[0] * .6)
        for l, up in self.LD:
            l.rotation_euler.x = (lerp(1.25, .02, lid) if up > 0 else lerp(-1.05, -.02, lid + low * (1 - lid))) * -1

    def eye(self, q=1):
        """World place of an eye."""
        bpy.context.view_layer.update()
        return self.H.matrix_world @ Vector((q * .20, -.29, .06))


def chew(t, k=1.):
    return k * (.10 + .10 * math.sin(t * 7.5))


# ---------------------------------------------------------------- the hunter
class Hunter:
    """Acrocanthosaurus, 11 m; root E = the ground under the hip; hip at 2.35. set(t, walk, look, jaw, dip)."""

    def __init__(self, loc=(0, 0, 0), rot=0., s=1.):
        E = self.E = K.empty("hunt", loc)
        E.rotation_euler.z, E.scale = rot, (s,) * 3
        sk = _skin("h_sk", .5, .5, 14., .25, .03)
        B = self.B = K.empty("hbd", (0, 0, 2.35), E)
        J.beast("h22_body", sk, B)
        H = self.H = K.empty("hhd", (0, -3.05, .93), B)
        J.beast("h22_head", sk, H)
        self.J = K.empty("hjw", (0, -.10, -.075), H)
        J.beast("h22_jaw", sk, self.J)
        iv = K.pbr("h_iv", (.80, .66, .42), .3, coat=.5)
        for q in (-1, 1):
            for i in range(11):
                y = -.38 - .075 * i
                w = .185 - .0075 * i + (-.04 if i > 8 else 0)
                l = (.085 + .035 * math.sin(i * 1.7)) * (1 if i < 9 else .8)
                K.prim("cone", "ht", iv, H, loc=(q * w, y, -.085 - l / 2 - .02), rot=(PI + .15, 0, 0), radius1=.021, radius2=.001, depth=l + .05, vertices=14)
                if i < 10:
                    K.prim("cone", "ht", iv, self.J, loc=(q * (w - .035), y + .13, -.01 + l * .35), rot=(-.12, 0, 0), radius1=.017, radius2=.001, depth=l * .8 + .04, vertices=14)
            K.prim("uv_sphere", "he", K.pbr("h_ey", (.9, .55, .06), .1, coat=1., emit=(1, .55, .04), es=.9), H, loc=(q * .235, -.265, .215), scale=(.030, .046, .043), segments=26, ring_count=16)
            K.prim("uv_sphere", "he", K.pbr("n_bk", (.004, .003, .002), .04, coat=1.), H, loc=(q * .258, -.275, .215), scale=(.012, .012, .034), segments=18, ring_count=12)
        self.LG = []
        for q in (-1, 1):
            e = K.empty("hlg", (q * .52, .05, 2.35), E)
            J.beast("h22_leg", sk, e)
            self.LG.append((e, .0 if q < 0 else .5))

    def set(self, t, walk=0., look=(0, 0), jaw=.1, dip=0., sway=1.):
        for e, ph in self.LG:
            a = (walk / 3.6 + ph) % 1
            sw = lerp(-1, 1, a / .6) if a < .6 else lerp(1, -1, ease((a - .6) / .4))
            up = math.sin(PI * (a - .6) / .4) if a > .6 else 0
            e.rotation_euler.x = .50 * sw - .40 * up
            e.location.z = 2.35 + .20 * up
        self.B.rotation_euler = (dip, .02 * math.sin(2 * PI * walk / 3.6), .03 * sway * math.sin(2 * PI * walk / 3.6))
        self.B.location.z = 2.35 + .05 * math.sin(4 * PI * walk / 3.6) + .012 * math.sin(t * 1.4)
        self.H.rotation_euler = (look[1] - dip * .5, 0, look[0])
        self.J.rotation_euler.x = jaw


# ---------------------------------------------------------------- the green land
def greens():
    return [K.pbr("d_gr%d" % i, a, .5, coat=.3, col2=b, cscale=2., sss=.15) for i, (a, b) in enumerate((((.030, .20, .045), (.075, .34, .060)), ((.012, .16, .080), (.030, .28, .13)), ((.16, .28, .025), (.30, .40, .045))))]


class Ferns:
    """Fronds in crowns, instanced. spots = [(x, y, z, size, kind)]: f fern, t tree fern. set(t, k, push=(x, y, r)) sways; push bends them away from a passer-by."""

    def __init__(self, spots, seed=1, pal=None):
        r = random.Random(seed)
        G = pal or greens()
        bark = mat("d_bk", (.13, .060, .030), .95, bump=1., bscale=9, col2=(.070, .034, .018), cscale=5)
        ME = {}
        for k, kw in (("f", dict(L=1., W=.24, bend=1.0, teeth=24)), ("t", dict(L=1.7, W=.42, bend=.85, teeth=28))):
            v, f = J.leaf(k, **kw)
            for i, g in enumerate(G):
                o = K.mesh("lf", v, f, g)
                ME[k, i] = o.data
                bpy.data.objects.remove(o)
        self.P = []
        for x, y, z, s, k in spots:
            E = K.empty("fr", (x, y, z))
            E.scale = (s,) * 3
            h = 0
            if k == "t":
                h = r.uniform(2.4, 3.8)
                K.tube("tr", [(0, 0, -.2), (r.uniform(-.15, .15), 0, h * .5), (0, 0, h)], .14, bark, E, taper=(1.4, .9, .8))
            C_ = K.empty("cr", (0, 0, h), E)
            n, g = (13, r.choice((0, 0, 1, 2))) if k == "f" else (15, r.choice((0, 1)))
            for i in range(n):
                o = bpy.data.objects.new("lv", ME[k, g % len(G)])
                K.link(o, C_)
                o.rotation_euler = (-(r.uniform(-.10, .75) if k == "f" else r.uniform(-.45, .35)), 0, 2 * PI * i / n + r.uniform(-.2, .2))
                o.scale = (r.uniform(.8, 1.15),) * 3
            self.P.append((C_, r.uniform(0, 6), x, y))

    def set(self, t, k=1., push=None):
        for C_, ph, x, y in self.P:
            a, b = .035 * k * math.sin(t * 1.3 + ph), .030 * k * math.sin(t + 2 * ph)
            if push:
                dx, dy = x - push[0], y - push[1]
                d = math.hypot(dx, dy) + 1e-3
                f = .75 * seg(d, push[2] * 1.5, push[2] * .5) / d
                a, b = a - f * dy, b + f * dx
            C_.rotation_euler = (a, b, 0)


HAZE = ((.200, .250, .130), (.360, .360, .190), (.520, .450, .250))


def far(seed=1, conif=90, haze=HAZE):
    """What stands behind the clearing; three kinds, by seed: umbrella pines + round hills; table mountains with a fall; tall firs + ridge. All fade into the warm air."""
    q = random.Random(seed * 31 + 7)
    kd = seed % 3
    n, m = 130, 16
    for l in range(3):
        y0, a, H0 = 26 + 11 * l, .34 + .1 * l, (2.6, 4.6, 7.0)[l]
        v = []
        for i in range(n):
            x = (-44 - 14 * l) + (88 + 28 * l) * i / (n - 1)
            r = .5 + .9 * K.fbm(x * .055 + 9 * l, seed * 1.7, l, 4)
            if kd == 1 and l:
                r = .35 + 1.0 * seg(math.sin(x * .13 + seed + l * 2) + .5 * math.sin(x * .29 + l), .1, .32) + .08 * K.fbm(x * .5, 1, l, 3)
            top = H0 * max(.12, r)
            for j in range(m):
                f = j / (m - 1)
                v.append((x + .5 * K.fbm(x * .4, f * 3, l, 3), y0 + (2.2 if kd == 1 and l else 6) * f + .7 * K.fbm(x * .35, f * 4, l + 5, 3), top * f ** (.55 if kd != 1 else .85) - .3))
        K.mesh("far", v, [(i * m + j, (i + 1) * m + j, (i + 1) * m + j + 1, i * m + j + 1) for i in range(n - 1) for j in range(m - 1)],
               mat("far%d" % l, haze[l], 1., bump=.6, bscale=.8, col2=tuple(c * .72 for c in haze[l]), cscale=.18), None)
    if kd == 2:
        A.Wood(int(conif * .5), seed=seed, box=(-34, 34, 17, 32), kind="green", h=(5.0, 11.), slim=.62)
    bark = mat("d_bk", (.13, .060, .030), .95, bump=1., bscale=9, col2=(.070, .034, .018), cscale=5)
    cr = [mat("um%d" % i, c, .85, bump=1.8, bscale=5, col2=tuple(.45 * x for x in c), cscale=4) for i, c in enumerate(((.075, .165, .035), (.13, .21, .040), (.045, .135, .055)))]
    ME = []
    for i in range(3):
        o = K.prim("uv_sphere", "um", cr[i], None, segments=36, ring_count=20)
        for vv in o.data.vertices:
            c = vv.co
            k = 1 + .30 * K.fbm(c.x * 2.6 + i, c.y * 2.6, c.z * 2.6, 4)
            vv.co = (c.x * k, c.y * k, max(-.35, c.z) * k)
        ME.append(o.data)
        bpy.data.objects.remove(o)
    for i in range((26, 16, 7)[kd]):
        x, y = q.uniform(-24, 24), q.uniform(13, 26)
        h_, l = q.uniform(4.5, 8.5), q.uniform(-.9, .9)
        K.tube("um", [(x, y, -.2), (x + .25 * l, y, h_ * .5), (x + l, y, h_)], .16, bark, None, taper=(1.6, .9, .6))
        for j in range(q.randint(4, 7)):
            a, d, u = q.uniform(0, 6.28), q.uniform(.0, 1.7), q.uniform(-.9, .35)
            c = (x + l + d * math.cos(a), y + d * math.sin(a), h_ + u)
            K.tube("um", [(x + l * .8, y, h_ * .82), c], .06, bark, None, taper=(1, .4))
            o = bpy.data.objects.new("um", ME[(i + j) % 3])
            K.link(o, None)
            o.location, o.scale, o.rotation_euler = c, (q.uniform(.8, 1.4), q.uniform(.8, 1.3), q.uniform(.26, .42)), (0, 0, a)


def land(look="honey", k=1., seed=3, ferns=60, trees=9, clear=1.4, y=(0.2, 15), conif=90, path=None, water=False, amp=.10, near=True):
    """The Cretaceous of Alberta: moss and ferns, tree ferns, tall conifers behind. path(y) -> x of a free way. Returns (h, Ferns)."""
    air(look, k)
    g = mat("d_gnd" + look, (.060, .110, .028), .95, bump=.8, bscale=6, col2=(.115, .090, .034), cscale=.8)
    h = A.ground((90, 70), 30, amp, seed, g, 170)
    q = random.Random(seed)
    P = []
    p_ = path or (lambda v: 0.)
    ferns = int(ferns * 1.7)
    while len(P) < ferns:
        a, b = q.uniform(-9, 9), y[0] + (y[1] - y[0]) * q.random() ** 1.25
        if abs(a - p_(b)) < clear + .04 * b:
            continue
        P.append((a, b, h(a, b) - .02, q.uniform(.30, .95), "f"))
    n = 0
    while n < trees:
        a, b = q.uniform(-11, 11), q.uniform(3.5, y[1] + 3)
        if abs(a - p_(b)) < clear + 1.6:
            continue
        P.append((a, b, h(a, b), q.uniform(.75, 1.25), "t"))
        n += 1
    if near:
        P += [(-1.9, -1.0, h(-1.9, -1.), .55, "f"), (2.0, -.9, h(2., -.9), .6, "f")]
    F_ = Ferns(P, seed)
    if conif:
        far(seed, conif)
    return h, F_


def trail(P):
    """Smooth way through the points: f(u) -> (x, y), heading angle for a beast that faces -y."""
    P = np.array(P, float)
    T = np.linspace(0, len(P) - 1, 200)
    X = np.stack([np.interp(T, range(len(P)), P[:, i]) for i in range(2)], 1)
    for _ in range(60):
        X[1:-1] = (X[:-2] + 2 * X[1:-1] + X[2:]) / 4
    L = np.r_[0, np.cumsum(np.linalg.norm(np.diff(X, axis=0), axis=1))]

    def f(d):
        d = min(max(d, 0), L[-1] - 1e-3)
        x, y = np.interp(d, L, X[:, 0]), np.interp(d, L, X[:, 1])
        x2, y2 = np.interp(d + .3, L, X[:, 0]), np.interp(d + .3, L, X[:, 1])
        x1, y1 = np.interp(d - .3, L, X[:, 0]), np.interp(d - .3, L, X[:, 1])
        return x, y, math.atan2(x2 - x1, -(y2 - y1))
    f.L = L[-1]
    return f


# ---------------------------------------------------------------- the mine
def mine(k=1., sleeper=True, timber=True, wall_y=3.0, seed=1, stones=46, dig=None):
    """A gallery: dark rock, timber, warm lamps. The sleeper lies in the back wall, head to the left. Returns the Nodo (or None)."""
    air("dusk", .10 * k)
    K.world((.030, .022, .013), 1)
    n, m_ = 150, 56
    v = []
    for i in range(n):
        x = -8 + 16 * i / (n - 1)
        for j in range(m_):
            a = lerp(-.12, 1., j / (m_ - 1))
            y, z = (wall_y + .35 * K.fbm(x * .8, a * 3, seed, 3), 3.9 * a) if a < .8 else (wall_y - (a - .8) * 26, 3.12 + .5 * math.sin((a - .8) * 7))
            r = .26 * K.fbm(x * 1.3, a * 6, 7 + seed, 4)
            v.append((x + r * .5, y + r, max(-.05, z + r * .6) if a > 0 else -.05))
    K.mesh("rk", v, [(i * m_ + j, (i + 1) * m_ + j, (i + 1) * m_ + j + 1, i * m_ + j + 1) for i in range(n - 1) for j in range(m_ - 1)], ROCK(), None)
    A.ground((18, 11), 1.5, .07, 5, ROCK())
    q = random.Random(9 + seed)
    for i in range(stones):
        r = q.uniform(.04, .20)
        x, y = q.uniform(-5, 5), q.uniform(-1.0, wall_y - .5)
        if abs(x) < 1.1 and y < 1.4:
            continue
        stone((x, y, r * .4), r, i)
    if timber:
        for x in (-3.9, 3.7):
            for y in (wall_y - .45, -.9):
                K.prim("cube", "tm", WALN(), None, loc=(x, y, 1.55), scale=(.12, .12, 1.55), size=2, bevel=.02)
            K.prim("cube", "tm", WALN(), None, loc=(x, .8, 3.05), scale=(.14, 2.2, .12), size=2, bevel=.02)
    for x, w_ in ((-2.8, 80), (.4, 110), (3.0, 70)):
        K.light("AREA", (x, -.2, 2.9), w_ * k, (1, .74, .42), 1.1, (x, wall_y - .8, .5)).visible_glossy = False
    K.light("AREA", (5.5, -3.5, 3.4), 210 * k, (.30, 1, .72), 2., (0, wall_y - .6, .6)).visible_glossy = False
    if sleeper:
        N = Nodo((-.15, wall_y - .52, -.36), -PI / 2 - .10, 1.0, "stone", front=True, legs=False)
        N.set(0, lid=1., breathe=0, crouch=0)
        return N


def stone(loc, r, seed=1, m=None, flat=.8, par=None):
    o = K.prim("ico_sphere", "stn", m or ROCK(), par, loc=loc, scale=(r, r * (.7 + .4 * ((seed * 37) % 10) / 10), r * flat), rot=(0, 0, seed * 1.3), subdivisions=3, radius=1)
    for c in o.data.vertices:
        c.co *= 1 + .28 * K.fbm(c.co.x * 2 + seed, c.co.y * 2, c.co.z * 2, 2)
    return o


def lamp(par=None, s=1., watt=40):
    """A miner's lantern, hangs from its ring at the origin. Returns (empty, light)."""
    E = K.empty("lam", (0, 0, 0), par)
    E.scale = (s,) * 3
    K.prim("cylinder", "lm", BRASS(), E, loc=(0, 0, -.33), radius=.080, depth=.05, vertices=40, bevel=.01)
    K.prim("uv_sphere", "lm", AMB(), E, loc=(0, 0, -.23), scale=(.050, .050, .075), segments=26, ring_count=16)
    K.prim("cylinder", "lm", BRASS(), E, loc=(0, 0, -.125), radius=.066, depth=.03, vertices=40, bevel=.008)
    for a in range(4):
        K.prim("cylinder", "lm", BRASS(), E, loc=(.066 * math.cos(a * PI / 2 + .4), .066 * math.sin(a * PI / 2 + .4), -.225), radius=.005, depth=.19, vertices=10)
    K.tube("lm", [(-.055, 0, -.12), (-.04, 0, -.03), (0, 0, 0), (.04, 0, -.03), (.055, 0, -.12)], .006, BRASS(), E)
    L = K.light("POINT", (0, -.02, -.23), watt, (1, .68, .30), .08, parent=E) if watt else None
    return E, L


def worker(loc, rot=0., s=1., coat=(.46, .22, .05), beard=(.10, .05, .02), beam=0):
    """A worker of the mine with a helmet; beam > 0: its lamp shines."""
    m = A.Man(loc, rot, coat, (.40, .20, .10), None, beard, pants=(.05, .06, .045), s=s)
    V.lathe("mh", [(.21, .215), (.215, .222), (.168, .225), (.165, .29), (.12, .345), (0, .365)], mat("d_hel", (.60, .27, .03), .35, coat=.6), m.H, n=60)
    K.prim("cylinder", "mh", STEEL(), m.H, loc=(0, -.165, .275), rot=(PI / 2, 0, 0), radius=.045, depth=.05, vertices=36)
    K.prim("uv_sphere", "mh", K.pbr("d_hl", (1, .84, .50), .2, emit=(1, .72, .30), es=5.), m.H, loc=(0, -.188, .275), scale=(.036, .012, .036), segments=26, ring_count=14)
    if beam:
        l = K.light("SPOT", (0, -.21, .275), beam, (1, .80, .46), .04)
        l.parent = m.H
        l.rotation_euler = (PI / 2 - .12, 0, 0)
        l.data.spot_size, l.data.spot_blend = 1.1, .5
    return m


def arm(b, LD=None, SP=None, yaw=0., tip=0., ld=(0, -.10, .02), sway=0.):
    """After club.bu: the lid sits in his left claw (picture left), the spoon in the other."""
    bpy.context.view_layer.update()
    r = b.rotation_euler.z
    M_ = Matrix.Rotation(r, 3, "Z")
    if LD:
        LD.location = bpy.data.objects["b_hand.-1"].matrix_world.translation + M_ @ Vector(ld)
        LD.rotation_euler = (0, sway, r + yaw)
    if SP:
        SP.location = bpy.data.objects["b_hand.1"].matrix_world.translation + M_ @ Vector((0, -.03, -.03))
        SP.rotation_euler = (tip, sway, r)


# ---------------------------------------------------------------- machines of the mine
class Shovel:
    """A mining shovel as high as a house, seen from inside the pit: bucket with teeth on a long boom. E = the pivot; dig(k): 0 back .. 1 teeth in the wall."""

    def __init__(self, loc=(0, 0, 0), rot=0., s=1., lamps=220):
        E = self.E = K.empty("shv", loc)
        E.rotation_euler.z, E.scale = rot, (s,) * 3
        y, d, st_ = mat("d_yel", (.62, .30, .018), .45, coat=.35, bump=.25, bscale=10, col2=(.40, .17, .016), cscale=3), mat("d_drk", (.045, .040, .034), .6), K.pbr("d_shs", (.34, .33, .29), .38, metal=1., bump=.5, bscale=9)
        K.prim("cube", "sh", y, E, loc=(0, 2.4, 1.9), scale=(1.15, 1.5, .85), size=2, bevel=.08)
        K.prim("cube", "sh", d, E, loc=(0, 2.4, 1.0), scale=(.95, 1.3, .12), size=2, bevel=.05)
        K.prim("cube", "sh", K.pbr("d_cab", (.10, .14, .11), .06, coat=1., emit=(1, .72, .34), es=.35), E, loc=(-.62, .92, 2.25), scale=(.42, .05, .36), size=2, bevel=.03)
        for q in (-1, 1):
            K.prim("cube", "sh", d, E, loc=(q * 1.05, 2.4, .42), scale=(.30, 1.75, .42), size=2, bevel=.16)
            for i in range(12):
                K.prim("cube", "sh", st_, E, loc=(q * 1.05, .85 + .28 * i, .84), scale=(.33, .10, .035), size=2, bevel=.01)
            K.prim("uv_sphere", "sh", K.pbr("d_hl", (1, .84, .50), .2, emit=(1, .72, .30), es=5.), E, loc=(q * .85, .88, 1.55), scale=(.13, .05, .13), segments=30, ring_count=16)
            if lamps:
                l = K.light("SPOT", (q * .85, .80, 1.55), lamps, (1, .80, .46), .10, parent=E)
                l.rotation_euler = (PI / 2 - .10, 0, PI)
                l.rotation_euler = (PI / 2 - .10, 0, 0)
                l.data.spot_size, l.data.spot_blend = .9, .6
        self.a = K.empty("sha", (.25, 1.2, 1.9), E)
        self.boom = K.prim("cube", "sh", y, self.a, loc=(0, -1.05, .55), rot=(-.42, 0, 0), scale=(.16, 1.25, .20), size=2, bevel=.05)
        self.b = K.empty("shb", (0, -2.15, 1.05), self.a)
        K.prim("cylinder", "sh", st_, self.b, rot=(0, PI / 2, 0), radius=.17, depth=.50, vertices=40)
        K.prim("cube", "sh", y, self.b, loc=(0, -.05, -.75), rot=(.05, 0, 0), scale=(.13, .15, .85), size=2, bevel=.04)
        c = self.c = K.empty("shc", (0, -.08, -1.55), self.b)
        K.prim("cylinder", "sh", st_, c, rot=(0, PI / 2, 0), radius=.12, depth=.60, vertices=36)
        v, f = [], []
        n = 22
        for x in (-.62, .62):                                                # the bucket: a shell round the pivot
            for r in (.95, .87):
                for i in range(n):
                    a = lerp(-.45, 2.55, i / (n - 1))
                    v.append((x, -.10 - r * math.sin(a) * .92, -.25 - r * math.cos(a) * .85))
        q = lambda s_, r_, i: (s_ * 2 + r_) * n + i
        for i in range(n - 1):
            f += [(q(0, 0, i), q(0, 0, i + 1), q(1, 0, i + 1), q(1, 0, i)), (q(0, 1, i), q(1, 1, i), q(1, 1, i + 1), q(0, 1, i + 1))]
        K.mesh("sh", v, f, st_, c)
        for x in (-.62, .62):
            w = [(x, -.10 - .95 * math.sin(a) * .92, -.25 - .95 * math.cos(a) * .85) for a in np.linspace(-.45, 2.55, n)]
            o = K.mesh("sh", w, [tuple(range(n))], st_, c, smooth=False)
            o.modifiers.new("s", "SOLIDIFY").thickness = .06
        for i in range(6):
            a = 2.55
            K.prim("cone", "sh", K.pbr("d_too", (.62, .58, .48), .3, metal=1.), c, loc=(-.52 + 1.04 * i / 5, -.10 - .95 * math.sin(a) * .92 - .10, -.25 - .95 * math.cos(a) * .85 + .10), rot=(.65, 0, 0), scale=(1, .6, 1), radius1=.085, radius2=.022, depth=.34, vertices=4)

    def dig(self, k, shake=0., t=0.):
        q = shake * math.sin(t * 60)
        self.a.rotation_euler.x = lerp(-.30, .16, k) + .012 * q
        self.b.rotation_euler.x = lerp(.75, -.35, k) + .012 * q
        self.c.rotation_euler.x = lerp(.55, -.15, k) + .02 * q


class Burst:
    """Stones that fly from p at t0 with gravity and stay on the floor."""

    def __init__(self, p, n=26, seed=1, v=(1.8, 2.4), r=(.03, .13), way=(0, -1, .6), m=None, floor=0., spread=1.):
        q = random.Random(seed)
        self.p, self.fl = Vector(p), floor
        self.S = []
        for i in range(n):
            a = q.uniform(*r)
            o = stone((0, 0, -50), a, i + seed * 7, m)
            d = Vector(way).normalized() * q.uniform(*v) + Vector((q.gauss(0, .8), q.gauss(0, .5), q.uniform(-.2, 1.2))) * spread
            self.S.append((o, d, a, Vector((q.gauss(0, .3), q.gauss(0, .1), q.gauss(0, .3))) * spread, q.uniform(-6, 6)))

    def set(self, s):
        for o, d, a, off, w in self.S:
            o.hide_render = s < 0
            if s < 0:
                continue
            p0 = self.p + off
            z0, g = max(p0.z, self.fl + a), 6.5
            tl = (d.z + math.sqrt(d.z ** 2 + 2 * g * (z0 - self.fl - a * .6))) / g
            u = min(s, tl)
            o.location = (p0.x + d.x * u, p0.y + d.y * u, z0 + d.z * u - g / 2 * u * u)
            if s > tl:
                k = 1 - math.exp(-3 * (s - tl))
                o.location.x += d.x * .22 * k
                o.location.y += d.y * .22 * k
            o.rotation_euler = (w * u, w * .7 * u, w)


def dust(n=500, c=(0, 0, .5), r=(1.6, .8, .8), seed=1, col=(.42, .32, .18), es=.12):
    """A cloud of dust. Returns f(s, k): s = seconds since the blow (it swells and thins)."""
    D = W.Dots(n, col, es, "dst")
    q = np.random.default_rng(seed)
    P, z = q.normal(0, .5, (n, 3)), q.random(n)

    def f(s, k=1.):
        if s < 0:
            D.set(np.zeros((n, 3)) - 99, .0001)
            return
        g = 1 - math.exp(-2.2 * s)
        D.set(np.array(c) + P * np.array(r) * (.15 + 1.2 * g) + np.column_stack([.1 * np.sin(s + z * 9), 0 * z, .25 * g * z]), k * .0125 * (.4 + z) * max(.0, math.exp(-.55 * s)) + 1e-4)
    return f


def chain_(a, b, n=None, par=None, r=.045, m=None):
    """Links of a chain between two points."""
    a, b = Vector(a), Vector(b)
    n = n or max(3, int((b - a).length / (r * 2.6)))
    O = []
    d = (b - a).to_track_quat("Z", "Y")
    for i in range(n):
        o = K.prim("torus", "chn", m or STEEL(), par, loc=a.lerp(b, (i + .5) / n), scale=(.62, 1, 1.), major_radius=r, minor_radius=r * .26, major_segments=20, minor_segments=8)
        o.rotation_mode = "QUATERNION"
        o.rotation_quaternion = d @ Matrix.Rotation(PI / 2 * (i % 2), 3, "Z").to_quaternion() @ Matrix.Rotation(PI / 2, 3, "Y").to_quaternion()
        o.scale = (1, .62, 1)
        O.append(o)
    return O


class Mummy:
    """The sleeper wrapped in plaster: a white lump with bands of burlap; one spike sticks out."""

    def __init__(self, loc=(0, 0, 0), rot=0., s=1.):
        E = self.E = K.empty("mum", loc)
        E.rotation_euler.z, E.scale = rot, (s,) * 3
        o = J.beast("n22_body", GIPS(), E)
        K.keep(o, lambda c: c.y < 1.05)
        for v in o.data.vertices:
            c = v.co
            k = 1.10 + .05 * K.fbm(c.x * 2.5, c.y * 2.5, c.z * 2.5, 3)
            v.co = (c.x * k * 1.05, c.y * 1.02, .86 + (c.z - .86) * k * 1.06)
        g2 = mat("d_gi2", (.60, .52, .36), .95, bump=1., bscale=60)
        for i, y in enumerate(np.linspace(-1.45, .95, 13)):
            r = float(np.interp(y, (-1.6, -1.2, -.8, -.4, 0, .5, 1.05), (.24, .32, .46, .72, .76, .78, .76)))
            h = float(np.interp(y, (-1.6, -1.2, -.8, -.4, 0, .5, 1.05), (.25, .32, .42, .52, .56, .58, .56)))
            P = [(r * 1.10 * math.cos(a), y + .10 * math.sin(a + i) + .05, .87 + h * 1.10 * math.sin(a)) for a in np.linspace(0, 2 * PI, 33)]
            q = K.tube("mm", P, .035, g2 if i % 3 == 1 else GIPS(), E)
        K.prim("uv_sphere", "mm", GIPS(), E, loc=(0, -1.78, .84), scale=(.27, .36, .24), segments=40, ring_count=24)
        K.prim("uv_sphere", "mm", GIPS(), E, loc=(0, 1.02, .87), scale=(.80, .14, .60), segments=40, ring_count=24)


def truck(loc=(0, 0, 0), rot=0., s=1., col=(.40, .055, .015)):
    """A long flat lorry; faces -y; bed at z = 1.02, from y = .2 to 5. Returns (E, wheels)."""
    E = K.empty("trk", loc)
    E.rotation_euler.z, E.scale = rot, (s,) * 3
    c, d, g = mat("d_trc", col, .3, coat=.8), mat("d_drk", (.045, .040, .034), .6), K.pbr("d_wnd", (.05, .10, .09), .04, coat=1.)
    K.prim("cube", "tr", c, E, loc=(0, -.95, 1.55), scale=(.95, .72, .85), size=2, bevel=.14)
    K.prim("cube", "tr", g, E, loc=(0, -1.63, 1.85), scale=(.80, .06, .36), size=2, bevel=.05)
    for q in (-1, 1):
        K.prim("cube", "tr", g, E, loc=(q * .92, -1.0, 1.85), scale=(.06, .42, .32), size=2, bevel=.05)
        K.prim("uv_sphere", "tr", K.pbr("d_hl", (1, .84, .50), .2, emit=(1, .72, .30), es=5.), E, loc=(q * .66, -1.66, .95), scale=(.13, .05, .13), segments=26, ring_count=14)
        K.prim("cylinder", "tr", STEEL(), E, loc=(q * .80, -.12, 2.2), radius=.06, depth=1.7, vertices=26)
    K.prim("cube", "tr", STEEL(), E, loc=(0, -1.70, 1.20), scale=(.50, .03, .22), size=2, bevel=.02)
    K.prim("cube", "tr", STEEL(), E, loc=(0, -1.75, .62), scale=(.98, .06, .10), size=2, bevel=.04)
    K.prim("cube", "tr", WALN(), E, loc=(0, 2.6, .96), scale=(1.05, 2.6, .06), size=2, bevel=.02)
    K.prim("cube", "tr", d, E, loc=(0, 1.9, .74), scale=(.45, 3.2, .14), size=2, bevel=.03)
    WH = []
    for y in (-.95, 1.3, 3.6, 4.6):
        for q in (-1, 1):
            w = K.empty("trw", (q * .86, y, .44), E)
            K.prim("cylinder", "tr", d, w, rot=(0, PI / 2, 0), radius=.44, depth=.30, vertices=60, bevel=.06)
            K.prim("cylinder", "tr", BRASS(), w, loc=(q * .13, 0, 0), rot=(0, PI / 2, 0), radius=.20, depth=.08, vertices=40, bevel=.02)
            for a in range(6):
                K.prim("uv_sphere", "tr", d, w, loc=(q * .175, .12 * math.cos(a * PI / 3), .12 * math.sin(a * PI / 3)), radius=.022, segments=10, ring_count=6)
            WH.append(w)
    return E, WH


class Block:
    """The stone with the sleeper in it, on chains; E = the point of the hook, the block hangs 2.4 below. crack(k): 0 whole .. 1 fallen apart into four pieces."""

    def __init__(self, loc=(0, 0, 5), s=1., seed=2):
        E = self.E = K.empty("blk", loc)
        E.scale = (s,) * 3
        cut = (-9, -1.15, -.30, .40, 9)
        self.P = []
        src = [("n22_body", _skin("n_skstone", .85, .7, 30., 0, 0, ((.15, .105, .062), .72))), ("n22_armour", _skin("n_arstone", .75, .35, 40., 0, 0, ((.24, .165, .095), .62)))]
        cake = mat("d_cak", (.34, .22, .11), 1., bump=1.2, bscale=26, col2=(.22, .13, .06), cscale=9)
        for i in range(4):
            p = K.empty("bkp", (0, 0, -2.75), E)
            a, b = cut[i], cut[i + 1]
            w = lambda c: .10 * K.fbm(c.x * 4 + 3, c.z * 4, seed, 3)
            for nm, m in src:
                o = J.beast(nm, m, p, loc=(0, 0, -.70))
                K.keep(o, lambda c: a + w(c) < c.y < min(b, 1.0) + w(c))
            y0, y1 = max(a, -1.95), min(b, 1.15)
            v, f = [], []
            n, k = 14, 30
            for u in range(n):
                y = lerp(y0, y1, u / (n - 1))
                for j in range(k):
                    g = 2 * PI * j / k
                    X, Z = 1.02 * math.cos(g), -.30 + .42 * math.sin(g)
                    X, Z = X * (1 + .16 * K.fbm(y * 1.5, g * 1.2, seed, 4)), Z + (.10 * K.fbm(y * 2, g * 2, seed + 4, 4))
                    v.append((X, y + w(Vector((X, 0, Z))) * (u in (0, n - 1)), Z))
            f = [(u * k + j, u * k + (j + 1) % k, (u + 1) * k + (j + 1) % k, (u + 1) * k + j) for u in range(n - 1) for j in range(k)]
            K.mesh("bk", v, f, ROCK(), p)
            for u in (0, n - 1):
                K.mesh("bk", v[u * k:u * k + k], [tuple(range(k))], cake, p, smooth=False)
            self.P.append(p)
        self.C = []
        for x, y in ((-.9, -1.3), (.9, -1.3), (-.9, .8), (.9, .8)):
            self.C += chain_((0, 0, 0), (x, y, -2.75), None, E, .055)
        K.prim("torus", "hk", STEEL(), E, loc=(0, 0, .10), rot=(PI / 2, 0, 0), major_radius=.13, minor_radius=.035, major_segments=40)

    def crack(self, k, fall=0., floor=-4.6):
        D = ((-.05, -.34, -.02, .10), (.10, -.10, .04, -.16), (-.12, .10, .0, .14), (.06, .34, -.03, -.12))
        for p, (dx, dy, dz, r) in zip(self.P, D):
            g = min(1, fall)
            p.location = (dx * k + dx * 3 * g, dy * k + dy * 1.6 * g, lerp(-2.75 + dz * k, floor, g * g))
            p.rotation_euler = (r * k + 1.6 * r * g, r * .6 * k + 2 * r * g, r * .5 * k)
