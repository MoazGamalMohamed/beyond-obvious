"""The kit of film 37 «حفلة كل سبعة عشر عاما»: the band that sleeps under a quiet street for seventeen years.

Look: a blue-green dusk with amber windows over soft lawns; clay rooms lit by honey lamps under the grass; tree crowns in low gold light. The stars are periodical cicadas: dark bodies, red eyes, amber veins. Everything faces -y."""
import math
import random

try:
    import bpy
    import godwit as P
    import grove as GR
    import kit as K
    import lost as O
    import milpa as M
    import neigh as G
    import numpy as np
    import oklo as OK
    import cola as CO
    import rogue as U
    import taiga as A
    import villa as V
    from mathutils import Vector
    from milpa import glow
    from rogue import CREAM, GOLD, IRON, SAFF, TERRA, ball, box, cyl, ease, folk, lerp, mat, ring, seg                             # noqa: F401
    A.SKY.update({
        "eve37": ((.090, .105, .075), [(0, (.030, .035, .015)), (.27, (1., .44, .085)), (.33, (.62, .42, .13)), (.44, (.12, .27, .19)), (1, (.012, .070, .085))], (-6, 2, 3.5), 1.6, (1, .70, .38)),
        "nit37": ((.050, .066, .052), [(0, (.012, .016, .010)), (.27, (.20, .15, .05)), (.35, (.045, .115, .085)), (.55, (.010, .050, .052)), (1, (.003, .012, .018))], (-5, -6, 8), .85, (.82, 1, .84)),
        "gol37": ((.170, .150, .085), [(0, (.10, .07, .02)), (.27, (1., .66, .18)), (.36, (.72, .58, .20)), (.52, (.16, .38, .24)), (1, (.020, .15, .15))], (-6, -1, 5), 3.4, (1, .82, .48)),
        "sum37": ((.150, .150, .085), [(0, (.06, .07, .02)), (.27, (.80, .74, .34)), (.36, (.40, .60, .40)), (.52, (.09, .36, .31)), (1, (.012, .15, .18))], (6, -3, 7), 3.2, (1, .90, .64)),
        "und37": ((.050, .036, .020), [(0, (.012, .007, .004)), (.4, (.050, .028, .012)), (1, (.016, .010, .006))], (-4, -6, 7), .25, (1, .80, .50))})
except ImportError:                                                 # finish.py reads scene files outside Blender
    pass
PI = math.pi


# ---------------------------------------------------------------- the two heroes
def ziad(loc=(0, 0, 0), rot=0.):
    """Ziad the stage hand: a deep teal jumper, dark earth trousers, the honey scarf."""
    z = M.ziad(loc, rot)
    for n, c, c2 in (("z_c25", (.020, .125, .120), (.012, .085, .085)), ("z_o25", (.15, .085, .040), (.10, .058, .028))):
        for m in bpy.data.materials:
            if m.name.startswith(n):
                for nd in m.node_tree.nodes:
                    if nd.type == "VALTORGB":
                        nd.color_ramp.elements[0].color, nd.color_ramp.elements[-1].color = (*c, 1), (*c2, 1)
                i = m.node_tree.nodes["Principled BSDF"].inputs["Base Color"]
                if not i.is_linked:
                    i.default_value = (*c, 1)
    return z


def SEQ():
    """Gold sequins."""
    return mat("n_seq", (.95, .52, .070), .26, .42, bump=1.0, bscale=46, kind="voronoi", coat=.5)


def burghi(jacket=True, phones=True, bow=True):
    """Burghi the manager: a golden sequin jacket that does not close, a black bow tie, a headset with a microphone."""
    b = P.burghi(cap=False, pillow=False)
    H_, B = bpy.data.objects["b_head"], bpy.data.objects["b_body"]
    if jacket:
        o = K.prim("uv_sphere", "jck", SEQ(), B, loc=(0, 0, .20), scale=(.296, .262, .292), segments=90, ring_count=60)
        K.keep(o, lambda c: not (c.y < 0 and abs(c.x) < .24 + .30 * max(0, -c.z)) and c.z < .86)
        o.modifiers.new("th", "SOLIDIFY").thickness = .04
        for s in (-1, 1):                                                       # lapels
            K.mesh("lap", [(s * .02, -.272, .235), (s * .10, -.262, .41), (s * .185, -.215, .40), (s * .165, -.250, .275)], [(0, 1, 2, 3)], mat("n_lap", (.62, .30, .035), .35, .3, coat=.8), B, smooth=False).modifiers.new("th", "SOLIDIFY").thickness = .012
            cyl(SEQ(), bpy.data.objects["b_arm.%d" % s], (s * .055, -.01, -.05), .046, .13, (0, -s * .82, 0), bevel=.012, name="slv")
    if bow:
        for s in (-1, 1):
            ball(mat("n_bow", (.42, .075, .018), .4, coat=.6), B, (s * .052, -.262, .425), (.052, .018, .034), (0, s * .15, 0), "bow")
        ball(mat("n_bow", (.42, .075, .018), .4, coat=.6), B, (0, -.270, .425), (.018, .018, .020), name="bow")
    if phones:
        q = [(.352 * math.cos(a), 0, .22 + .36 * math.sin(a)) for a in np.linspace(0, PI, 17)]
        K.tube("hds", q, .018, IRON(), H_)
        for s in (-1, 1):
            cyl(IRON(), H_, (s * .365, 0, .22), .098, .060, (0, PI / 2, 0), bevel=.018, name="hds")
            cyl(SAFF(), H_, (s * .398, 0, .22), .060, .012, (0, PI / 2, 0), bevel=.004, name="hds")
        K.tube("hds", [(-.37, -.02, .17), (-.36, -.17, .07), (-.24, -.27, .03), (-.13, -.31, .045)], .010, IRON(), H_)
        ball(mat("n_mic", (.03, .03, .025), .9, bump=.8, bscale=60), H_, (-.115, -.315, .050), (.034, .028, .028), name="hds")
    return b


def clip(par=None, s=1.):
    """The manager's clipboard: honey wood, a sheet, a brass clip. Faces -y."""
    E = K.empty("clp", (0, 0, 0), par)
    E.scale = (s,) * 3
    box(O.WOOD(1), E, (0, 0, 0), (.26, .014, .36), bevel=.006)
    box(CREAM(), E, (0, -.009, -.012), (.225, .003, .30), bevel=.001)
    box(GOLD(), E, (0, -.014, .162), (.11, .016, .034), bevel=.005)
    for i in range(7):
        box(mat("n_lin", (.06, .05, .03), .9), E, (-.02 * (i % 2), -.0115, .10 - .034 * i), (.17 - .04 * (i % 2), .001, .007), bevel=0)
    return E


# ---------------------------------------------------------------- the stars
def _skin(kind):
    if kind == "nymph":
        return dict(b=mat("n_nb", (.42, .185, .045), .42, bump=.35, bscale=22, col2=(.58, .29, .085), cscale=6, coat=.45, sss=.12), d=mat("n_nd", (.24, .095, .022), .45, coat=.4), l=mat("n_nl", (.50, .23, .055), .4, coat=.5), v=None)
    if kind == "pale":
        return dict(b=mat("n_pb", (.88, .76, .50), .42, bump=.15, bscale=16, col2=(.94, .84, .60), cscale=5, coat=.35, sss=.35), d=mat("n_pd", (.80, .62, .34), .45, coat=.3), l=mat("n_pl", (.90, .74, .44), .4, coat=.4), v=mat("n_pv", (.96, .84, .52), .5))
    if kind == "husk":
        return dict(b=mat("n_hb", (.66, .32, .070), .28, coat=.7, alpha=.52, bump=.3, bscale=18), d=mat("n_hd", (.50, .22, .045), .3, coat=.6, alpha=.7), l=mat("n_hl", (.62, .30, .065), .3, coat=.6, alpha=.75), v=None)
    return dict(b=mat("n_ab", (.018, .026, .022), .24, coat=.8, bump=.25, bscale=26, col2=(.040, .050, .036), cscale=7), d=mat("n_ad", (.72, .245, .020), .35, coat=.6), l=mat("n_al", (.80, .27, .022), .35, coat=.6), v=mat("n_av", (.95, .36, .030), .4, coat=.4))


def _wingshape(L=1.10, w=.40, n=34):
    """The outline of a fore wing in its plane: x along (root to tip), y across. Upper edge almost straight, lower edge round."""
    x = np.linspace(0, 1, n)
    up = .055 * np.sin(PI * x) ** .8 + .03 * x
    lo = -(w / L) * np.sin(PI * np.clip(x, 0, 1) ** .72) ** .62 * (1 - .35 * (1 - x) ** 2)
    up[-1] = lo[-1] = .5 * (up[-1] + lo[-1])
    return x * L, up * L, lo * L


class Zeez:
    """One cicada, about 1 long at s = 1, faces -y. kind: nymph (a digger, no wings), pale (just out of the suit), adult, husk (an empty suit).

    pose(t, loc, rot, stand 0..1 (upright, belly to us), climb (on a wall, back to us), wide, look (x, z), blink, brow, nod, yaw, tilt, sing 0..1, wing 0 folded .. 1 spread, grow (pale wings), walk, arms=((x, y, z), (x, y, z)) offsets of the front feet, red 0..1 (the nymph's eyes))"""

    def __init__(self, kind="adult", s=1., mic=False, detail=1, eye=None):
        self.k, self.s, C = kind, s, _skin(kind)
        E = self.E = K.empty("ziz", (0, 0, 0))
        E.scale = (s,) * 3
        ny = kind in ("nymph", "husk")
        q = 24 if detail == 0 else 48
        bl = lambda m, p, l, sc, r=(0, 0, 0): K.prim("uv_sphere", "zzb", m, p, loc=l, rot=r, scale=sc, segments=q, ring_count=q // 2 + 4)   # noqa: E731
        Ab = self.Ab = K.empty("zab", (0, .12, .25), E)
        bl(C["b"], Ab, (0, .24, 0), (.185 if ny else .170, .36, .180 if ny else .150))
        for i in range(6):                                                       # the rings of the belly
            y = .04 + .085 * i
            r = math.sqrt(max(.02, 1 - ((y - .24) / .36) ** 2))
            o = K.prim("torus", "zzb", C["d"], Ab, loc=(0, y, 0), rot=(PI / 2, 0, 0), major_radius=1, minor_radius=.045, major_segments=q, minor_segments=8)
            o.scale = ((.187 if ny else .171) * r, (.182 if ny else .151) * r, .16)
        bl(C["b"], E, (0, -.03, .27), (.205, .225, .185) if not ny else (.200, .235, .205), (.12, 0, 0))
        if ny:
            for i in (-1, 1):                                                    # wing pads
                bl(C["d"], E, (i * .165, .12, .275), (.055, .17, .095), (-.25, 0, i * .10))
        else:
            for i in (-1, 1):                                                    # the drums (tymbals), orange ribbed shields
                bl(C["d"], E, (i * .150, .165, .270), (.050, .070, .075), (0, 0, i * .25))
                for j in range(4):
                    K.tube("zzb", [(i * (.196 - .003 * j), .125 + .027 * j, .315), (i * (.206 - .003 * j), .130 + .027 * j, .270), (i * (.190 - .003 * j), .125 + .027 * j, .225)], .0055, C["b"], E)
        H = self.H = K.empty("zhd", (0, -.235, .285), E)
        bl(C["b"], H, (0, -.02, 0), (.190, .115, .125))
        bl(C["b"], H, (0, -.105, -.035), (.092, .070, .080))                      # the round "nose" with ribs
        for i in range(5):
            z = -.085 + .024 * i
            r = math.sqrt(max(.05, 1 - ((z + .035) / .080) ** 2))
            K.tube("zzb", [(.070 * r * math.sin(a), -.107 - .070 * r * math.cos(a), z) for a in np.linspace(-1.2, 1.2, 7)], .0050, C["d"], H)
        self.M_ = K.prim("uv_sphere", "zmo", mat("n_mou", (.10, .016, .008), .5), H, loc=(0, -.128, -.110), scale=(.030, .014, .012), segments=20, ring_count=12)
        if detail:
            K.tube("zzb", [(0, -.115, -.105), (0, -.075, -.17), (0, .02, -.235)], .012, C["d"], H, [1.2, 1, .4])           # the straw
        self.ey = []
        c = eye or ((.95, .86, .66) if ny else (.60, .016, .004))
        self.em = K.pbr("n_eye", c, .10, coat=1., emit=c, es=.10 if ny else .10) if kind != "husk" else mat("n_hey", (.80, .46, .13), .12, coat=1., alpha=.38)
        pm, wm = mat("n_pup", (.004, .004, .004), .08, coat=1.), mat("n_glt", (1, .97, .88), .2, emit=(1, .97, .88), es=.7)
        for i in (-1, 1):
            e = K.empty("zey", (i * .180, -.052, .066), H)
            bl(self.em, e, (0, 0, 0), (.098,) * 3)
            if kind != "husk":
                p = K.empty("zpu", (0, 0, 0), e)
                bl(pm, p, (0, -.086, 0), (.040, .018, .045))
                bl(wm, p, (.012, -.102, .015), (.011, .005, .012))
                l = K.prim("uv_sphere", "zld", C["b"], e, scale=(.104,) * 3, segments=q, ring_count=q // 2 + 4)
                K.keep(l, lambda v: v.z > .02 and v.y < .25)
                self.ey.append((p, l))
        for x, y in ((0, .02), (-.022, .045), (.022, .045)):                      # three small jewels
            bl(mat("n_ocl", (.85, .10, .015), .1, coat=1., emit=(.9, .1, .01), es=.4), H, (x, -.030 + y * .4, .112 + .2 * abs(x)), (.012,) * 3)
        for i in (-1, 1):
            K.tube("zzb", [(i * .080, -.10, .055), (i * .115, -.16, .095), (i * .150, -.20, .085)], .0060, C["b"], H, [1.6, .8, .3])
        self.lg = []
        for j, (hy, fx, fy) in enumerate(((-.13, .25, -.34), (0., .37, -.02), (.10, .33, .30))):
            for i in (-1, 1):
                r = .040 if (ny and j == 0) else .021
                L = [Vector((i * .12, hy, .16)), Vector((i * (fx * .80), (hy + fy) / 2, .26 if j else .22)), Vector((i * fx, fy, .02))]
                o = K.tube("zlg", L, r, C["l"], E, [1.35, .95, .42])
                f = None
                if ny and j == 0:                                                # digging claws
                    f = K.empty("zcl", (0, 0, 0), E)
                    bl(C["d"], f, (0, 0, .03), (.045, .050, .060))
                    for a in (-.03, .01, .04):
                        K.prim("cone", "zcl", C["d"], f, loc=(a * .7, -.050, -.015 - abs(a) * .3), rot=(1.2, 0, 0), radius1=.018, radius2=.002, depth=.085, vertices=14)
                self.lg.append((o, L, i, j, f))
        self.wg = []
        if C["v"]:
            x, up, lo = _wingshape()
            wm = mat("n_wn" + kind, (.95, .66, .24) if kind != "pale" else (.95, .86, .58), .06, coat=1., alpha=.16 if kind != "pale" else .45)
            for i in (-1, 1):
                w = K.empty("zwg", (i * .13, -.04, .375), E)
                for hind in (0, 1):
                    k = 1. if not hind else .60
                    n = len(x)
                    N = 7
                    v = np.stack([np.repeat(x[:, None], N, 1) * k, np.linspace(0, 1, N)[None] * (lo - up)[:, None] * k + up[:, None] * k, .022 * np.sin(np.linspace(0, PI, N))[None] * np.sin(PI * x / x[-1])[:, None] - .012 * hind], -1)
                    v = np.stack([i * v[..., 1], v[..., 0], v[..., 2]], -1)
                    K.mesh("zwm", v.reshape(-1, 3), OK.grid(N, n), wm, w)
                    K.tube("zwv", [v[a, 0] for a in range(0, n, 3)] + [v[-1, 0]], .0125 * k, C["v"], w, [1.3] + [1] * 10 + [.6] if n == 34 else None)
                    K.tube("zwv", [v[a, -1] for a in range(0, n, 3)] + [v[-1, 0]], .0055, C["v"], w)
                    for c0, a0, c1, a1 in ((1, 2, 3, 30), (2, 3, 5, 24), (3, 3, 5, 15), (2, 14, 2, 31), (4, 20, 6, 27), (3, 26, 5, 31), (2, 9, 5, 19), (1, 22, 3, 29)) if detail else ((1, 2, 3, 30), (2, 3, 5, 24)):
                        h = [(lerp(a0, a1, g), lerp(c0, c1, g ** 1.3)) for g in np.linspace(0, 1, 6)]
                        K.tube("zwv", [v[int(a), int(b_)] * (1 - (b_ % 1)) + v[int(a), min(N - 1, int(b_) + 1)] * (b_ % 1) + np.array([0, 0, .003]) for a, b_ in h], .0058 * k, C["v"], w)
                self.wg.append((w, i))
        if mic:
            self.mc = U.mic((0, -.62, 0), .55, .8)
        self.ph = random.random() * 6

    def pose(self, t, loc=(0, 0, 0), rot=0., stand=0., climb=0., wide=.6, look=(0, 0), blink=9., brow=0., nod=0., yaw=0., tilt=0., sing=0., wing=0., grow=1., walk=0., arms=None, red=None, bob=0., lean=0., talk=0.):
        E, s = self.E, self.s
        q = stand
        E.location = (loc[0], loc[1], loc[2] + s * (.34 * q + bob * abs(math.sin(5 * t + self.ph))))
        E.rotation_euler = (-1.32 * q - PI / 2 * climb + lean, tilt * .35 * q, rot)
        self.H.rotation_euler = (1.28 * q + nod + .02 * math.sin(2.1 * t + self.ph), 0, 0)
        self.H.rotation_euler.rotate_axis("Z", yaw)
        self.H.rotation_euler.rotate_axis("Y", tilt)
        b = 1. if not 0 < blink < .16 else 0.
        for i, (p, l) in enumerate(self.ey):
            p.rotation_euler = (-.55 * look[1], 0, .60 * look[0])
            l.rotation_euler = (lerp(1.55, -1.05, min(1, .35 + .60 * wide)) if b else 1.75, (-.35 * brow) * (1 if i else -1), 0)
        a = sing * (1 + .5 * math.sin(3 * t))
        self.Ab.scale = (1 + .045 * a * math.sin(61 * t), 1 + .02 * a * math.sin(61 * t + 1), 1 + .06 * a * math.sin(61 * t))
        self.Ab.rotation_euler = (-.12 * q + .05 * sing * math.sin(7 * t), 0, 0)
        self.M_.scale = (.030 + .008 * talk, .014, .010 + .030 * max(talk, .8 * sing * abs(math.sin(4 * t))))
        for w, i in self.wg:
            fold = 1 - wing
            w.rotation_euler = (-.05 * fold - .12 * (1 - fold), i * lerp(.10, .80, fold), -i * lerp(1.28, -.10, fold))
            fl = .10 * wing * math.sin(9 * t)
            w.rotation_euler.y += i * fl
            w.scale = (lerp(.45, 1, grow), lerp(.22, 1, grow), 1 + 9 * (1 - grow))
        for o, L, i, j, f in self.lg:
            g = [v.copy() for v in L]
            if walk:
                h = math.sin(9 * walk + PI * ((j + (i > 0)) % 2))
                g[2].y += .085 * h
                g[2].z += .06 * max(0, math.cos(9 * walk + PI * ((j + (i > 0)) % 2)))
                g[1].y += .04 * h
            if j == 0:                                                           # offsets are given as the camera sees them: x, y (to us -), z (up)
                x, y, z = arms[0 if i > 0 else 1] if arms else (0, 0, 0)
                d = Vector((x + .04 * i * q, y * (1 - q) + (.20 - z) * q, z * (1 - q) + (y - .10) * q))
                g[2] += d
                g[1] += d * .45
            A.pts(o, g)
            if f:
                f.location = g[2]
        if red is not None:
            c = [lerp(x, y, red) for x, y in zip((.95, .86, .66), (.62, .016, .004))]
            n = self.em.node_tree.nodes["Principled BSDF"].inputs
            if n["Base Color"].is_linked:
                nt = self.em.node_tree
                nt.links.remove(n["Base Color"].links[0])
            n["Base Color"].default_value = n["Emission Color"].default_value = (*c, 1)
            n["Emission Strength"].default_value = .10 + .25 * red
        return self


def crowd(kind="adult", n=100, place=None, s=(.10, .16), seed=1, wing=0., stand=0., climb=0.):
    """Many small copies of one cicada (one mesh, shared). place(i, r) -> (loc, rot euler). Returns [(object, base loc, random)]."""
    Q = Zeez(kind, 1., detail=0)
    Q.pose(.3, wide=1., wing=wing, stand=stand, climb=climb)
    root = K.empty("crd", (0, 0, 0))
    Q.E.parent = root
    o, _ = K.fuse(root)
    o.parent = None
    r, out = random.Random(seed), []
    for i in range(n):
        c = o if i == 0 else o.copy()
        if i:
            bpy.context.scene.collection.objects.link(c)
        l, e = place(i, r)
        q = r.uniform(*s)
        c.location, c.rotation_euler, c.scale = l, e, (q,) * 3
        out.append((c, Vector(l), r.random()))
    return out


# ---------------------------------------------------------------- the street
def grass(n=26000, x=(-7, 7), y=(-1.5, 9), h=(.05, .12), seed=1, holes=(), col=(.060, .170, .038), tip=(.16, .30, .060), fz=None, w=.010, skip=None):
    """A lawn of real blades (one mesh): three points each, bent by chance."""
    r = np.random.default_rng(seed)
    a = np.column_stack([r.uniform(*x, n), r.uniform(*y, n)])
    k = np.ones(n, bool)
    for hx, hy, hr in holes:
        k &= np.hypot(a[:, 0] - hx, a[:, 1] - hy) > hr * 1.12
    if skip:
        k &= ~skip(a[:, 0], a[:, 1])
    a = a[k]
    n = len(a)
    t = r.uniform(0, 2 * PI, n)
    H_ = r.uniform(*h, n) * (1 + .35 * CO.noise(a[:, 0] * .9, a[:, 1] * .9, 2))
    z = fz(a[:, 0], a[:, 1]) if fz else np.zeros(n)
    d = np.column_stack([np.cos(t), np.sin(t)])
    b = r.normal(0, .45, (n, 2)) * H_[:, None]
    P0 = np.column_stack([a - d * w / 2, z])
    P1 = np.column_stack([a + d * w / 2, z])
    P2 = np.column_stack([a + b * .35 + d * w * .30, z + H_ * .62])
    P3 = np.column_stack([a + b, z + H_])
    v = np.stack([P0, P1, P2, P3], 1).reshape(-1, 3)
    i = np.arange(n) * 4
    f = np.column_stack([i, i + 1, i + 2, i + 3])
    me = bpy.data.meshes.new("grs")
    me.vertices.add(len(v))
    me.vertices.foreach_set("co", v.astype(np.float32).ravel())
    me.loops.add(4 * n)
    me.loops.foreach_set("vertex_index", f.astype(np.int32).ravel())
    me.polygons.add(n)
    me.polygons.foreach_set("loop_start", np.arange(0, 4 * n, 4, dtype=np.int32))
    me.update(calc_edges=True)
    o = bpy.data.objects.new("grs", me)
    bpy.context.scene.collection.objects.link(o)
    me.materials.append(mat("n_grs%d" % int(1000 * col[1]), col, .55, col2=tip, cscale=2.2, sss=.15, coat=.15))
    return o


def lawn(look="eve37", k=1., holes=(), seed=1, n=26000, light=True, h=(.05, .12), x=(-7, 7), y=(-1.5, 9), col=(.060, .170, .038), tip=(.16, .30, .060), mud=True, es=2.2, far=34, skip=None):
    """A lawn with exit holes (x, y, r): dark earth under the blades, a clay lip and a honey glow in every hole. Returns the glow materials' setter."""
    P.air(look, k)
    N = 220
    a, b = np.meshgrid(np.linspace(-16, 16, N), np.linspace(-6, far, N))
    z = -.012 + .0 * a
    for hx, hy, hr in holes:
        d = np.hypot(a - hx, b - hy)
        z = z - .05 * np.exp(-(d / (hr * .9)) ** 4)
    K.mesh("lwn", np.stack([a, b, z], -1).reshape(-1, 3), OK.grid(N, N), mat("n_erd", (.050, .070, .022), .95, bump=.7, bscale=24, col2=(.030, .045, .016), cscale=2.5))
    g = glow("n_hgl", (1, .56, .12), es)
    clay = mat("n_cly", (.16, .075, .030), 1., bump=.9, bscale=34, col2=(.32, .165, .070), cscale=8)
    for i, (hx, hy, hr) in enumerate(holes):
        if mud:
            o = K.prim("torus", "lip", clay, None, loc=(hx, hy, .008), major_radius=hr, minor_radius=hr * .20, major_segments=40, minor_segments=14)
            v = np.array([p.co for p in o.data.vertices])
            A.put(o, v + .16 * hr * CO.noise(v[:, 0] / hr * 2 + i, v[:, 1] / hr * 2, 3)[:, None] * np.array([[.6, .6, 1]]))
        cyl(g, None, (hx, hy, .010), hr * .90, .012, bevel=0, name="hgl")
    grass(n, x, y, h, seed, holes, col, tip, skip=skip)
    return lambda e: OK.ES(g, e)


def home(loc=(0, 0, 0), s=1., rot=0., c=0, lit=1., porch=True):
    """A small wooden house with a porch: boards, a gable, warm windows. Faces -y; the porch floor is .34 up. Returns its empty."""
    E = K.empty("hom", loc)
    E.rotation_euler.z, E.scale = rot, (s,) * 3
    col = ((.46, .27, .085), (.060, .185, .150), (.36, .115, .045), (.50, .42, .25))[c % 4]
    w, r, t = mat("n_hw%d" % (c % 4), col, .7, bump=.12, bscale=9), mat("n_rf%d" % (c % 2), ((.085, .055, .040), (.050, .070, .060))[c % 2], .85, bump=.6, bscale=20), CREAM()
    W_, D_, H_ = 4.6, 3.6, 2.7
    for i in range(15):
        box(w, E, (0, 1.2 + D_ / 2, .30 + .165 * i + .08), (W_ - .02 * (i % 2), D_, .16), (0, 0, 0), .012)
    K.mesh("gbl", [(-W_ / 2, 1.2, H_), (W_ / 2, 1.2, H_), (0, 1.2, H_ + 1.35), (-W_ / 2, 1.2 + D_, H_), (W_ / 2, 1.2 + D_, H_), (0, 1.2 + D_, H_ + 1.35)], [(0, 1, 2), (3, 5, 4)], w, E, smooth=False)
    a = math.atan2(1.35, W_ / 2)
    for q in (-1, 1):
        box(r, E, (q * (W_ / 4 + .10), 1.2 + D_ / 2, H_ + .66 - .02), (2.95, D_ + .7, .09), (0, q * a, 0), .02)
    ring(t, E, (0, 1.17, H_ + .52), .26, .035, (PI / 2, 0, 0))
    gl = glow("n_win%d" % int(10 * lit), (1, .58, .16), 1.9 * lit + .02)
    cyl(gl, E, (0, 1.18, H_ + .52), .24, .02, (PI / 2, 0, 0), bevel=0)
    for x in (-1.55, 1.45):                                                     # windows
        box(gl, E, (x, 1.185, 1.55), (.86, .02, 1.10), bevel=0)
        for dx, dz, a_, b_ in ((0, .58, 1.04, .08), (0, -.58, 1.10, .09), (-.47, 0, .08, 1.2), (.47, 0, .08, 1.2), (0, 0, .045, 1.1), (0, .06, .88, .045)):
            box(t, E, (x + dx, 1.15, 1.55 + dz), (a_, .06, b_), bevel=.008)
    box(mat("n_dor", (.25, .070, .022), .45, coat=.6), E, (0, 1.17, 1.30), (.86, .06, 1.95), bevel=.015)
    ball(GOLD(), E, (.32, 1.11, 1.25), (.04,) * 3)
    for x in (-.49, .49):
        box(t, E, (x, 1.15, 1.32), (.09, .08, 2.05), bevel=.008)
    box(t, E, (0, 1.15, 2.36), (1.08, .08, .10), bevel=.008)
    if porch:
        d = O.WOOD(0)
        for i in range(7):
            box(d, E, (0, -.28 + .215 * i, .30), (W_, .205, .06), bevel=.006)
        box(t, E, (0, -.36, .20), (W_, .04, .18), bevel=.006)
        box(r, E, (0, .40, 2.62), (W_ + .4, 1.75, .07), (.16, 0, 0), .02)
        for x in (-2.2, -.75, .75, 2.2):
            box(t, E, (x, -.28, 1.40), (.10, .10, 2.15), bevel=.012)
        for x0, x1 in ((-2.2, -.75), (.75, 2.2)):
            for z in (.55, 1.02):
                box(t, E, ((x0 + x1) / 2, -.28, z), (x1 - x0, .05, .06), bevel=.008)
            for i in range(8):
                box(t, E, (x0 + (x1 - x0) * (i + 1) / 9, -.28, .79), (.035, .035, .46), bevel=.004)
        for i in range(2):
            box(d, E, (0, -.52 - .24 * i, .20 - .12 * i), (1.3, .26, .06), bevel=.008)
        if lit:
            ball(glow("n_plm", (1, .70, .28), 5 * lit), E, (.62, 1.02, 2.05), (.065, .065, .085))
            K.light("POINT", (.62, .80, 2.05), 34 * lit * s * s, (1, .74, .40), .08, None, E)
    return E


def oak(loc=(0, 0, 0), h=5.2, r=.36, seed=1, crown=1., n=2600, col=(.070, .175, .032), tip=(.24, .34, .055), leafs=.17, flare=1.):
    """A broad street tree: a furrowed trunk with root feet, five boughs, a crown of real leaves."""
    q = random.Random(seed)
    E = K.empty("oak", loc)
    bk = bark()
    a, z = np.meshgrid(np.linspace(0, 2 * PI, 110), np.linspace(-.05, 1, 80))
    f = np.exp(-np.clip(z, 0, 1) * 9) * flare
    R = r * (1 - .42 * z) * (1 + .85 * f * (1 + .5 * np.sin(5 * a + seed))) * (1 + .055 * np.sin(17 * a + 3 * np.sin(6 * z + a)) + .05 * CO.noise(a * 3 % 9, z * 14, 3))
    K.mesh("oak", np.stack([R * np.cos(a) + .10 * np.sin(3 * z), R * np.sin(a), z * h * .52], -1).reshape(-1, 3), OK.grid(110, 80), bk, E)
    T = []
    for i in range(6):
        g = 2 * PI * i / 6 + q.uniform(-.3, .3)
        d = Vector((math.cos(g), math.sin(g) * .8, 0))
        p0 = Vector((.10, 0, h * .46))
        p1 = p0 + d * h * .16 + Vector((0, 0, h * .16))
        p2 = p0 + d * h * q.uniform(.30, .42) + Vector((0, 0, h * q.uniform(.24, .46)))
        K.tube("oak", [p0, p1, p2], r * .52, bk, E, [1.25, .75, .25])
        T += [(p2, h * .19), (p1.lerp(p2, .55), h * .16)]
    T.append((Vector((.1, 0, h * .92)), h * .20))
    if crown:
        leaves([tuple(p + Vector(loc)) + (rr * crown,) for p, rr in T], n, leafs, seed, col, tip)
    return E


def bark():
    return mat("n_brk", (.115, .072, .036), .92, bump=1.0, bscale=15, col2=(.19, .125, .062), cscale=5)


def leaves(balls, n=2600, s=.17, seed=1, col=(.070, .175, .032), tip=(.24, .34, .055), glowk=.0, shell_=.55):
    """Leaves in soft clouds: balls = [(x, y, z, r)]. One mesh, each leaf a folded lozenge of six points."""
    r = np.random.default_rng(seed)
    B = np.array(balls, float)
    i = r.integers(0, len(B), n)
    d = r.normal(size=(n, 3))
    d /= np.linalg.norm(d, axis=1)[:, None]
    c = B[i, :3] + d * (B[i, 3] * r.uniform(shell_, 1.08, n))[:, None]
    u = r.normal(size=(n, 3)) * .7 + d * .5 + np.array([0, 0, -.55])
    u /= np.linalg.norm(u, axis=1)[:, None]
    w = np.cross(u, r.normal(size=(n, 3)))
    w /= np.linalg.norm(w, axis=1)[:, None]
    N = np.cross(u, w)
    L = s * r.uniform(.65, 1.2, n)[:, None]
    v = np.stack([c, c + u * L * .35 + w * L * .30 + N * L * .07, c + u * L * .75 + w * L * .20 + N * L * .05, c + u * L, c + u * L * .75 - w * L * .20 + N * L * .05, c + u * L * .35 - w * L * .30 + N * L * .07], 1).reshape(-1, 3)
    k = np.arange(n)[:, None] * 6
    f = np.concatenate([k + np.array([[0, 1, 2, 3]]), k + np.array([[0, 3, 4, 5]])], 0)
    m = mat("n_lf%d" % int(1000 * col[1] + 7 * s), col, .5, col2=tip, cscale=1.1, sss=.2, coat=.25, **(dict(emit=tip, es=glowk) if glowk else {}))
    return K.mesh("lvs", v, [tuple(int(z) for z in q) for q in f], m, smooth=False)


def post(loc=(0, 0, 0), h=3.3, watt=60):
    """A street lamp with a honey globe."""
    E = K.empty("pst", loc)
    V.lathe("pst", [(.11, 0), (.12, .05), (.07, .12), (.045, .35), (.035, h - .3), (.06, h - .22), (.09, h - .15)], IRON(), E, n=30)
    ball(glow("n_glb", (1, .72, .30), 4.5), E, (0, 0, h), (.17, .17, .19))
    if watt:
        K.light("POINT", (0, -.25, h - .05), watt, (1, .76, .42), .15, None, E)
    return E


def fence(x0=-6., x1=6., y=4., h=.75, gap=()):
    """Pickets, cream."""
    m, n = CREAM(), int((x1 - x0) / .19)
    for i in range(n):
        x = x0 + .19 * (i + .5)
        if any(a < x < b for a, b in gap):
            continue
        K.mesh("pkt", [(x - .055, y, .03), (x + .055, y, .03), (x + .055, y, h - .07), (x, y, h), (x - .055, y, h - .07)], [(0, 1, 2, 3, 4)], m, smooth=False).modifiers.new("t", "SOLIDIFY").thickness = .022
    for z in (.22, h - .22):
        box(m, None, ((x0 + x1) / 2, y + .03, z), (x1 - x0, .03, .06), bevel=.005) if not gap else [box(m, None, ((a + b) / 2, y + .03, z), (b - a, .03, .06), bevel=.005) for a, b in zip([x0] + [g[1] for g in gap], [g[0] for g in gap] + [x1])]


def street(k=1., look="eve37", holes=(), seed=1, n=26000, lit=1., es=2.2, trees=True, **kw):
    """The quiet street at dusk: a lawn, three houses, a fence, two trees, lamps. Returns the setter of the holes' light."""
    g = lawn(look, k, holes, seed, n, es=es, **kw)
    home((-3.7, 8.4, 0), 1.05, .12, 0, lit)
    home((2.6, 9.4, 0), 1.0, -.05, 1, lit)
    home((8.6, 10.6, 0), 1.0, -.25, 2, lit)
    home((-10.2, 11., 0), 1.0, .3, 3, lit)
    fence(-9, 9, 7.2, .72, ((-4.4, -3.1), (2.0, 3.2)))
    if trees:
        oak((-7.0, 7.6, 0), 6.0, .34, 3)
        oak((6.0, 8.0, 0), 5.6, .32, 5)
    post((.10, 7.0, 0), 3.1, 60 * lit)
    return g


def key(k=1., tgt=(0, 1.9, .9), warm=(1, .82, .52), cool=(.46, 1, .78)):
    K.light("AREA", (-2.4, -1.7, 2.7), 85 * k, warm, 1., tgt).visible_glossy = False
    K.light("AREA", (2.7, 1.0, 1.9), 45 * k, cool, 1., tgt).visible_glossy = False


# ---------------------------------------------------------------- under the grass
def soil(cells=(), k=1., y=3.4, x=(-5.2, 5.2), z=(-.2, 4.2), seed=1, stones=26, col=(.175, .085, .036), col2=(.29, .155, .068), floor=True, rough=.10, lamp=True, es=1.1):
    """A wall of earth that faces us, with round rooms (x, z, r) dug into it; each has a small honey lamp. Returns the lights."""
    P.air("und37", 1.)
    n, m = 330, 170
    a, b = np.meshgrid(np.linspace(*x, n), np.linspace(*z, m))
    d = y - rough * 2.2 * CO.noise(a * .9 + seed, b * .9, 4) + .02 * CO.noise(a * 6, b * 6 + seed, 3)
    out = []
    for cx, cz, r in cells:
        q = np.hypot(a - cx, (b - cz) * 1.12) / r
        d = d + np.where(q < 1, .95 * r * np.sqrt(np.clip(1 - q ** 2, 0, 1)) ** .8, 0) - .09 * r * np.exp(-((q - 1.10) / .10) ** 2)
    em = mat("n_soi%d" % seed, col, .95, bump=1.0, bscale=22, col2=col2, cscale=3.2)
    K.mesh("soi", np.stack([a, d, b], -1).reshape(-1, 3), OK.grid(n, m), em)
    r_ = random.Random(seed)
    for i in range(stones):
        for _ in range(20):
            sx, sz = r_.uniform(x[0] + .3, x[1] - .3), r_.uniform(z[0] + .2, z[1] - .1)
            if all(math.hypot(sx - cx, sz - cz) > r * 1.28 for cx, cz, r in cells):
                break
        else:
            continue
        s = r_.uniform(.05, .17)
        o = K.prim("ico_sphere", "stn", mat("n_st%d" % (i % 3), ((.24, .20, .13), (.15, .17, .13), (.30, .22, .12))[i % 3], .75, bump=.4, bscale=9), None, loc=(sx, y - .02, sz), rot=(r_.random() * 3, r_.random() * 3, 0), scale=(s, s * .7, s * .8), subdivisions=3)
        v = np.array([p.co for p in o.data.vertices])
        A.put(o, v * (1 + .22 * CO.noise(v[:, 0] * 1.5 + i, v[:, 1] * 1.5 + v[:, 2], 2))[:, None])
    if floor:
        a, b = np.meshgrid(np.linspace(-6, 6, 160), np.linspace(-3, y + .4, 90))
        K.mesh("sfl", np.stack([a, b, .05 * CO.noise(a * 1.3, b * 1.3, 4) - .03 + .25 * np.clip(b - y + .6, 0, 1) ** 2], -1).reshape(-1, 3), OK.grid(160, 90), em)
    for cx, cz, r in cells:
        if lamp:
            q = K.light("POINT", (cx + .35 * r, y - .05, cz + .55 * r), 34 * k * r * r, (1, .70, .34), .05)
            out.append(q)
    K.light("AREA", (-2.6, -1.6, 3.2), 115 * k, (1, .78, .48), 1.2, (0, y, 1.3)).visible_glossy = False
    K.light("AREA", (2.9, .2, 2.4), 62 * k, (.50, 1, .74), 1.2, (0, y, 1.3)).visible_glossy = False
    return out


def ROOT(lit=False):
    return mat("n_rt%d" % lit, (.36, .200, .082), .8, bump=.6, bscale=18, col2=(.50, .30, .13), cscale=5, coat=.1, **(dict(emit=(1, .55, .10), es=.5) if lit else {}))


def root(P_, r=.07, seed=1, hairs=8, taper=(1.3, .5), lit=False):
    """One root along P_, with fine hairs."""
    q = random.Random(seed)
    n = len(P_)
    o = K.tube("rut", P_, r, ROOT(lit), None, [lerp(*taper, i / (n - 1)) for i in range(n)])
    for _ in range(hairs):
        j = q.randrange(n - 1)
        a = Vector(P_[j]).lerp(Vector(P_[j + 1]), q.random())
        d = Vector((q.gauss(0, 1), -.2 * abs(q.gauss(0, 1)), -.6 - abs(q.gauss(0, .5)))).normalized() * q.uniform(.12, .42)
        K.tube("rut", [a, a + d * .5 + Vector((q.gauss(0, .03), 0, 0)), a + d], r * .16, ROOT(), None, [1.2, .7, .2])
    return o


class Sap:
    """Drops of light that run along a path (the juice in the root). __call__(t, k, col)"""

    def __init__(self, P_, n=14, r=.026, col=(1, .74, .20), es=3., sp=.22):
        self.P, self.sp = [Vector(p) for p in P_], sp
        self.m = glow("n_sap%d" % int(100 * col[0] + 10 * col[1]), col, es)
        self.o = [K.prim("ico_sphere", "sap", self.m, None, loc=(0, 0, -20), scale=(r,) * 3, subdivisions=2) for _ in range(n)]
        self.r = r

    def at(self, u):
        n = len(self.P) - 1
        i = min(n - 1, int(u * n))
        return self.P[i].lerp(self.P[i + 1], u * n - i)

    def __call__(self, t, k=1., off=(0, -.06, 0)):
        for i, o in enumerate(self.o):
            u = (i / len(self.o) + self.sp * t) % 1
            o.location = self.at(u) + Vector(off)
            o.scale = (self.r * k * (.7 + .5 * math.sin(7 * i)) + .0001,) * 3


# ---------------------------------------------------------------- the audience
class Beast:
    """A guest at the table, seated: kind dog, squirrel, turtle, robin, fox. Napkin round the neck. pose(t, look, jaw, lean, full, a (front paws up 0..1), blink)."""
    C = dict(dog=((.46, .245, .085), (.88, .74, .50)), squirrel=((.50, .165, .035), (.90, .70, .42)), turtle=((.14, .22, .055), (.46, .42, .15)), robin=((.115, .095, .060), (.78, .22, .030)), fox=((.66, .215, .030), (.92, .80, .58)))

    def __init__(self, kind="dog", loc=(0, 0, 0), rot=0., s=1., napkin=True, fork=True):
        self.k = kind
        a, b = self.C[kind]
        fur = kind in ("dog", "squirrel", "fox")
        m = mat("n_b1" + kind, a, .85 if fur else .5, bump=.7 if fur else .3, bscale=60 if fur else 12, col2=tuple(1.25 * q for q in a), cscale=5, coat=0 if fur else .4)
        m2, bk = mat("n_b2" + kind, b, .85 if fur else .5, bump=.5, bscale=60 if fur else 12), mat("n_pup", (.004, .004, .004), .08, coat=1.)
        E = self.E = K.empty("bst", loc)
        E.rotation_euler.z, E.scale = rot, (s,) * 3
        self.B = K.empty("bsb", (0, 0, 0), E)
        W_ = dict(dog=1., squirrel=.82, turtle=1.05, robin=.95, fox=.88)[kind]
        ball(m, self.B, (0, 0, .38), (.27 * W_, .24 * W_, .38))
        self.be = ball(m2, self.B, (0, -.075, .34), (.20 * W_, .19 * W_, .30))
        H = self.H = K.empty("bsh", (0, -.02, .82), self.B)
        wm = mat("n_ew", (.96, .92, .80), .12, coat=1.)
        self.jw = K.empty("bsj", (0, -.05, -.06), H)
        if kind == "robin":
            ball(m, H, (0, 0, .02), (.185, .18, .175))
            for z, q in ((.0, 1), (-.02, -1)):
                K.prim("cone", "bek", mat("n_bek", (.92, .52, .06), .35, coat=.5), H if q > 0 else self.jw, loc=(0, -.235 if q > 0 else -.17, .0 if q > 0 else .035), rot=(PI / 2, 0, 0), scale=(1, .45, 1), radius1=.055, radius2=.003, depth=.16 if q > 0 else .13, vertices=30)
            ball(m2, self.B, (0, -.10, .50), (.19, .15, .20))
            for q in (-1, 1):
                ball(m, self.B, (q * .24, .05, .42), (.05, .18, .24), (.2, q * .25, 0))
            for i in range(3):
                K.tube("tft", [(0, .02, .18), (.02 * (i - 1), .07, .25), (.05 * (i - 1), .13, .27)], .016, m, H, [1.2, .9, .3])
        elif kind == "turtle":
            ball(m, H, (0, -.03, .02), (.145, .17, .135))
            ball(m, self.jw, (0, -.07, -.02), (.115, .12, .040))
            K.tube("nek", [(0, .02, -.22), (0, .0, -.05)], .10, m, H)
            sh = mat("n_shl", (.125, .095, .030), .4, bump=.8, bscale=5, col2=(.40, .27, .075), cscale=5, coat=.6, kind="voronoi")
            ball(sh, self.B, (0, .16, .42), (.40, .24, .42))
            ring(m2, self.B, (0, .09, .42), .385, .030, (PI / 2, 0, 0))
        else:
            ball(m, H, (0, 0, .05), (.20 * W_, .185, .185))
            L = dict(dog=.16, squirrel=.09, fox=.15)[kind]
            ball(m2, H, (0, -.12 - L * .35, -.005), (.095 if kind != "fox" else .075, L * .85 + .02, .068))
            ball(m2, self.jw, (0, -.075 - L * .3, .010), (.075, L * .75, .030))
            ball(bk, H, (0, -.13 - L * 1.15, .035), (.034, .026, .026))
            if kind == "dog":
                for q in (-1, 1):
                    ball(mat("n_dea", (.20, .095, .030), .85, bump=.6, bscale=60), H, (q * .205, .02, .045), (.045, .085, .155), (0, q * .22, 0))
            else:
                for q in (-1, 1):
                    K.prim("cone", "ear", m, H, loc=(q * .115, .02, .245), rot=(-.1, q * .25, 0), scale=(1, .5, 1), radius1=.075, radius2=.008, depth=.19 if kind == "fox" else .15, vertices=26)
                    if kind == "squirrel":
                        K.tube("tuf", [(q * .13, .02, .30), (q * .15, .02, .39)], .018, m, H, [1, .1])
                if kind == "squirrel":
                    K.tube("tal", [(0, .20, .12), (.16, .42, .30), (.20, .44, .75), (.12, .36, 1.08), (.10, .52, 1.25), (.10, .66, 1.15)], .155, m, self.B, [.55, 1., 1.25, 1.2, .9, .35])
        ez = .085 if kind not in ("turtle",) else .075
        ex, ey = (.082, -.150) if kind not in ("turtle", "robin") else ((.078, -.150) if kind == "turtle" else (.095, -.135))
        self.ey = []
        for q in (-1, 1):
            e = K.empty("bey", (q * ex, ey, ez), H)
            ball(wm, e, (0, 0, 0), (.046, .030, .052))
            p = ball(bk, e, (0, -.024, 0), (.024, .012, .028))
            g = ball(wm, e, (.008, -.036, .010), (.007, .003, .008))
            l = K.prim("uv_sphere", "bld", m, e, scale=(.052, .036, .058), segments=30, ring_count=22)
            K.keep(l, lambda v: v.z > .0)
            self.ey.append((p, g, l))
        self.ar = []
        for q in (-1, 1):
            L_ = [Vector((q * .22 * W_, -.05, .58)), Vector((q * .34 * W_, -.18, .42)), Vector((q * .24, -.36, .46))]
            o = K.tube("bar", L_, .062, m, self.B, [1.1, .95, .8])
            h = K.empty("bpw", L_[2], self.B)
            ball(m2 if kind != "robin" else m, h, (0, 0, 0), (.066, .070, .060))
            if fork:
                f = K.empty("frk", (0, -.05, .03), h)
                (forkm if q < 0 else knife)(f)
            self.ar.append((o, L_, q, h))
        if napkin:
            nm = mat("n_nap", (.90, .80, .58), .85, bump=.15, bscale=30)
            ring(nm, self.B, (0, -.03, .655), .155 * W_ + .02, .030, (.25, 0, 0))
            K.mesh("nap", [(-.17, -.215 * W_, .66), (.17, -.215 * W_, .66), (.21, -.300, .42), (0, -.325, .27), (-.21, -.300, .42)], [(0, 1, 2, 3, 4)], nm, self.B, smooth=False).modifiers.new("t", "SOLIDIFY").thickness = .010
        self.ph = sum(ord(c) for c in kind) % 7

    def pose(self, t, look=(0, 0), jaw=0., lean=0., full=0., a=.5, blink=9., wide=.7, tilt=0., nod=0., yaw=0., shake=0.):
        self.B.rotation_euler = (lean, .03 * math.sin(1.7 * t + self.ph), 0)
        self.B.scale = (1 + .012 * math.sin(2 * t + self.ph),) * 3
        self.be.scale = ((.20 + .13 * full), .19 + .13 * full, .30 + .03 * full)
        self.H.rotation_euler = (nod + .03 * math.sin(2.3 * t + self.ph), tilt, yaw + shake * .2 * math.sin(16 * t))
        self.jw.rotation_euler.x = .55 * jaw
        for p, g, l in self.ey:
            p.location = (.017 * look[0], -.024, .017 * look[1])
            g.location = (.017 * look[0] + .008, -.036, .017 * look[1] + .010)
            l.rotation_euler.x = 1.9 if 0 < blink < .16 else lerp(1.7, -1.0, min(1, .3 + .7 * wide))
        for o, L, q, h in self.ar:
            b = a if isinstance(a, (int, float)) else a[0 if q > 0 else 1]
            c = L[2] + Vector((q * .02, -.02, .30 * b))
            A.pts(o, [L[0], L[1] + Vector((q * .03, 0, .10 * b)), c])
            h.location = c


def bench(loc=(0, 0, 0), w=1.7, d=.7, h=.59):
    """A plain work table; h = height of its top."""
    x, y, z = loc
    wd = O.WOOD(1)
    box(wd, None, (x, y, z + h - .03), (w, d, .06), bevel=.012)
    for a in (-1, 1):
        for b in (-1, 1):
            box(wd, None, (x + a * (w / 2 - .08), y + b * (d / 2 - .07), z + (h - .06) / 2), (.075, .075, h - .06), bevel=.01)
        box(wd, None, (x + a * (w / 2 - .08), y, z + .16), (.05, d - .14, .05), bevel=.008)


def forkm(E, s=1.):
    for i in range(3):
        K.tube("frk", [((i - 1) * .016 * s, 0, .13 * s), ((i - 1) * .018 * s, 0, .21 * s)], .0045 * s, U.STEEL(), E)
    K.tube("frk", [(-.018 * s, 0, .13 * s), (.018 * s, 0, .13 * s)], .006 * s, U.STEEL(), E)
    K.tube("frk", [(0, 0, -.07 * s), (0, 0, .13 * s)], .008 * s, U.STEEL(), E)


def knife(E, s=1.):
    box(U.STEEL(), E, (0, 0, .12 * s), (.026 * s, .005 * s, .17 * s), bevel=.002)
    cyl(O.WOOD(1), E, (0, 0, -.015 * s), .012 * s, .11 * s, bevel=.003)


def dish(loc=(0, 0, 0), s=1., par=None):
    """An ivory plate with a gold line."""
    E = K.empty("dsh", loc, par)
    E.scale = (s,) * 3
    V.lathe("dsh", [(0, .012), (.10, .012), (.165, .030), (.170, .035), (.165, .038), (.10, .020), (0, .020)], mat("n_dsh", (.88, .80, .62), .18, coat=.9), E, n=60)
    ring(GOLD(), E, (0, 0, .0345), .150, .0025)
    return E


# ---------------------------------------------------------------- the stage
def bulbs(P_, es=6., r=.035, watt=0, tgt=None):
    """A line of warm lamp bulbs. Returns (material, objects)."""
    m = glow("n_blb", (1, .72, .30), es)
    o = []
    for p in P_:
        cyl(GOLD(), None, (p[0], p[1], p[2] + r * 1.1), r * .5, r * .8, bevel=.002)
        o.append(ball(m, None, p, (r, r, r * 1.15)))
        if watt:
            K.light("POINT", (p[0], p[1] - .1, p[2]), watt, (1, .76, .42), .05)
    return m, o


def garland(a, b, n=12, sag=.35, es=5., r=.040):
    """Bulbs on a wire between two points."""
    a, b = Vector(a), Vector(b)
    Q = [a.lerp(b, i / n) - Vector((0, 0, 4 * sag * (i / n) * (1 - i / n))) for i in range(n + 1)]
    K.tube("grl", Q, .008, IRON(), None)
    return bulbs([(q.x, q.y, q.z - .07) for q in Q[1:-1]], es, r)


def beam(a, b, w=.5, col=(1, .72, .34), k=.10):
    """A cone of stage light from a to b."""
    a, b = Vector(a), Vector(b)
    m = K.beam_mat("n_bem", col, k)
    o = K.prim("cone", "bem", m, None, loc=(a + b) / 2, radius1=w, radius2=.05, depth=(b - a).length, vertices=60)
    o.rotation_euler = (a - b).to_track_quat("Z", "Y").to_euler()
    o.visible_shadow = False
    return o


def sheet_(png, w, h, par=None, loc=(0, 0, 0), rot=(0, 0, 0), wood=True):
    """A poster on a board."""
    import radio as D
    E = K.empty("pos", loc, par)
    E.rotation_euler = rot
    box(O.WOOD(1) if wood else CREAM(), E, (0, .014, 0), (w + .06, .022, h + .06), bevel=.006)
    D.picture("n_" + png, png, w, h, E, loc=(0, 0, 0), rough=.7)
    return E


def notes(n=16, seed=1, col=(1, .62, .14)):
    """Music notes of brass that rise. set(t, p, k)."""
    q = np.random.default_rng(seed).random((n, 4))
    m, N = glow("n_not", col, 1.6), []
    for i in range(n):
        e = K.empty("not", (0, 0, -20))
        ball(m, e, (0, 0, 0), (.050, .018, .038), (0, -.4, 0))
        K.tube("not", [(.044, 0, .01), (.044, 0, .20)], .008, m, e)
        K.tube("not", [(.044, 0, .20), (.10, 0, .16), (.105, 0, .10)], .010, m, e, [1.4, 1, .3])
        N.append(e)

    def f(t, p, k=1., w=.8, h=1.8, sp=.30):
        for i, e in enumerate(N):
            u = (q[i, 0] + sp * t * (.7 + .5 * q[i, 1])) % 1
            e.location = (p[0] + w * (q[i, 2] - .5) * (.4 + 1.6 * u) + .10 * math.sin(4 * t + i), p[1] + .4 * (q[i, 3] - .5), p[2] + h * u)
            e.scale = (k * (.4 + .8 * u) * (1 - u ** 6) + .0001,) * 3
            e.rotation_euler = (0, .4 * math.sin(3 * t + i), 0)
    return f


def granny(loc=(0, 0, 0), rot=0., s=.92):
    """The grandmother of the porch: silver bun, a moss shawl, round glasses."""
    CO.KINDS["granny"] = dict(skin=(.50, .28, .16), cloth=(.10, .20, .085), pants=(.24, .15, .08), hair=(.60, .57, .48), w=.98, h=.98)
    f = folk("granny", loc, rot, s)
    h = K.pbr("n_bun", (.62, .59, .50), .7, bump=.7, bscale=30)
    ball(h, f.H, (0, .16, .46), (.105, .100, .095))
    for q in (-1, 1):
        ring(GOLD(), f.H, (q * .085, -.235, .165), .058, .006, (PI / 2, 0, 0))
    K.tube("gls", [(-.028, -.240, .170), (0, -.246, .178), (.028, -.240, .170)], .005, GOLD(), f.H)
    return f


def girl(loc=(0, 0, 0), rot=0., s=.62):
    """The granddaughter: two buns, a saffron dress."""
    CO.KINDS["girl"] = dict(skin=(.50, .28, .16), cloth=(.80, .42, .045), pants=(.10, .15, .10), hair=(.06, .035, .020), w=.95, h=.95)
    f = folk("girl", loc, rot, s)
    h = K.pbr("n_gbn", (.06, .035, .020), .6, bump=.6, bscale=30)
    for q in (-1, 1):
        ball(h, f.H, (q * .19, .05, .42), (.085, .085, .085))
    return f


def wheel(n, r, th=.16, col=(.40, .20, .060), par=None, tooth=.12, holes=True):
    """A wooden toothed wheel that faces -y: n teeth, brass hub, spokes. Tooth k at angle 2 pi k / n (0 = up, clockwise seen from -y)."""
    E = K.empty("whl", (0, 0, 0), par)
    m = mat("n_w%d" % n, col, .55, bump=.35, bscale=7, col2=tuple(1.5 * c for c in col), cscale=3, coat=.35)
    o = K.prim("cylinder", "whl", m, E, rot=(PI / 2, 0, 0), radius=r, depth=th, vertices=120, bevel=.012)
    if holes:
        ring(GOLD(), E, (0, -th / 2 - .002, 0), r * .82, .012, (PI / 2, 0, 0))
        ring(GOLD(), E, (0, -th / 2 - .002, 0), r * .30, .010, (PI / 2, 0, 0))
        for i in range(5):
            a = 2 * PI * i / 5
            cyl(mat("n_whh", (.045, .024, .010), .9), E, (r * .56 * math.sin(a), -th / 2 + .003, r * .56 * math.cos(a)), r * .17, .02, (PI / 2, 0, 0), bevel=.004)
    cyl(GOLD(), E, (0, -th / 2 - .02, 0), r * .12, .06, (PI / 2, 0, 0), bevel=.012)
    T = []
    for i in range(n):
        a = 2 * PI * i / n
        T.append(box(m, E, ((r + tooth * .42) * math.sin(a), 0, (r + tooth * .42) * math.cos(a)), (min(.5 * 2 * PI * r / n, .20), th, tooth * 1.15), (0, a, 0), .014))
    return E, T
