"""Kit of film 27: the passenger without a landing. A bar-tailed godwit of five months is a whole airline: engine, crew and aeroplane.

Burghi: the passenger, a horseshoe neck pillow in saffron, a leather flying cap with brass goggles. Ziad: a bottle green jumper, sand trousers, a honey scarf.
Colours: an airport of mud under a honey sky, an ocean of green glass, an engine room of butter, a night with stars above and below."""
import math
import random

import bpy
import cast as C
import frost as X
import kit as K
import lost as O
import neigh as G
import nerves as W
import numpy as np
import rain as R
import slime as Y
import sea5 as Z5
import taiga as A
import villa as V
from mathutils import Matrix, Vector

PI = math.pi
seg, ease, lerp = K.seg, K.ease, K.lerp
mat = R.mat
BRASS, GOLD, WOOD, IVOR, SAFF, INK, RUST, COP = O.BRASS, O.GOLD, O.WOOD, O.IVOR, G.SAFF, G.INK, G.RUST, G.COP
BUTT = lambda: K.pbr("g_but", (.95, .60, .115), .32, coat=.5, sss=.35, bump=.25, bscale=3)
LEAT = lambda: mat("g_lea", (.23, .085, .030), .55, bump=.5, bscale=26, coat=.3)
CLOU = lambda: K.pbr("g_clo", (.92, .86, .70), .95, sss=.45, bump=.7, bscale=2.2)
MUD = lambda: K.pbr("g_mud", (.150, .092, .045), .20, coat=.7, bump=.9, bscale=5, col2=(.30, .185, .080), cscale=1.1)
SAND = lambda: K.pbr("g_san", (.72, .50, .24), .75, coat=.12, bump=.5, bscale=18, col2=(.55, .36, .16), cscale=.7)

A.SKY.update({
    "mud27": ((.115, .100, .060), [(0, (.20, .13, .06)), (.28, (1., .48, .08)), (.33, (1., .58, .15)), (.42, (.60, .56, .22)), (.56, (.13, .46, .32)), (1, (.015, .20, .17))], (-7, -5, 6), 2.4, (1, .78, .44)),
    "noon27": ((.105, .125, .085), [(0, (.05, .20, .15)), (.28, (.62, .82, .56)), (.36, (.40, .70, .52)), (.55, (.12, .44, .36)), (1, (.02, .20, .19))], (-5, -6, 9), 2.7, (1, .88, .62)),
    "dusk27": ((.090, .065, .034), [(0, (.10, .07, .03)), (.28, (1., .34, .03)), (.33, (1., .46, .07)), (.42, (.62, .40, .13)), (.56, (.10, .28, .20)), (1, (.01, .11, .10))], (-7, -4, 4), 1.9, (1, .60, .24)),
    "nite27": ((.030, .046, .034), [(0, (.004, .016, .013)), (.28, (.030, .075, .055)), (.40, (.016, .052, .042)), (1, (.003, .014, .014))], (-5, -6, 9), .55, (.80, 1, .72)),
    "stor27": ((.050, .055, .040), [(0, (.03, .04, .03)), (.27, (.42, .36, .14)), (.34, (.20, .22, .12)), (.50, (.070, .095, .070)), (1, (.018, .035, .030))], (-6, -5, 7), 1.0, (1, .84, .52)),
    "sout27": ((.120, .115, .075), [(0, (.14, .16, .09)), (.28, (1., .66, .24)), (.35, (.86, .72, .34)), (.48, (.24, .60, .44)), (1, (.02, .26, .23))], (-7, -5, 7), 2.5, (1, .80, .48)),
})


def air(look="mud27", k=1., tgt=(0, 3, 1.2)):
    """The whole sky all round us (a world, not a screen): colours by height over the horizon; soft light, a sun, two big lamps."""
    w, sky, su, p, c = A.SKY[look]
    K.world(w, 1)
    nt = bpy.context.scene.world.node_tree
    N, L_ = nt.nodes, nt.links.new
    bg = N["Background"]
    out = next(n for n in N if n.type == "OUTPUT_WORLD")
    co, sp, mr, rp, b2, lp, mx = (N.new("ShaderNode" + n) for n in ("TexCoord", "SeparateXYZ", "MapRange", "ValToRGB", "Background", "LightPath", "MixShader"))
    L_(co.outputs["Generated"], sp.inputs[0])
    L_(sp.outputs[2], mr.inputs[0])
    mr.inputs[1].default_value = -1
    L_(mr.outputs[0], rp.inputs[0])
    e = rp.color_ramp.elements
    S = [(.5 + .5 * (((q - .28) / .72) ** 1.35 if q >= .28 else -(.28 - q) / .28), c_) for q, c_ in sky]
    while len(e) < len(S):
        e.new(.5)
    for x, (q, c_) in zip(e, S):
        x.position = q
    for x, (q, c_) in zip(sorted(e, key=lambda x: x.position), S):
        x.color = (*c_, 1)
    L_(rp.outputs[0], b2.inputs[0])
    L_(lp.outputs["Is Diffuse Ray"], mx.inputs[0])
    L_(b2.outputs[0], mx.inputs[1])
    L_(bg.outputs[0], mx.inputs[2])
    L_(mx.outputs[0], out.inputs[0])
    K.light("SUN", su, p * k, c, .04, (0, 6, 0))
    K.light("AREA", (6, -4, 7), 700 * k * (.35 if "nite" in look else 1), (.50, 1, .74), 4, tgt).visible_glossy = False


# ---------------------------------------------------------------- the two
def burghi(cap=True, pillow=True):
    """The passenger: leather flying cap, goggles up on the brow, a neck pillow."""
    b = C.robot()
    H, B = bpy.data.objects["b_head"], bpy.data.objects["b_body"]
    if pillow:
        n = 21
        P = [(.235 * math.sin(a), .02 - .205 * math.cos(a) * -1, .475 + .02 * math.cos(a)) for a in np.linspace(-2.45, 2.45, n)]
        K.tube("npl", P, .078, SAFF(), B, [.72, .98, 1.02, 1.05, 1.05, 1.05, 1.02, .98, .72])
        for q in (0, -1):
            K.prim("uv_sphere", "npl", RUST(), B, loc=P[q], radius=.060, segments=26, ring_count=18)
    if cap:
        E = K.empty("g_cap", (0, .025, .235), H)
        n, k = 64, 16
        P, F = [], []
        for j in range(k + 1):
            a = (PI / 2) * j / k
            for i in range(n):
                q = 2 * PI * i / n
                P.append((.352 * math.sin(a) * math.cos(q), .292 * math.sin(a) * math.sin(q), .285 * math.cos(a) + .035 - .035 * (j == 0)))
        F = [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for j in range(k) for i in range(n) if not (j > 9 and -PI < 0 and abs(((i / n * 2 * PI + PI / 2 + PI) % (2 * PI)) - PI) < 1.05)]
        K.mesh("gc", P, F, LEAT(), E).modifiers.new("s", "SOLIDIFY").thickness = .016
        for s in (-1, 1):
            K.prim("uv_sphere", "gc", LEAT(), E, loc=(s * .335, .0, -.03), scale=(.045, .105, .15), segments=30, ring_count=20)
            K.tube("gc", [(s * .335, -.02, -.14), (s * .31, -.06, -.23), (s * .27, -.08, -.27)], .014, LEAT(), E)
            e = K.empty("gg", (s * .112, -.262, .170), E)
            e.rotation_euler = (-.55, 0, s * .22)
            K.prim("torus", "gg", BRASS(), e, rot=(PI / 2, 0, 0), major_radius=.078, minor_radius=.017, major_segments=48)
            K.prim("uv_sphere", "gg", K.pbr("g_gl", (.03, .20, .13), .05, coat=1.), e, scale=(.072, .022, .072), segments=36, ring_count=20)
        K.tube("gg", [(-.35, .0, .10), (-.27, -.19, .155), (-.19, -.25, .165)], .015, INK(), E)
        K.tube("gg", [(.35, .0, .10), (.27, -.19, .155), (.19, -.25, .165)], .015, INK(), E)
        K.tube("gg", [(-.04, -.29, .165), (.04, -.29, .165)], .012, BRASS(), E)
    return b


def ziad(loc=(0, 0, 0), rot=0.):
    """Ziad on the way: a bottle green jumper, sand trousers, the honey scarf."""
    z = O.ziad(loc, rot)
    for n, c, c2 in (("z_c25", (.020, .200, .130), (.012, .135, .090)), ("z_o25", (.42, .29, .135), (.33, .22, .10))):
        for m in bpy.data.materials:
            if m.name.startswith(n):
                for nd in m.node_tree.nodes:
                    if nd.type == "VALTORGB":
                        nd.color_ramp.elements[0].color, nd.color_ramp.elements[-1].color = (*c, 1), (*c2, 1)
                i = m.node_tree.nodes["Principled BSDF"].inputs["Base Color"]
                if not i.is_linked:
                    i.default_value = (*c, 1)
    return z


# ---------------------------------------------------------------- the bird
_Q = np.array((0, .22, .48, .72, .88, .965, 1.))
_WQ = np.sin(PI * np.clip(.10 + .90 * _Q ** .85, 0, 1)) ** .62
_WQ[4:] = (.86, .52, .06)


def leaves(P, D_, N_, L_, w, lift=.0, cup=.12):
    """Vertices of m feathers: root P, direction D, normal N, length L, half width w (arrays). 7 x 3 points each."""
    P, D_, N_ = (np.asarray(q, float) for q in (P, D_, N_))
    m = len(P)
    L_, w = np.broadcast_to(L_, m)[:, None, None, None], np.broadcast_to(w, m)[:, None, None, None]
    S = np.cross(D_, N_)
    q, e = _Q[None, :, None, None], np.array((-1., 0, 1))[None, None, :, None]
    wq = _WQ[None, :, None, None]
    V_ = P[:, None, None] + D_[:, None, None] * L_ * q + S[:, None, None] * w * wq * e
    V_ = V_ + N_[:, None, None] * (lift * L_ * q ** 2 - cup * w * wq * np.abs(e))
    return V_.reshape(-1, 3)


def lfaces(m):
    return [(k * 21 + 3 * j + e, k * 21 + 3 * j + e + 1, k * 21 + 3 * j + e + 4, k * 21 + 3 * j + e + 3) for k in range(m) for j in range(6) for e in range(2)]


FM = {"dark": lambda: K.pbr("g_f0", (.105, .056, .026), .75, bump=.8, bscale=70, col2=(.16, .088, .040), cscale=9),
      "mid": lambda: K.pbr("g_f1", (.30, .150, .060), .78, bump=.8, bscale=70, col2=(.20, .098, .042), cscale=9),
      "edge": lambda: mat("g_f2", (.74, .53, .29), .8, sss=.1),
      "buff": lambda: K.pbr("g_f3", (.66, .42, .19), .82, bump=.6, bscale=60, col2=(.78, .56, .30), cscale=6, sss=.1)}
CL = {"fly": ([(.42, .0), (.30, .0), (.16, .0), (.02, .0), (-.11, .0), (-.21, .008), (-.29, .034), (-.37, .058)], (.016, .046, .086, .114, .118, .094, .068, .062), (-.415, .066)),
      "stand": ([(.40, -.05), (.29, -.02), (.16, .0), (.02, .01), (-.11, .025), (-.195, .085), (-.235, .175), (-.245, .275)], (.016, .052, .096, .124, .126, .094, .064, .058), (-.258, .325))}


class Bird:
    """B6. Kind "fly" (wings beat, legs drawn back) or "stand" (wings folded). Looks to -y; 1 unit = body with tail .8 long. set(...) every frame."""

    def __init__(self, s=1., kind="fly", loc=(0, 0, 0), rot=0., scarf=True, tag=True, flag=True, rich=1., seed=1):
        E = self.E = K.empty("brd", loc)
        E.rotation_euler.z, E.scale = rot, (s,) * 3
        self.kind, self.s, self.fat, self.rest = kind, s, 1., {}
        self.h = .40 if kind == "stand" else 0.
        B = self.B = K.empty("brb", (0, 0, self.h), E)
        T_ = self.T = K.empty("brt", (0, 0, 0), B)                # the trunk: grows fat
        c, r, hd = CL[kind]
        q = np.linspace(0, 1, 60)
        x = np.linspace(0, 1, len(c))
        sm = lambda v: np.convolve(np.pad(np.interp(q, x, v), 4, mode="edge"), np.hanning(11)[1:-1] / np.hanning(11)[1:-1].sum(), "valid")
        cy, cz, rr = sm([p[0] for p in c]), sm([p[1] for p in c]), sm(r)
        t_ = np.column_stack([np.zeros(60), np.gradient(cy), np.gradient(cz)])
        t_ /= np.linalg.norm(t_, axis=1)[:, None]
        up = np.column_stack([np.zeros(60), t_[:, 2], -t_[:, 1]])                       # away from the belly
        up *= np.sign(up[:, 2:3] + up[:, 1:2] * .6 + 1e-6)
        self.cl = (cy, cz, rr, t_, up)
        n = 40
        a = 2 * PI * np.arange(n) / n
        pts = np.stack([np.zeros((60, n)), np.repeat(cy[:, None], n, 1), np.repeat(cz[:, None], n, 1)], -1)
        pts += (rr[:, None] * np.cos(a)[None])[..., None] * np.array((1., 0, 0)) + (rr[:, None] * np.sin(a)[None])[..., None] * up[:, None]
        f = [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for j in range(59) for i in range(n)] + [tuple(range(n))]
        K.mesh("bb", pts.reshape(-1, 3), f, FM["buff"](), T_)
        rng = np.random.default_rng(seed)
        G_ = {k: ([], [], [], [], []) for k in ("dark", "mid", "buff")}
        rows = int(24 * rich)
        for j in range(rows):
            k = lerp(4, 56, j / (rows - 1))
            i0 = int(k)
            m = max(5, int(2 * PI * rr[i0] / .034 * rich ** .5))
            for i in range(m):
                an = 2 * PI * (i + .5 * (j % 2)) / m + rng.normal(0, .05)
                nn = np.cos(an) * np.array((1., 0, 0)) + np.sin(an) * up[i0]
                p = np.array((0, cy[i0], cz[i0])) + (rr[i0] - .003) * nn
                d = -t_[i0] + .10 * nn + np.array((rng.normal(0, .07), 0, rng.normal(0, .05)))
                d /= np.linalg.norm(d)
                nn = nn - d * (nn @ d)
                nn /= np.linalg.norm(nn)
                g = "buff" if np.sin(an) < -.12 + rng.normal(0, .08) or (k > 44 and rng.random() < .5) else ("dark" if rng.random() < .55 else "mid")
                l = (.052 + .030 * rr[i0] / .12) / rich ** .4 * rng.uniform(.85, 1.15)
                for u_, v_ in zip(G_[g], (p, d, nn, l, .30 * l)):
                    u_.append(v_)
        for g, (P, D_, N_, L_, w) in G_.items():
            if not P:
                continue
            P, D_, N_, L_, w = (np.array(q) for q in (P, D_, N_, L_, w))
            K.mesh("bf", leaves(P + N_ * .002, D_, N_, L_ * .90, w * .80, .10), lfaces(len(P)), FM[g](), T_)
            if g != "buff":
                K.mesh("bf", leaves(P, D_, N_, L_, w, .10), lfaces(len(P)), FM["edge"](), T_)
        for i in range(7):                                              # tail fan, barred
            q_ = (i - 3) / 3
            p = np.array([[.02 * q_, cy[1], cz[1] + .004 * abs(q_)]])
            d = np.array([[.30 * q_, 1, -.06 - .15 * (kind == "stand")]])
            d /= np.linalg.norm(d)
            K.mesh("bt", leaves(p, d, np.array([[0, .06, 1.]]), .17, .020), lfaces(1), FM["dark" if i % 2 else "edge"](), T_).modifiers.new("s", "SOLIDIFY").thickness = .003
        # head
        H = self.H = K.empty("brh", (0, hd[0], hd[1]), B)
        K.prim("ico_sphere", "bh", FM["buff"](), H, scale=(.074, .088, .072), subdivisions=5)
        m, P, D_, N_ = 70, [], [], []
        for i in range(m):
            zz, an = rng.uniform(.30, .98), rng.uniform(0, 2 * PI)
            nn = np.array((math.sqrt(1 - zz * zz) * math.cos(an), math.sqrt(1 - zz * zz) * math.sin(an), zz))
            if nn[1] < -.55:
                continue
            P.append(nn * (.074, .088, .072) * .99)
            d = np.array((nn[0] * .3, 1, -.2 - .6 * max(0, nn[1])))
            d -= nn * (d @ nn)
            D_.append(d / np.linalg.norm(d))
            N_.append(nn)
        K.mesh("bh", leaves(P, D_, N_, .038, .011, .1), lfaces(len(P)), FM["dark"](), H)
        bl = K.pbr("g_bil", (.62, .24, .055), .38, coat=.5)
        K.tube("bl", [(0, -.066, -.004), (0, -.19, -.012), (0, -.32, .000), (0, -.43, .030)], .0145, bl, H, [1.15, .85, .6, .32])
        K.tube("bl", [(0, -.36, .008), (0, -.40, .019), (0, -.434, .0315)], .0092, INK(), H, [.9, .8, .55])
        J = self.J = K.empty("brj", (0, -.050, -.018), H)
        K.tube("bl", [(0, -.012, -.002), (0, -.13, -.010), (0, -.25, .001), (0, -.35, .022)], .0115, bl, J, [1.1, .9, .6, .32])
        self.eyes = Z5.eyes(H, .027, .045, -.046, .022)
        self.br = []
        for q_ in (-1, 1):
            e = K.empty("brw", (q_ * .046, -.052, .052), H)
            K.prim("cube", "bw", FM["dark"](), e, scale=(.024, .006, .0055), size=2, bevel=.004)
            self.br.append((e, q_))
        if scarf:
            i0 = 51 if kind == "fly" else 47
            e = K.empty("bsc", (0, cy[i0], cz[i0]), B)
            e.rotation_euler.x = math.atan2(t_[i0][1], t_[i0][2]) * -1
            K.prim("torus", "bs", SAFF(), e, major_radius=rr[i0] + .004, minor_radius=.017, major_segments=46)
            self.sc = K.mesh("bs", [(0, 0, 0)] * 60, [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(29)], SAFF(), B)
            self.sc.modifiers.new("s", "SOLIDIFY").thickness = .005
            self.s0 = Vector((.045, cy[i0] + .02, cz[i0] + rr[i0] * .8))
        else:
            self.sc = None
        if tag:
            e = self.tag = K.empty("btg", (0, .17, cz[int(20)] + (.104 if kind == "fly" else .116)), B)
            K.prim("cube", "tg", INK(), e, scale=(.024, .036, .011), size=2, bevel=.004)
            K.prim("cube", "tg", K.pbr("g_sol", (.01, .12, .10), .12, coat=1.), e, loc=(0, 0, .0112), scale=(.020, .031, .001), size=2)
            for i in range(3):
                K.prim("cube", "tg", BRASS(), e, loc=(0, -.015 + .015 * i, .0124), scale=(.020, .0007, .0004), size=2)
            K.tube("tg", [(0, .028, .004), (0, .09, .035), (0, .17, .05)], .0014, INK(), e)
        # legs
        self.L = []
        for q_ in (-1, 1):
            if kind == "stand":
                e = K.empty("blg", (q_ * .055, .03, .36), E)
                K.prim("ico_sphere", "lg", FM["buff"](), e, loc=(0, 0, -.03), scale=(.035, .045, .075), subdivisions=4)
                k = K.empty("blk", (0, .035, -.16), e)
                K.tube("lg", [(0, 0, -.05), (0, .035, -.16)], .0105, INK(), e)
                K.prim("uv_sphere", "lg", INK(), k, radius=.0145, segments=18, ring_count=12)
                K.tube("lg", [(0, 0, 0), (0, -.035, -.190)], .0095, INK(), k)
                f_ = k
                for a_ in (-.55, 0, .55):
                    K.tube("lg", [(0, -.035, -.190), (.085 * math.sin(a_), -.035 - .095 * math.cos(a_), -.197)], .0075, INK(), k, [1.2, .6])
            else:
                e = K.empty("blg", (q_ * .035, .14, -.085), B)
                k = f_ = e
                K.tube("lg", [(0, -.04, .02), (0, .12, .015), (0, .30, -.005), (0, .36, -.03)], .0085, INK(), e, [1.4, 1, .9, .5])
            if q_ > 0 and flag:
                g = self.fl = K.empty("bfl", (0, -.010, -.075) if kind == "stand" else (0, .10, .012), f_)
                g.rotation_euler = (0, 0, PI / 2 * 0)
                K.prim("cylinder", "fl", SAFF(), g, radius=.0135, depth=.034, vertices=24)
                K.prim("cube", "fl", SAFF(), g, loc=(.046, 0, 0), scale=(.036, .0022, .017), size=2, bevel=.001)
                t2 = V.digits("B6", INK(), .036, .001, 0., g, (.046, -.0030, 0))
            self.L.append((e, k, q_))
        # wings
        self.nw = 24
        if kind == "fly":
            u = np.concatenate([np.linspace(.06, 1, self.nw), np.linspace(.04, .93, 22), np.linspace(.02, .86, 20)])
            row = np.concatenate([np.zeros(self.nw), np.ones(22), np.full(20, 2)])
            self.uw, self.rw = u, row
            self.W_ = []
            n1 = self.nw
            for s_ in (-1, 1):
                a_ = K.mesh("wg", np.zeros((n1 * 21, 3)), lfaces(n1), FM["dark"](), B)
                b_ = K.mesh("wg", np.zeros((n1 * 21, 3)), lfaces(n1), FM["edge"](), B)
                c_ = K.mesh("wg", np.zeros((42 * 21, 3)), lfaces(42), FM["mid"](), B)
                d_ = K.mesh("wg", np.zeros((42 * 21, 3)), lfaces(42), FM["edge"](), B)
                nn = 40
                ar = K.mesh("wg", np.zeros((nn * 12, 3)), [(j * 12 + i, j * 12 + (i + 1) % 12, (j + 1) * 12 + (i + 1) % 12, (j + 1) * 12 + i) for j in range(nn - 1) for i in range(12)] + [tuple(range((nn - 1) * 12, nn * 12))], FM["mid"](), B)
                self.W_.append((s_, a_, b_, c_, d_, ar))
        else:
            for s_ in (-1, 1):
                P, D_, N_, L_, w = [], [], [], [], []
                for r_ in range(4):
                    for i in range(6):
                        yy = -.10 + .055 * r_ + .030 * i
                        k = int(np.argmin(np.abs(cy[:44] - yy)))
                        an = .62 - .27 * i / 1.6 + .05 * r_
                        nn = s_ * math.cos(an) * np.array((1., 0, 0)) + math.sin(an) * up[k]
                        P.append(np.array((0, cy[k], cz[k])) + (rr[k] + .010 + .004 * (3 - r_)) * nn)
                        d = np.array((-.10 * s_, 1., -.13 + .06 * (i / 6)))
                        d /= np.linalg.norm(d)
                        D_.append(d)
                        nn = nn - d * (nn @ d)
                        N_.append(nn / np.linalg.norm(nn))
                        L_.append((.10, .13, .17, .21)[r_])
                        w.append((.024, .024, .022, .019)[r_])
                P, D_, N_, L_, w = (np.array(q) for q in (P, D_, N_, L_, w))
                K.mesh("wf", leaves(P + N_ * .003, D_, N_, L_ * .93, w * .82), lfaces(len(P)), FM["dark"](), T_)
                K.mesh("wf", leaves(P, D_, N_, L_, w), lfaces(len(P)), FM["edge"](), T_)

    # where the wing is
    def arm(self, u, t, w_, amp, fold=0.):
        """Points on the bone (x, y, z), slope angle, sweep angle of the feathers for u in 0..1."""
        g = np.linspace(0, 1, 60)
        ph = w_ * t
        phi = amp * (.62 * math.sin(ph) + .10 + .75 * g * math.sin(ph - 1.0) - .10 * g)
        cx, cz = np.cumsum(np.cos(phi)) / 60, np.cumsum(np.sin(phi)) / 60
        S = .84 * (1 - .55 * fold)
        x, z = .085 + S * np.interp(u, g, cx), .055 + S * np.interp(u, g, cz)
        y = -.085 - .085 * np.sin(PI * np.minimum(1, u / .82)) + .30 * np.maximum(0, u - .48) ** 1.35 * 1.1 + .25 * fold * u
        return x, y, z, np.interp(u, g, phi), 1.12 * u ** 1.7 + .5 * fold

    def grow(self, fat):
        """The trunk gets fat (> 1) or thin (< 1); neck and tail stay."""
        if abs(fat - self.fat) < .002:
            return
        self.fat = fat
        for o in O.under(self.T):
            if o.type != "MESH":
                continue
            if o not in self.rest:
                v = np.empty(len(o.data.vertices) * 3, np.float32)
                o.data.vertices.foreach_get("co", v)
                self.rest[o] = v.reshape(-1, 3)
            v = self.rest[o].copy()
            q = (v[:, 2] - .08) / .14 if self.kind == "stand" else (-v[:, 1] - .15) / .13
            q = np.clip(q, 0, 1)
            w = 1 - q * q * (3 - 2 * q)
            f = 1 + (fat - 1) * w
            v[:, 0] *= f
            v[:, 2] = v[:, 2] * f - (.05 * (fat - 1) * w if self.kind == "stand" else 0)
            A.put(o, v)

    def set(self, t, w_=8.4, amp=1., look=(0, 0), nod=0., yaw=0., blink=9., wide=.0, jaw=0., brow=0., fat=1., fold=0., walk=0., crouch=0., wind=1., roll=0.):
        B = self.B
        if self.kind == "fly":
            B.location.z = -.030 * amp * math.sin(w_ * t - .5)
            u, row = self.uw, self.rw
            x, y, z, ph, sw = self.arm(u, t, w_, amp, fold)
            n1 = self.nw
            for s_, a_, b_, c_, d_, ar in self.W_:
                T1 = np.column_stack([s_ * np.cos(ph), np.zeros_like(ph), np.sin(ph)])
                N_ = np.column_stack([-s_ * np.sin(ph), np.zeros_like(ph), np.cos(ph)])
                D_ = T1 * np.sin(sw)[:, None] + np.array((0, 1., 0)) * np.cos(sw)[:, None]
                P = np.column_stack([s_ * x, y, z]) + N_ * (.008 * row)[:, None]
                L_ = np.where(row == 0, .175 + .17 * np.clip(u - .35, 0, 1) ** .9 - .02 * (u > .97), np.where(row == 1, .115 - .02 * u, .070 - .015 * u))
                w = np.where(row == 0, .028, np.where(row == 1, .026, .023))
                f = np.arange(len(u)) < n1
                A.put(a_, leaves(P[f] + N_[f] * .0022, D_[f], N_[f], L_[f] * .96, w[f] * .86, -.04))
                A.put(b_, leaves(P[f] - N_[f] * .0010, D_[f], N_[f], L_[f], w[f], -.04))
                f = ~f
                A.put(c_, leaves(P[f] + N_[f] * .0022, D_[f], N_[f], L_[f] * .88, w[f] * .82, -.03))
                A.put(d_, leaves(P[f], D_[f], N_[f], L_[f], w[f], -.03))
                g = np.linspace(-.02, 1, 40)
                X_, Y_, Z_, P_, _ = self.arm(np.maximum(g, 0), t, w_, amp, fold)
                X_ = X_ + np.minimum(g, 0) * 1.5
                rr = (.030 * (1 - g) ** .7 + .007)[:, None]
                q = 2 * PI * np.arange(12) / 12
                Q = np.stack([s_ * (X_[:, None] - np.sin(P_)[:, None] * rr * .8 * np.sin(q)), Y_[:, None] + .018 + rr * 1.5 * np.cos(q), Z_[:, None] + .006 + np.cos(P_)[:, None] * rr * .8 * np.sin(q)], -1)
                A.put(ar, Q.reshape(-1, 3))
        else:
            k = abs(math.sin(PI * walk))
            B.location.z = self.h - .10 * crouch + .012 * k + .004 * math.sin(2.2 * t)
            for e, kn, q_ in self.L:
                p = PI * walk + (0 if q_ > 0 else PI)
                l = max(0, math.sin(p)) if walk else 0
                e.rotation_euler.x = (.40 * math.cos(p) if walk else 0) + 1.0 * crouch * .5
                kn.rotation_euler.x = -.9 * l - 1.0 * crouch
                e.location.z = .36 - .02 * crouch
            B.rotation_euler.x = .0
        B.rotation_euler.y = roll
        self.grow(fat)
        self.H.rotation_euler = (nod, 0, yaw)
        self.J.rotation_euler.x = .45 * jaw
        Z5.look(self.eyes, look[0], look[1], .027, blink, wide)
        for e, q_ in self.br:
            e.rotation_euler.y = q_ * .5 * brow
            e.location.z = .052 + .006 * max(0, wide)
        if self.sc:
            q = np.linspace(0, 1, 30)
            s0 = self.s0
            if self.kind == "fly":
                P = np.column_stack([s0.x + .045 * np.sin(7 * q - 9 * t) * q, s0.y + .42 * q, s0.z + .035 + .05 * q + .035 * np.sin(6 * q - 8 * t) * q])
                o = np.array((.015, 0, .006))
            else:
                P = np.column_stack([s0.x + .03 + .13 * q * wind + .01 * np.sin(5 * q - 4 * t) * q, s0.y + .16 * q * wind, s0.z - .06 - .20 * q + .10 * q * wind + .015 * np.sin(6 * q - 5 * t) * q])
                o = np.array((.010, .0, .024))
            A.put(self.sc, np.stack([P - o, P + o], 1).reshape(-1, 3))


def clone(E, loc=(0, 0, 0), rot=0., s=1.):
    """A copy that shares all meshes (cheap crowds)."""
    M = {}
    out = None
    for o in [E] + O.under(E):
        c = o.copy()
        bpy.context.scene.collection.objects.link(c)
        M[o] = c
        if o is E:
            out = c
        else:
            c.parent = M.get(o.parent, out)
    out.location, out.rotation_euler, out.scale = loc, (0, 0, rot), (E.scale[0] * s,) * 3
    return out


# ---------------------------------------------------------------- the ride
class Ride:
    """The aeroplane: B6 six times as big, Burghi in a leather seat behind the neck, Ziad to the waist in a brass hatch behind him. All in the space of self.S."""

    def __init__(self, s=6., loc=(0, 2.4, 2.), z=True, b=True, seat=True):
        self.B = Bird(s, "fly")
        self.S = K.empty("rid", loc)
        self.B.E.parent = self.S
        self.loc = Vector(loc)
        u = s / 6
        self.P = K.empty("rdp", (0, 0, 0), self.S)
        self.top = .66 * u
        if seat:
            e = K.empty("sea", (0, -.30 * u, self.top - .02), self.P)
            K.prim("cube", "st", LEAT(), e, loc=(0, 0, .02), scale=(.30, .27, .07), size=2, bevel=.055)
            K.prim("cube", "st", LEAT(), e, loc=(0, .30, .33), rot=(-.16, 0, 0), scale=(.30, .055, .34), size=2, bevel=.05)
            for q in (-1, 1):
                K.tube("st", [(q * .31, -.20, .06), (q * .34, -.22, .24), (q * .34, .20, .27), (q * .31, .29, .30)], .022, BRASS(), e)
                K.tube("st", [(q * .28, .05, .0), (q * .50, .02, -.30), (q * .60, .0, -.62)], .020, LEAT(), e)
            for i in range(3):
                for j in range(3):
                    K.prim("uv_sphere", "st", BRASS(), e, loc=(-.14 + .14 * i, .243 + .035 * j, .20 + .16 * j), radius=.013, segments=12, ring_count=8)
        if z:
            e = K.empty("hat", (0, .62 * u, self.top - .05), self.P)
            V.lathe("ht", [(.37, -.25), (.37, .17), (.39, .19), (.36, .20), (.33, .19), (.33, -.0)], BRASS(), e, n=70)
            K.prim("torus", "ht", BRASS(), e, major_radius=.37, minor_radius=.045, major_segments=70)
            for i in range(10):
                a = 2 * PI * i / 10
                K.prim("uv_sphere", "ht", GOLD(), e, loc=(.37 * math.cos(a), .37 * math.sin(a), .042), radius=.017, segments=14, ring_count=8)
            K.prim("cylinder", "ht", INK(), e, loc=(0, 0, -.02), radius=.36, depth=.02, vertices=60)
        self.b = burghi() if b else None
        self.z = ziad() if z else None
        for o in (self.b, self.z):
            if o:
                o.parent = self.P
        self.u = u

    def set(self, T, t, lt, w_=5.2, amp=.8, roll=0., pitch=0., yaw=0., bk=None, zk=None, zh=(None, None), bird=None, dz=0., dx=0., hop=0.):
        """bk: keywords for Burghi (bu), zk for Ziad (zi), zh his hands in his own space."""
        from club import bu, zi
        self.B.set(t, w_, amp, **(bird or {}))
        z = self.B.B.location.z * self.B.s
        self.S.location = self.loc + Vector((dx + .05 * math.sin(.9 * t), 0, dz + .06 * math.sin(1.3 * t)))
        self.S.rotation_euler = (pitch, roll + .03 * math.sin(1.1 * t), yaw)
        self.P.location.z = z
        if self.b:
            k = dict(look=(0, 0), wide=.2, brow=0., arms=(1.2, 1.2), blink=lt - 1.2)
            k.update(bk or {})
            x, y, r = k.pop("x", 0.), k.pop("y", -.34 * self.u), k.pop("rot", 0.)
            bu(T, t, lt, self.b, x, y, r, z=self.top - .10 + hop, **k)
        if self.z:
            k = dict(yaw=0., pitch=.08, brows=.3, blink=lt - 1.8)
            k.update(zk or {})
            r = k.pop("rot", 0.)
            self.z.location, self.z.rotation_euler = (0, .64 * self.u, self.top - .86), (0, 0, r)
            zi(T, t, self.z, zh[0], zh[1], 1, **k)


class Sea:
    """Green glass to the horizon. set(t, v, storm): v = speed of the water under us along +y."""

    def __init__(self, z=-3.4, w=230, y=(-9, 170), n=240, m=170, col=None, x0=0.):
        X_, Y_ = np.meshgrid(np.linspace(-1, 1, n), np.linspace(0, 1, m) ** 2.3)
        self.Y = y[0] + (y[1] - y[0]) * Y_
        self.X = x0 + X_ * (12 + (w - 12) * Y_ ** .8)
        self.z = z
        self.o = K.mesh("sea", np.zeros((n * m, 3)), [(j * n + i, j * n + i + 1, (j + 1) * n + i + 1, (j + 1) * n + i) for j in range(m - 1) for i in range(n - 1)], col or G.WATER(), None)

    def h(self, x, y, t, v=3., storm=0.):
        yy = y - v * t
        a = 1 + 5 * storm
        far = np.exp(-np.maximum(0, np.abs(y) - 10) / 45)
        return self.z + far * a * (.07 * np.sin(.9 * yy + .5 * x + .6 * np.sin(.35 * x)) + .045 * np.sin(1.7 * yy - 1.1 * x + 1.3 * t) + .022 * np.sin(3.6 * x + 2.9 * yy - 2 * t))

    def set(self, t, v=3., storm=0.):
        A.put(self.o, np.stack([self.X, self.Y, self.h(self.X, self.Y, t, v, storm)], -1).reshape(-1, 3))


class Clouds:
    """Cream clouds that pass: n heaps of round puffs which run along +y and come again. set(t, v)."""

    def __init__(self, n=12, seed=1, x=(3.5, 22), y=(-4, 60), z=(-2.2, 4.), s=(.6, 1.7), m=None):
        q = random.Random(seed)
        self.y = y
        self.C = []
        m = m or CLOU()
        for i in range(n):
            E = K.empty("cld", (0, 0, 0))
            k = q.uniform(*s)
            for j in range(q.randint(6, 10)):
                a = q.uniform(-1, 1)
                r = k * q.uniform(.45, .8) * (1 - .45 * abs(a))
                K.prim("ico_sphere", "cl", m, E, loc=(1.5 * k * a, q.uniform(-.35, .35) * k, r * .55), scale=(r * 1.15, r, r * .85), subdivisions=4)
            self.C.append((E, q.choice((-1, 1)) * q.uniform(*x), q.uniform(*y), q.uniform(*z)))

    def set(self, t, v=2.):
        a, b = self.y
        for E, x, y, z in self.C:
            E.location = (x, a + (y - a + v * t) % (b - a), z)


def sun(loc=(0, 60, 6), r=3., es=1.0):
    return K.prim("uv_sphere", "sun", K.pbr("g_sun", (1, .42, .04), .6, emit=(1, .36, .025), es=es), None, loc=loc, radius=r, segments=60, ring_count=40)


def key(k=1., tgt=(0, 2.2, 2.4), warm=(1, .84, .56), cool=(.60, 1, .78)):
    K.light("AREA", (-2.6, -2.4, 4.6), 260 * k, warm, 2.0, tgt).visible_glossy = False
    K.light("AREA", (4.2, 1.2, 3.8), 150 * k, cool, 2.0, tgt).visible_glossy = False


def scale_dial(loc=(0, 0, 0), s=1., par=None):
    """A platform scale with a round dial. set(k 0..1): needle; returns (E, needle, bell)."""
    E = K.empty("gsc", loc, par)
    E.scale = (s,) * 3
    m = mat("g_gre", (.030, .20, .13), .35, coat=.8)
    K.prim("cube", "gs", m, E, loc=(0, 0, .055), scale=(.44, .38, .045), size=2, bevel=.03)
    K.prim("cube", "gs", BRASS(), E, loc=(0, 0, .112), scale=(.40, .34, .014), size=2, bevel=.01)
    K.prim("cube", "gs", m, E, loc=(0, .42, .62), scale=(.075, .06, .62), size=2, bevel=.03)
    K.prim("cylinder", "gs", m, E, loc=(0, .38, 1.42), rot=(PI / 2, 0, 0), radius=.34, depth=.14, vertices=80, bevel=.03)
    K.prim("cylinder", "gs", IVOR(), E, loc=(0, .305, 1.42), rot=(PI / 2, 0, 0), radius=.295, depth=.02, vertices=80)
    K.prim("torus", "gs", BRASS(), E, loc=(0, .30, 1.42), rot=(PI / 2, 0, 0), major_radius=.310, minor_radius=.022, major_segments=80)
    for i in range(21):
        a = lerp(-2.3, 2.3, i / 20)
        l = .035 if i % 5 == 0 else .018
        K.prim("cube", "gs", INK(), E, loc=((.265 - l / 2) * math.sin(a), .292, 1.42 + (.265 - l / 2) * math.cos(a)), rot=(0, a, 0), scale=(.004, .002, l / 2), size=2)
    N_ = K.empty("ndl", (0, .284, 1.42), E)
    K.prim("cube", "gs", RUST(), N_, loc=(0, 0, .10), scale=(.008, .003, .125), size=2, bevel=.002)
    K.prim("cylinder", "gs", BRASS(), N_, rot=(PI / 2, 0, 0), radius=.025, depth=.02, vertices=30)
    BL = K.empty("gbl", (0, .38, 1.80), E)
    V.lathe("gs", [(.13, 0), (.125, .03), (.10, .09), (.04, .125), (0, .13)], GOLD(), BL, n=50)

    def f(k, t=0., ring=0.):
        N_.rotation_euler.y = lerp(-2.3, 2.3, k)
        BL.rotation_euler.y = .25 * ring * math.sin(30 * t)
    f(0)
    return E, f


def clam(par=None, loc=(0, 0, 0), s=1., rot=0., open_=.3, col=(.62, .40, .17)):
    """A mud clam: two ribbed shells."""
    E = K.empty("clm", loc, par)
    E.scale, E.rotation_euler.z = (s,) * 3, rot
    m = K.pbr("g_cl%.2f" % col[0], col, .35, coat=.5, bump=.4, bscale=30, col2=tuple(c * .55 for c in col), cscale=9)
    n, k = 40, 12
    P = []
    for j in range(k + 1):
        q = j / k
        for i in range(n + 1):
            a = lerp(-1.45, 1.45, i / n)
            r = .10 * q * (1 + .02 * math.cos(24 * a))
            P.append((1.15 * r * math.sin(a), -r * math.cos(a) * 1.1 + .0, .045 * math.sin(PI * min(1, .5 + q * .5)) - .0 + .008 * (1 - q)))
    F = [(j * (n + 1) + i, j * (n + 1) + i + 1, (j + 1) * (n + 1) + i + 1, (j + 1) * (n + 1) + i) for j in range(k) for i in range(n)]
    for up in (1, -1):
        e = K.empty("clh", (0, .04, .02), E)
        e.rotation_euler.x = -open_ * .5 * up * -1
        o = K.mesh("cm", P, F, m, e)
        o.scale.z = up
        o.modifiers.new("s", "SOLIDIFY").thickness = .004
    return E


class Worm:
    """A fat mud worm in rust: set(t, points or None)."""

    def __init__(self, r=.022, L=.34, par=None, n=36, col=(.62, .20, .07)):
        self.n, self.k, self.r, self.L = n, 10, r, L
        m = K.pbr("g_wo", col, .28, coat=.8, sss=.25, bump=.5, bscale=40)
        self.o = K.mesh("wrm", np.zeros((n * 10, 3)), [(j * 10 + i, j * 10 + (i + 1) % 10, (j + 1) * 10 + (i + 1) % 10, (j + 1) * 10 + i) for j in range(n - 1) for i in range(10)] + [tuple(range(10)), tuple(range((n - 1) * 10, n * 10))], m, par)

    def set(self, t, a=(0, 0, 0), d=(1, 0, 0), side=(0, 0, 1), k=1., f=9., ph=0.):
        q = np.linspace(0, 1, self.n)[:, None]
        a, d, side = (np.array(v, float) for v in (a, d, side))
        C_ = a + d * self.L * (q - .5) * 1. + side * (.05 * k * np.sin(f * q + 5 * t + ph))
        T_ = np.gradient(C_, axis=0)
        T_ /= np.linalg.norm(T_, axis=1)[:, None]
        h = np.cross(T_, side)
        h /= np.linalg.norm(h, axis=1)[:, None] + 1e-9
        g = np.cross(T_, h)
        r = self.r * np.minimum(1, 4 * np.sqrt(np.maximum(0, .0625 - np.maximum(0, np.abs(q - .5) - .25) ** 2)) + .05) * (1 + .10 * np.sin(70 * q))
        an = 2 * PI * np.arange(10) / 10
        A.put(self.o, (C_[:, None] + r[:, None] * (h[:, None] * np.cos(an)[None, :, None] + g[:, None] * np.sin(an)[None, :, None])).reshape(-1, 3))


def mudflat(look="mud27", k=1., z=0., seed=1, tgt=(0, 2, 1.), front=-6., snow=True):
    """The airport of mud: wet ripples to the horizon, pools of sky, a snowy range far away. front = where the ground begins. Returns h(x, y)."""
    air(look, k, tgt)
    h = lambda x, y: z + .030 * math.sin(3.1 * y + .9 * math.sin(.8 * x)) + .10 * K.fbm(x * .35 + seed, y * .35, 0, 3) * min(1, max(0, (abs(x) + abs(y - 1)) * .15))
    c = front + 30
    o = K.terrain("mud", MUD(), (70, 60), 230, lambda x, y: h(x, y + c), None)
    o.location = (0, c, 0)
    K.prim("cube", "pol", K.pbr("g_poo", (.05, .075, .045), .04, coat=1.), None, loc=(0, c + 60, z - .012), scale=(120, 90, .006), size=2)
    f = lambda x, y: -1.2 + ((11 if snow else 6.5) * max(0, K.ridge(x * .040 + seed * 3.7, y * .06 + 5, 2, 5)) + 1.5) * math.exp(-(y / 13) ** 2)
    o = K.terrain("hil", K.pbr("g_hil", (.080, .105, .060), .95, bump=1.2, bscale=1.2, col2=(.30, .19, .08), cscale=.25) if snow else K.pbr("g_hig", (.055, .165, .070), .95, bump=1.2, bscale=1.2, col2=(.14, .25, .075), cscale=.25), (190, 44), 170, f, None)
    o.location = (0, 84, z)
    o.data.materials.append(G.SNOW())
    for p in o.data.polygons:
        if snow and p.center.z > 3.4 + 1.6 * K.fbm(p.center.x * .16, p.center.y * .16, 3, 4):
            p.material_index = 1
    return h


def ribbon(n=60, w=.10, m=None, par=None):
    """A flat band; put(o, P (n,3), S (n,3) or one side vector)."""
    o = K.mesh("rib", np.zeros((2 * n, 3)), [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(n - 1)], m or SAFF(), par)
    o.modifiers.new("s", "SOLIDIFY").thickness = .006

    def f(P, S=(0, 0, 1), k=1.):
        P = np.asarray(P, float)
        S = np.broadcast_to(np.asarray(S, float), P.shape)
        ww = w * k * np.minimum(1, np.minimum(np.arange(n), np.arange(n)[::-1])[:, None] / (n * .12) + .05)
        A.put(o, np.stack([P - S * ww, P + S * ww], 1).reshape(-1, 3))
    return o, f


ROUTE = [(-162, 60), (-165, 56), (-170, 52), (-175, 46), (-176, 36), (-175, 24), (-174, 12), (-174, 2), (-176, -6), (-180, -14), (-193, -21), (-197, -27), (-198, -34), (-204, -39), (-211.8, -41.2)]


def route(u, n=200):
    """lon, lat on the drawn way of B6 (after the published map in outline), u in 0..1."""
    P = np.array(ROUTE, float)
    x = np.linspace(0, 1, len(P))
    q = np.linspace(0, 1, n)
    S = np.column_stack([np.interp(q, x, P[:, i]) for i in (0, 1)])
    for _ in range(12):
        S[1:-1] = (S[:-2] + 2 * S[1:-1] + S[2:]) / 4
    return np.array([np.interp(np.atleast_1d(u), q, S[:, i]) for i in (0, 1)]).T


def way(E, r=1.012, n=140, w=.010, m=None):
    """The line of the flight on a globe G.earth. f(k) shows the first part; returns (f, at(k) -> local point)."""
    m = m or None
    at = lambda k: Vector(G.unit(*route(k)[0])) * r
    D_ = W.Dots(n, (1, .30, .01), .55, "g_way", E)
    P = np.array([at(i / (n - 1)) for i in range(n)])

    def f(k):
        D_.set(P, np.where(np.arange(n) <= k * (n - 1) + .5, w, 0.))
    return f, at


def lampbulb(loc=(0, 0, 0), s=1., par=None):
    """One small light bulb. f(k)."""
    E = K.empty("blb", loc, par)
    E.scale = (s,) * 3
    m = K.pbr("g_bul", (1, .72, .30), .15, emit=(1, .55, .14), es=0., coat=1.)
    V.lathe("lb", [(0, .34), (.07, .335), (.125, .30), (.15, .24), (.14, .17), (.09, .09), (.065, .04), (.065, 0)], m, E, n=60)
    V.lathe("lb", [(.070, .02), (.074, -.01), (.068, -.03), (.074, -.05), (.066, -.07), (.072, -.09), (.03, -.13), (0, -.13)], BRASS(), E, n=50)
    l = K.light("POINT", (0, -.02, .22), 0, (1, .66, .26), .13, None, E)

    def f(k):
        m.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"].default_value = .02 + 3.2 * k
        l.data.energy = 60 * k * s * s
    f(0)
    return E, f


# ---------------------------------------------------------------- the kitchen
def kitchen(k=1., win=1.55, look="mud27", tgt=(0, .8, 1.1), seed=2, wide=.72, floor=True):
    """Ziad's kitchen in the morning: ivory and bottle green tiles, copper pans, a window with honey light at x = win (None = no window)."""
    air(look, .55 * k, tgt)
    if floor:
        O.parquet(-4, 3, 9)
    q = random.Random(seed)
    A_, B_ = [], []
    y, d = 2.6, .26
    x0, x1, z0, z1 = (win - wide, win + wide, 1.04, 2.24) if win is not None else (9, 9, 9, 9)
    for i in range(-24, 24):
        for j in range(17):
            x, z = (i + .5) * d, (j + .5) * d
            if x0 - .10 < x < x1 + .10 and z0 - .10 < z < z1 + .10:
                continue
            (A_ if j < 4 or (i + j) % 7 == 0 else B_).append((x, y, z, d / 2 - .006, .03 + q.uniform(0, .006), d / 2 - .006))
    Y.boxes("ktl", A_, mat("g_ktg", (.022, .150, .095), .16, coat=1.), None, 0, 1, .008)
    Y.boxes("ktl", B_, mat("g_kti", (.72, .60, .38), .18, coat=1.), None, 0, 2, .008)
    g = mat("g_gro", (.20, .16, .10), .9)
    for a, b, p, q_ in ((-6.3, x0, 0, 4.5), (x1, 6.3, 0, 4.5), (x0, x1, 0, z0), (x0, x1, z1, 4.5)) if win is not None else ((-6.3, 6.3, 0, 4.5),):
        K.prim("cube", "kwl", g, None, loc=((a + b) / 2, y + .05, (p + q_) / 2), scale=((b - a) / 2, .06, (q_ - p) / 2), size=2)
    if win is not None:
        for s in (-1, 0, 1):
            K.prim("cube", "kwf", WOOD(1), None, loc=(win + s * wide, y - .02, (z0 + z1) / 2), scale=(.05 if s else .02, .09, (z1 - z0) / 2 + .05), size=2, bevel=.01)
        for z in (z0, z1):
            K.prim("cube", "kwf", WOOD(1), None, loc=(win, y - .04, z), scale=(wide + .10, .14, .045), size=2, bevel=.012)
        K.light("AREA", (win, y + .9, 2.4), 150 * k, (1, .74, .38), 1.2, (win - 1.2, .3, .7)).visible_camera = False
    K.prim("cube", "ksh", WOOD(1), None, loc=(-1.7, 2.42, 1.86), scale=(1.25, .16, .025), size=2, bevel=.01)
    for i in range(6):
        x = -2.75 + .42 * i
        c = [(.55, .20, .03), (.10, .22, .10), (.72, .50, .20)][i % 3]
        h = q.uniform(.14, .26)
        V.lathe("kja", [(0, 0), (.085, 0), (.095, .02), (.095, h), (.07, h + .03), (.07, h + .05), (0, h + .05)], mat("g_ja%d" % (i % 3), c, .25, coat=.8), None, n=40).location = (x, 2.40, 1.885)
        K.prim("cylinder", "kja", WOOD(0), None, loc=(x, 2.40, 1.885 + h + .065), radius=.075, depth=.04, vertices=36, bevel=.008)
    K.tube("krl", [(-2.9, 2.44, 1.66), (-.5, 2.44, 1.66)], .012, BRASS(), None)
    for i in range(5):
        x, r = -2.7 + .50 * i, .10 + .025 * (i % 3)
        K.prim("cylinder", "kpn", COP(), None, loc=(x, 2.42, 1.66 - .16 - r), rot=(PI / 2, 0, 0), radius=r, depth=.07, vertices=60, bevel=.015)
        K.tube("kpn", [(x, 2.42, 1.67), (x, 2.42, 1.66 - .18)], .012, BRASS(), None)
    K.light("AREA", (-2.2, -2.2, 3.6), 120 * k, (1, .82, .54), 1.6, tgt).visible_glossy = False
    K.light("AREA", (2.4, -1.6, 2.6), 45 * k, (.62, 1, .78), 1.4, tgt).visible_glossy = False


def table(x=0., y=.95, z=.63, r=.80, cloth=True):
    """The breakfast table: a round top, a cloth in honey checks."""
    K.prim("cylinder", "tb", WOOD(1), None, loc=(x, y, z - .035), radius=r, depth=.06, vertices=90, bevel=.015)
    K.tube("tb", [(x, y, 0), (x, y, z - .06)], .08, WOOD(1), None)
    V.lathe("tb", [(0, 0), (.38, 0), (.39, .04), (.10, .10), (0, .10)], WOOD(1), None, n=60).location = (x, y, 0)
    if cloth:
        n, R0 = 96, r + .02
        V_, F_ = [], [[], []]
        rr = [0, .2, .4, .6, .8, 1.]
        for j, q in enumerate(rr):
            for i in range(n):
                a = 2 * PI * i / n
                V_.append((x + R0 * q * math.cos(a), y + R0 * q * math.sin(a), z + .002))
        for e, dz in ((1.03, -.09), (1.06, -.20)):
            for i in range(n):
                a = 2 * PI * i / n
                f = 1 + .05 * math.sin(9 * a) * (e > 1.04)
                V_.append((x + R0 * e * f * math.cos(a), y + R0 * e * f * math.sin(a), z + dz))
        for j in range(7):
            for i in range(n):
                F_[(j + i // 6) % 2].append((j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i))
        for f, m in zip(F_, (mat("g_cl0", (.80, .50, .12), .9, bump=.3, bscale=80), IVOR())):
            K.mesh("tbc", V_, f, m, None)


def plate(loc=(0, 0, 0), r=.17, col=None, par=None):
    E = K.empty("plt", loc, par)
    V.lathe("pl", [(0, .010), (r * .62, .010), (r, .030), (r * 1.02, .026), (r * .64, .0), (0, .0)], col or IVOR(), E, n=70)
    V.lathe("pl", [(r * .985, .0305), (r * 1.022, .0285), (r * 1.022, .025)], mat("g_plr", (.03, .20, .13), .3, coat=.8), E, n=70)
    return E


def toast(loc=(0, 0, 0), rot=(0, 0, 0), par=None, s=1.):
    E = K.empty("tst", loc, par)
    E.rotation_euler, E.scale = rot, (s,) * 3
    K.prim("cube", "ts", K.pbr("g_to", (.62, .34, .10), .9, bump=.8, bscale=30, col2=(.78, .50, .20), cscale=5), E, scale=(.070, .070, .013), size=2, bevel=.012)
    return E


def egg(loc=(0, 0, 0), par=None, s=1., seed=1):
    """A fried egg."""
    E = K.empty("egg", loc, par)
    E.scale = (s,) * 3
    n = 48
    P = [(0, 0, .010)] + [(.085 * (1 + .16 * math.sin(3 * a + seed) + .08 * math.sin(5 * a)) * q * math.cos(a), .085 * (1 + .16 * math.sin(3 * a + seed) + .08 * math.sin(5 * a)) * q * math.sin(a), .010 * (1 - q ** 4)) for q in (.4, .75, 1.) for a in np.linspace(0, 2 * PI, n, endpoint=False)]
    F = [(0, 1 + i, 1 + (i + 1) % n) for i in range(n)] + [(1 + j * n + i, 1 + (j + 1) * n + i, 1 + (j + 1) * n + (i + 1) % n, 1 + j * n + (i + 1) % n) for j in range(2) for i in range(n)]
    K.mesh("eg", P, F, mat("g_egw", (.92, .88, .76), .3, coat=.6, sss=.3), E)
    K.prim("uv_sphere", "eg", K.pbr("g_egy", (1, .42, .02), .16, coat=1., sss=.3), E, loc=(.005, .0, .010), scale=(.034, .034, .022), segments=36, ring_count=20)
    return E


def spoon(loc=(0, 0, 0), rot=(0, 0, 0), par=None, s=1.):
    """A brass spoon along y, bowl at -y."""
    E = K.empty("spn", loc, par)
    E.rotation_euler, E.scale = rot, (s,) * 3
    K.tube("sp", [(0, .17, .004), (0, .05, .002), (0, -.05, .0), (0, -.075, .0)], .0065, BRASS(), E, [1.3, .8, .7, 1.2])
    K.prim("uv_sphere", "sp", BRASS(), E, loc=(0, -.112, .0), scale=(.026, .042, .008), segments=36, ring_count=20)
    return E


def cup(loc=(0, 0, 0), s=1., par=None, full=True):
    E = K.empty("cup", loc, par)
    E.scale = (s,) * 3
    m = mat("g_cup", (.46, .115, .022), .25, coat=.9)
    V.lathe("cu", [(0, 0), (.040, 0), (.052, .012), (.062, .06), (.066, .105), (.061, .105), (.056, .06), (.046, .016), (0, .012)], m, E, n=60)
    K.tube("cu", [(.060, 0, .088), (.100, 0, .085), (.104, 0, .045), (.056, 0, .030)], .008, m, E)
    if full:
        K.prim("cylinder", "cu", mat("g_cof", (.055, .022, .008), .06, coat=1.), E, loc=(0, 0, .092), radius=.0605, depth=.004, vertices=50)
    return E


# ---------------------------------------------------------------- the left luggage
def hall(k=1., w=9., seed=1, tgt=(0, .8, 1.), y=2.7, gone=()):
    """The luggage room of the mud airport: a wall of lockers in bottle green and walnut, brass lamps, a floor of oak."""
    air("mud27", .45 * k, tgt)
    O.parquet(-4, y + .2, w / 2 + 1)
    E = O.drawers(None, w + 2, 4.6, .62, .46, seed, gone, 1, open_=.03)
    E.location = (0, y, 0)
    for o in O.under(E):
        if o.name.startswith("dw"):
            o.data.materials[0] = K.pbr("g_loc", (.022, .150, .095), .30, coat=.7, bump=.15, bscale=6, col2=(.030, .115, .070), cscale=.9)
    for x in (-1.7, .1, 1.9):
        O.lamp((x, 1.5, 2.65), 1.15, 42 * k)
    K.light("AREA", (-2.4, -2.4, 3.4), 170 * k, (1, .82, .54), 1.8, tgt).visible_glossy = False
    K.light("AREA", (2.8, -1.2, 2.4), 70 * k, (.60, 1, .78), 1.6, tgt).visible_glossy = False


OC = {"stomach": (.52, .165, .060), "liver": (.225, .060, .030), "kidney": (.36, .095, .045), "gut": (.62, .29, .115)}


class Organ:
    """A sleepy lodger of the belly: stomach, liver, kidney, gut (a coil). set(t, look, blink...)."""

    def __init__(self, kind, loc=(0, 0, 0), s=1., rot=0., par=None, mask=False):
        E = self.E = K.empty("org", loc, par)
        E.rotation_euler.z, E.scale = rot, (s,) * 3
        self.B = K.empty("orb", (0, 0, 0), E)
        m = K.pbr("g_or" + kind, OC[kind], .30, coat=.7, sss=.25, bump=.25, bscale=9)
        B = self.B
        if kind == "stomach":
            K.tube("or", [(.045, 0, .42), (.03, 0, .34), (-.03, 0, .25), (-.03, 0, .15), (.07, 0, .085), (.17, 0, .12), (.20, 0, .19)], .10, m, B, [.32, .55, 1.12, 1.35, 1.15, .62, .30])
            f, self.r = (-.045, -.118, .225), .034
        elif kind == "liver":
            K.prim("ico_sphere", "or", m, B, loc=(-.04, 0, .12), rot=(0, .20, 0), scale=(.22, .10, .115), subdivisions=5)
            K.prim("ico_sphere", "or", m, B, loc=(.13, 0, .16), rot=(0, .35, 0), scale=(.13, .085, .085), subdivisions=5)
            f, self.r = (-.03, -.092, .150), .032
        elif kind == "kidney":
            K.tube("or", [(.035, 0, .03), (-.02, 0, .08), (-.035, 0, .14), (-.02, 0, .20), (.035, 0, .25)], .07, m, B, [.75, 1.0, .95, 1.0, .75])
            for z_ in (.03, .25):
                K.prim("uv_sphere", "or", m, B, loc=(.035, 0, z_), radius=.0525, segments=30, ring_count=20)
            f, self.r = (-.02, -.066, .175), .025
        else:
            P_ = [(.19 * (1 - .10 * i / 60) * math.cos(.42 * i), .19 * (1 - .10 * i / 60) * math.sin(.42 * i), .045 + .0062 * i) for i in range(52)]
            K.tube("or", P_, .043, m, B, [.7, 1, 1, 1, 1, .9, .7])
            f, self.r = (.0, -.225, .21), .030
        self.f = K.empty("orf", f, B)
        self.eyes = Z5.eyes(self.f, self.r, self.r * 1.25, 0, 0)
        self.mask = None
        if mask:
            self.mask = K.prim("uv_sphere", "or", EM_(), self.f, loc=(0, -.012, .002), scale=(self.r * 2.6, self.r * .75, self.r * 1.15), segments=36, ring_count=20)
            K.tube("or", [(-self.r * 2.5, 0, 0), (-self.r * 3.2, .06, .01)], .006, INK(), self.f)
            K.tube("or", [(self.r * 2.5, 0, 0), (self.r * 3.2, .06, .01)], .006, INK(), self.f)

    def set(self, t, look=(0, 0), blink=9., wide=0., k=1., hop=0.):
        b = 1 + .035 * math.sin(3.1 * t)
        self.B.scale = (k / b ** .5, k / b ** .5, k * b)
        self.B.location.z = .06 * abs(math.sin(7 * t)) * hop
        Z5.look(self.eyes, look[0], look[1], self.r, blink, wide)


EM_ = lambda: mat("g_emr", (.02, .20, .13), .6, sss=.05)


def openbag(s=1., col=(.30, .11, .030), par=None):
    """A leather suitcase whose lid opens at the back. Inside .84 x .52. f(k 0..1)."""
    E = K.empty("obg", (0, 0, 0), par)
    E.scale = (s,) * 3
    m = mat("g_ob%.2f" % col[0], col, .55, bump=.5, bscale=20, coat=.3)
    li = mat("g_lin", (.66, .40, .14), .9, bump=.3, bscale=60)
    for x, y, a, b in ((0, -.27, .44, .018), (0, .27, .44, .018), (-.43, 0, .018, .27), (.43, 0, .018, .27)):
        K.prim("cube", "ob", m, E, loc=(x, y, .12), scale=(a, b, .12), size=2, bevel=.012)
    K.prim("cube", "ob", li, E, loc=(0, 0, .02), scale=(.42, .26, .015), size=2)
    LD = K.empty("lid", (0, .27, .24), E)
    K.prim("cube", "ob", m, LD, loc=(0, -.27, .035), scale=(.448, .288, .035), size=2, bevel=.015)
    K.prim("cube", "ob", li, LD, loc=(0, -.27, -.002), scale=(.42, .26, .004), size=2)
    for q in (-.25, .25):
        K.prim("cube", "ob", BRASS(), E, loc=(q, -.292, .20), scale=(.030, .008, .035), size=2, bevel=.004)
        for q2 in (-.02, .02):
            K.prim("cube", "ob", BRASS(), LD, loc=(q * 1.68, -.27 + q2 * 12, .036), scale=(.034, .04, .042), size=2, bevel=.008)
    K.tube("ob", [(-.09, -.29, .12), (-.08, -.35, .13), (.08, -.35, .13), (.09, -.29, .12)], .014, INK(), E)

    def f(k):
        LD.rotation_euler.x = -1.85 * k
    f(0)
    return E, f


# ---------------------------------------------------------------- the empty hall
def benches(loc=(0, 0, 0), n=5, rot=0.):
    """A row of leather seats on a brass rail; low, made for birds."""
    E = K.empty("bnc", loc)
    E.rotation_euler.z = rot
    w = .46
    K.prim("cube", "bn", BRASS(), E, loc=(0, 0, .24), scale=(n * w / 2, .025, .02), size=2, bevel=.006)
    for s in (-1, 1):
        K.tube("bn", [(s * (n * w / 2 - .2), -.16, .01), (s * (n * w / 2 - .2), 0, .24), (s * (n * w / 2 - .2), .16, .01)], .018, BRASS(), E)
    for i in range(n):
        x = (i - (n - 1) / 2) * w
        K.prim("cube", "bn", LEAT(), E, loc=(x, 0, .30), scale=(.19, .18, .040), size=2, bevel=.032)
        K.prim("cube", "bn", LEAT(), E, loc=(x, .20, .50), rot=(-.16, 0, 0), scale=(.19, .035, .19), size=2, bevel=.030)
    return E


def terminal(k=1., look="dusk27", seed=2, y=6.5, w=8., deep=-3., tgt=(0, 2, 1.), mud=True):
    """The departure hall on stilts: a shining checked floor, tall arches of brass and glass, the mud and the honey sky behind."""
    if mud:
        mudflat(look, k, -.9, seed, tgt, y + .4)
    else:
        air(look, k, tgt)
    a, b, d = [], [], .5
    for i in range(int(2 * w / d)):
        for j in range(int((y - deep) / d)):
            (a if (i + j) % 2 else b).append((-w + (i + .5) * d, deep + (j + .5) * d, -.01, d / 2 - .004, d / 2 - .004, .01))
    Y.boxes("tfl", a, mat("g_tf0", (.66, .52, .30), .10, coat=1.), None, 0, 1, 0)
    Y.boxes("tfl", b, mat("g_tf1", (.030, .125, .085), .10, coat=1.), None, 0, 2, 0)
    K.prim("cube", "tfl", WOOD(2), None, loc=(0, (deep + y) / 2, -.06), scale=(w, (y - deep) / 2, .035), size=2)
    n = 5
    q = 2 * w / n
    B = BRASS()
    for i in range(n + 1):
        x = -w + i * q
        K.prim("cylinder", "tcl", B, None, loc=(x, y, 1.6), radius=.09, depth=3.3, vertices=40)
        K.prim("cylinder", "tcl", WOOD(2), None, loc=(x, y, .15), radius=.15, depth=.30, vertices=40, bevel=.02)
    for i in range(n):
        x = -w + (i + .5) * q
        P_ = [(x + q / 2 * math.cos(c), y, 3.2 + q / 2 * math.sin(c)) for c in np.linspace(0, PI, 21)]
        K.tube("tcl", P_, .06, B, None)
        for c in (.25, .5, .75):
            K.tube("tcl", [(x, y, 3.2), (x + q / 2 * math.cos(PI * c), y, 3.2 + q / 2 * math.sin(PI * c))], .025, B, None)
        for z in (1.1, 2.15, 3.2):
            K.prim("cylinder", "tcl", B, None, loc=(x, y, z), rot=(0, PI / 2, 0), radius=.022, depth=q, vertices=16)
        for c in (-.25, 0, .25):
            K.prim("cylinder", "tcl", B, None, loc=(x + c * q, y, 1.6), radius=.018, depth=3.2, vertices=16)
    K.light("AREA", (-3.2, -2.6, 4.4), 330 * k, (1, .80, .50), 2.2, tgt).visible_glossy = False
    K.light("AREA", (3.6, .4, 3.4), 130 * k, (.60, 1, .78), 1.8, tgt).visible_glossy = False


def ghosts(objs):
    """Things that only mirrors see."""
    for E in objs:
        for o in O.under(E):
            o.visible_camera = o.visible_shadow = o.visible_diffuse = False


# ---------------------------------------------------------------- weather
class Rain:
    """Streaks of rain in a box round c. set(t, v): v = velocity vector."""

    def __init__(self, n=900, box=((-5, 5), (-3, 9), (-1, 6)), seed=1, w=.004, l=.055, col=(.52, .66, .50)):
        q = np.random.default_rng(seed)
        self.b = np.array(box, float)
        self.P = q.random((n, 3))
        self.r, self.l = w * (.6 + q.random(n)), l
        self.o = K.mesh("rn", np.zeros((n * 6, 3)), [f for k in range(n) for f in ((6 * k, 6 * k + 1, 6 * k + 4, 6 * k + 3), (6 * k + 1, 6 * k + 2, 6 * k + 5, 6 * k + 4), (6 * k + 2, 6 * k, 6 * k + 3, 6 * k + 5))],
                        K.pbr("g_rn", col, .2, emit=col, es=.35), None)
        self.o.visible_shadow = False

    def set(self, t, v=(0, 6, -9)):
        v = np.array(v, float)
        d = self.b[:, 1] - self.b[:, 0]
        P = self.b[:, 0] + (self.P * d + v * t) % d
        e = np.array([(1, 0, 0), (-.5, .87, 0), (-.5, -.87, 0)]) * 1.
        c = np.array(bpy.context.scene.camera.location) if bpy.context.scene.camera else np.zeros(3)
        r = self.r * (np.linalg.norm(P - c, axis=1) > 2.8)
        a = P[:, None] + r[:, None, None] * e
        A.put(self.o, np.concatenate([a, a + v * (self.l * .5 * (r > 0))[:, None, None]], 1).reshape(-1, 3))


def stormwall(y=30, w=60, h=26, n=170, seed=1, z0=-4., gap=None, s=(2.2, 4.6), m=None, dark=True):
    """A wall of dark cloud from the sea to the sky. Returns (objects, base positions, radii)."""
    q = random.Random(seed)
    M_ = m or [K.pbr("g_sw%d" % i, c, .95, sss=.25, bump=.8, bscale=1.3) for i, c in enumerate(((.115, .135, .100), (.19, .205, .145), (.30, .28, .165)))]
    out = []
    for i in range(n):
        z = z0 + h * (q.random() ** 1.1)
        x = q.uniform(-w / 2, w / 2)
        r = q.uniform(*s)
        k = 2 if z > z0 + .72 * h and q.random() < .6 else (1 if q.random() < .4 else 0)
        o = K.prim("ico_sphere", "sw", M_[k] if isinstance(M_, list) else M_, None, loc=(x, y + q.uniform(-1.5, 3.5) - 3.2 * math.sin(PI * (z - z0) / h), z), scale=(r * 1.2, r * .9, r * .95), subdivisions=4)
        out.append((o, Vector(o.location), r))
        for j in range(7):                                   # small puffs on the side we see
            a, b = q.uniform(-1.3, 1.3), q.uniform(-.7, 1.35)
            d = Vector((math.sin(a) * math.cos(b), -math.cos(a) * math.cos(b), math.sin(b)))
            c = r * q.uniform(.22, .50)
            K.prim("ico_sphere", "sw", (M_[min(2, k + (b > .5))] if isinstance(M_, list) else M_), o, loc=d * .93, scale=(c / r, c / r, c / r * .9), subdivisions=3)
    return out


def feather(L=1., w=.12, m="mid", par=None, loc=(0, 0, 0), rot=(0, 0, 0)):
    """One big feather along +y, quill at the origin, with barbs in relief and a light edge."""
    E = K.empty("fth", loc, par)
    E.rotation_euler = rot
    n, k = 60, 13
    q = np.linspace(0, 1, n)
    wq = w * np.minimum(1, np.sin(PI * np.clip(.06 + .94 * q ** .8, 0, 1)) ** .6 + .02)
    wq[-1] = .001
    V_ = []
    for j in range(n):
        for i in range(k):
            e = (i / (k - 1)) * 2 - 1
            V_.append((wq[j] * e, L * (.10 + .90 * q[j]) - .10 * L * abs(e) * (1 - q[j]) * .6, .05 * L * q[j] ** 2 - .18 * wq[j] * abs(e) + .0035 * L * math.sin(110 * q[j] + 9 * abs(e)) * (abs(e) > .08)))
    o = K.mesh("ft", V_, [(j * k + i, j * k + i + 1, (j + 1) * k + i + 1, (j + 1) * k + i) for j in range(n - 1) for i in range(k - 1)], FM[m](), E)
    o.data.materials.append(FM["edge"]())
    for p in o.data.polygons:
        i = p.index % (k - 1)
        if i in (0, k - 2) or p.index // (k - 1) > n - 6:
            p.material_index = 1
    o.modifiers.new("s", "SOLIDIFY").thickness = .004 * L
    K.tube("ft", [(0, -.12 * L, -.004), (0, .10 * L, .004), (0, .5 * L, .018 * L), (0, .98 * L, .05 * L)], .011 * L, IVOR(), E, [1.1, 1, .6, .15])
    return E, o


class Compass:
    """A brass compass with a lid. set(a): needle. Face to +z, 1 unit = .5 radius."""

    def __init__(self, loc=(0, 0, 0), s=1., par=None, lid=True):
        E = self.E = K.empty("cmp", loc, par)
        E.scale = (s,) * 3
        V.lathe("cp", [(0, -.07), (.44, -.07), (.50, -.03), (.50, .05), (.47, .07), (.45, .05), (.45, .02), (0, .02)], BRASS(), E, n=90)
        K.prim("cylinder", "cp", IVOR(), E, loc=(0, 0, .022), radius=.445, depth=.006, vertices=90)
        for i in range(32):
            a = PI * i / 16
            K.prim("cube", "cp", INK(), E, loc=(.40 * math.sin(a), .40 * math.cos(a), .0265), rot=(0, 0, -a), scale=(.0035 if i % 8 else .010, .030 if i % 4 == 0 else .014, .001), size=2)
        for i in range(8):
            a = PI * i / 4
            r = .30 if i % 2 == 0 else .19
            c = [(r * math.sin(a), r * math.cos(a), .028), (.055 * math.sin(a + .5), .055 * math.cos(a + .5), .028), (0, 0, .034), (.055 * math.sin(a - .5), .055 * math.cos(a - .5), .028)]
            K.mesh("cp", c, [(0, 1, 2), (0, 2, 3)], mat("g_ros", (.040, .24, .15), .5) if i % 2 == 0 else SAFF(), E)
        N_ = self.N = K.empty("cpn", (0, 0, .055), E)
        for s_, m in ((1, RUST()), (-1, INK())):
            K.mesh("cp", [(-.040, 0, 0), (.040, 0, 0), (0, s_ * .36, 0), (0, 0, .012)], [(0, 3, 2), (3, 1, 2)], m, N_)
        K.prim("uv_sphere", "cp", GOLD(), N_, radius=.028, segments=24, ring_count=16)
        K.prim("torus", "cp", BRASS(), E, loc=(0, .57, 0), major_radius=.07, minor_radius=.016, major_segments=40)
        if lid:
            e = K.empty("cpl", (0, .50, .06), E)
            e.rotation_euler.x = -1.9
            o = V.lathe("cp", [(0, .05), (.30, .045), (.47, .02), (.50, 0), (.46, .005), (0, .03)], BRASS(), e, n=90)
            o.location = (0, -.50, 0)

    def set(self, a):
        self.N.rotation_euler.z = a


def atoll(loc=(0, 0, 0), s=1., n=26, seed=3, m=5):
    """A ring of white sand with a pale lagoon and palms."""
    import tambora as TB
    E = K.empty("atl", loc)
    E.scale = (s,) * 3
    k, r = 260, 26
    q = random.Random(seed)
    a = np.linspace(0, 2 * PI, k)
    x = np.linspace(0, 1, r)
    R0 = 1 + .16 * np.sin(2 * a + 1) + .07 * np.sin(5 * a) + .03 * np.sin(11 * a)
    W0 = .20 + .09 * np.sin(3 * a + 2) + .04 * np.sin(7 * a)
    rad = R0[:, None] + W0[:, None] * (x[None] * 2.2 - 1.1)
    z = .085 * np.clip(1 - (x[None] * 2.2 - 1.1) ** 2, -.5, 1) + .008 * np.sin(20 * a)[:, None]
    K.mesh("at", np.stack([1.35 * rad * np.cos(a)[:, None], rad * np.sin(a)[:, None], z], -1).reshape(-1, 3), [(i * r + j, i * r + j + 1, (i + 1) * r + j + 1, (i + 1) * r + j) for i in range(k - 1) for j in range(r - 1)], SAND(), E)
    for sc, c, zz in ((1.33, (.045, .40, .27), .012), (.96, (.13, .62, .40), .020)):
        K.mesh("at", [(0, 0, zz)] + [(1.35 * sc * p * math.cos(b), sc * p * math.sin(b), zz) for p, b in zip(R0, a)], [(0, i + 1, i + 2) for i in range(k - 1)], K.pbr("g_lag%.2f" % sc, c, .12, coat=1.), E)
    H = []
    for i in range(n):
        j = q.randrange(k)
        e = R0[j] + q.uniform(-.3, .3) * W0[j]
        H.append(TB.palm((1.35 * e * math.cos(a[j]), e * math.sin(a[j]), .06), q.uniform(.17, .27), E, q.uniform(.1, .4), q.randrange(m))[1])
    return E, H
