"""The kit of film 34 «أقدم خصام في التاريخ»: the Gobi, today and 75 million years ago; Velociraptor ("Velo") and Protoceratops ("Proto"), alive and as bones; a round tent that is an office for peace.

Look: honey dunes, a teal evening, orange doors, emerald cloth, copper tea. Everything faces -y; a figure's (0, 0, 0) is the ground under it.
The animals are sculpted in sculpt34.py (assets/v34_*, p34_*). Bones and living animals share one skeleton of empties: every pose fits both."""
import math
import os
import random

try:
    import bpy
    import cola as CO
    import court as J
    import godwit as P
    import kit as K
    import lost as O
    import marac as L
    import nerves as W
    import numpy as np
    import oklo as OK
    import rogue as U
    import taiga as A
    import theia as H
    import villa as V
    from club import bu, zi
    from mathutils import Matrix, Vector
    from rogue import RL, RR, CREAM, GOLD, IRON, PI, SAFF, TERRA, ball, box, cyl, ease, folk, glow, lerp, mat, ring, seg
    A.SKY.update({
        "eve34": ((.110, .080, .045), [(0, (.10, .055, .02)), (.27, (.98, .50, .085)), (.33, (.70, .42, .12)), (.46, (.14, .26, .19)), (1, (.012, .085, .095))], (-7, 3, 3.2), 3.0, (1, .70, .36)),
        "noon34": ((.190, .150, .085), [(0, (.16, .10, .04)), (.28, (.86, .66, .34)), (.34, (.42, .60, .48)), (.50, (.09, .38, .40)), (1, (.012, .15, .21))], (-5, -5, 9), 3.6, (1, .90, .68)),
        "nit34": ((.050, .068, .060), [(0, (.012, .018, .014)), (.27, (.11, .20, .15)), (.34, (.040, .115, .100)), (.52, (.012, .050, .053)), (1, (.003, .012, .017))], (-5, -6, 8), 1.0, (.80, 1, .86)),
        "strm34": ((.120, .080, .035), [(0, (.08, .05, .02)), (.27, (.46, .25, .055)), (.36, (.30, .18, .055)), (.6, (.12, .10, .045)), (1, (.030, .040, .026))], (-5, -5, 7), 1.7, (1, .78, .48)),
        "dwn34": ((.150, .120, .070), [(0, (.12, .08, .03)), (.28, (1., .66, .22)), (.35, (.70, .58, .28)), (.50, (.16, .36, .28)), (1, (.015, .11, .13))], (7, -4, 5), 2.8, (1, .82, .52))})
except ImportError:                                                 # finish.py reads scene files outside Blender
    pass
PI = math.pi


# ---------------------------------------------------------------- the two
def ziad(loc=(0, 0, 0), rot=0.):
    """Ziad in the desert: a jumper of deep teal, sand trousers, the honey scarf."""
    z = U.ziad(loc, rot)
    for n, c, c2 in (("z_c25", (.018, .150, .125), (.012, .105, .090)), ("z_o25", (.36, .235, .105), (.28, .175, .075))):
        for m in bpy.data.materials:
            if m.name.startswith(n):
                for nd in m.node_tree.nodes:
                    if nd.type == "VALTORGB":
                        nd.color_ramp.elements[0].color, nd.color_ramp.elements[-1].color = (*c, 1), (*c2, 1)
                i = m.node_tree.nodes["Principled BSDF"].inputs["Base Color"]
                if not i.is_linked:
                    i.default_value = (*c, 1)
    return z


def felt(par=None, s=1.):
    """The peacemaker's hat: a small round felt hat, rust, a gold cord and an olive twig. Rim at z = 0."""
    E = K.empty("fht", (0, 0, 0), par)
    E.scale = (s,) * 3
    m = K.pbr("w_flt", (.44, .100, .020), .9, bump=.6, bscale=70)
    V.lathe("fht", [(.36, .0), (.43, -.012), (.435, .006), (.36, .020), (.300, .030), (.292, .13), (.262, .215), (.17, .262), (0, .275)], m, E, n=90)
    V.lathe("fhb", [(.304, .030), (.312, .040), (.309, .075), (.300, .082)], GOLD(), E, n=90)
    K.tube("fht", [(.27, -.13, .05), (.33, -.16, .15), (.35, -.14, .26), (.32, -.10, .36)], .009, O.WOOD(1), E, [1.2, .6])
    g = K.pbr("w_olv", (.12, .24, .045), .6, bump=.2, bscale=40, coat=.2)
    for i in range(6):
        k = i / 5
        o = ball(g, E, (.315 + .06 * math.sin(2.4 * k) + (.045 if i % 2 else -.045), -.155 + .05 * k, .12 + .24 * k), (.040, .010, .017))
        o.rotation_euler = (0, (-.7 if i % 2 else .7 + PI), .2)
    return E


def burghi(hat=True, sash=True, whistle=True):
    """Burghi the peacemaker: the felt hat (empty "fht"), an emerald sash, a brass whistle on a cord (empty "wst")."""
    b = P.burghi(cap=False, pillow=False)
    H_, B = bpy.data.objects["b_head"], bpy.data.objects["b_body"]
    if hat:
        c = felt(H_, 1.0)
        c.location, c.rotation_euler = (0, .045, .275), (-.12, .07, 0)
    if sash:
        m = K.pbr("w_ssh", (.020, .20, .095), .6, bump=.3, bscale=60, coat=.1)
        n = 60
        a = np.linspace(0, 2 * PI, n, endpoint=False)
        q = np.stack([np.cos(a), np.sin(a), 0 * a], 1)
        T_ = np.stack([q * .262 + (0, 0, .045), q * .262 + (0, 0, -.045), q * .272 + (0, 0, .040), q * .272 + (0, 0, -.040)], 0)
        c, s = math.cos(.72), math.sin(.72)
        R = np.array(((c, 0, s), (0, 1, 0), (-s, 0, c)))
        P_ = (T_.reshape(-1, 3) @ R.T) * (1.06, 1.06, 1.06) + (0, 0, .245)
        f = [(2 * n + i, 2 * n + (i + 1) % n, 3 * n + (i + 1) % n, 3 * n + i) for i in range(n)]
        K.mesh("ssh", P_, f, m, B).modifiers.new("t", "SOLIDIFY").thickness = .012
        cyl(GOLD(), B, (.0, -.292, .26), .052, .016, (PI / 2, 0, 0))
    if whistle:
        K.tube("wst", [(-.10, -.22, .42), (-.15, -.28, .32), (-.13, -.305, .24)], .006, SAFF(), B)
        w = K.empty("wst", (-.13, -.318, .205), B)
        ball(GOLD(), w, (0, 0, 0), .036)
        box(GOLD(), w, (.035, 0, .018), (.075, .030, .024), bevel=.004)
    return b


def BONE():
    return K.pbr("w_bon", (.80, .67, .45), .62, bump=.35, bscale=26, col2=(.60, .44, .25), cscale=6, sss=.05)


def CLAW(k=0):
    return K.pbr("w_clw%d" % k, ((.030, .022, .016), (.66, .52, .33))[k], .18 if not k else .5, coat=.8 if not k else 0., bump=.12, bscale=30)


def bn(par, a, b, r=.012, m=None):
    """A bone from a to b: thin in the middle, two knobs."""
    a, b = np.array(a, float), np.array(b, float)
    m = m or BONE()
    K.tube("bon", [tuple(lerp(a, b, u)) for u in (0, .12, .3, .5, .7, .88, 1)], r, m, par, [1.45, 1.15, .82, .74, .82, 1.12, 1.4])
    ball(m, par, a, r * 1.5)
    ball(m, par, b, r * 1.5)


def spine(par, pts, n, r0, r1, sp0=.0, sp1=.0, name="spn", m=None):
    """Vertebrae along a line; sp = height of the upper spines."""
    P_ = np.array(pts, float)
    d = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P_, axis=0), axis=1))]
    s = np.linspace(0, d[-1], n)
    q = np.stack([np.interp(s, d, P_[:, i]) for i in range(3)], 1)
    m = m or BONE()
    for i in range(n):
        u = i / (n - 1)
        r = lerp(r0, r1, u)
        t_ = q[min(i + 1, n - 1)] - q[max(i - 1, 0)]
        t_ /= np.linalg.norm(t_)
        o = ball(m, par, q[i], (r * .95, d[-1] / n * .47, r))
        o.rotation_euler = (math.atan2(t_[2], t_[1]) if t_[1] else PI / 2, 0, 0)
        h = lerp(sp0, sp1, u)
        if h > .004:
            up = np.array((0, -t_[2], t_[1])) * (1 if t_[1] >= 0 else -1)
            K.tube("spn", [tuple(q[i]), tuple(q[i] + up * (h + r) + t_ * h * .25)], r * .30, m, par, [1.2, .8])
    return q


def coat_(par, name, n, line, L_, w, cut, seed=1, dark=1., skip=None):
    """Feathers on a sculpt: roots on its surface, tips towards the tail along `line` (points from the head to the tail)."""
    d = np.load(os.path.join(K.HERE, "assets", name + ".npz"))
    v, f, c = d["v"].astype(float), d["f"], d["c"]
    a = np.cross(v[f[:, 1]] - v[f[:, 0]], v[f[:, 2]] - v[f[:, 0]])
    ar = np.linalg.norm(a, axis=1)
    r = np.random.default_rng(seed)
    k = r.choice(len(f), n * 2, p=ar / ar.sum())
    b = r.dirichlet((1, 1, 1), n * 2)
    p = (v[f[k]] * b[:, :, None]).sum(1)
    N = a[k] / ar[k][:, None]
    cl = c[f[k][:, 0]]
    ln = np.array(line, float)
    mid, dr = (ln[1:] + ln[:-1]) / 2, np.diff(ln, axis=0)
    dr /= np.linalg.norm(dr, axis=1)[:, None]
    wt = np.exp(-((p[:, None, :] - mid[None]) ** 2).sum(-1) / .012)
    D = (wt[:, :, None] * dr[None]).sum(1) + 1e-6
    D -= (D * N).sum(1)[:, None] * N
    D /= np.linalg.norm(D, axis=1)[:, None]
    ok = cut(p, N) if cut else np.ones(len(p), bool)
    p, N, D, cl = (q[ok][:n] for q in (p, N, D, cl))
    m = len(p)
    ll = L_ * r.uniform(.75, 1.25, m)
    P_ = P.leaves(p - N * .003, D + N * .10, N, ll, w * r.uniform(.8, 1.2, m), lift=.10, cup=.25)
    o = K.mesh("cot", P_, P.lfaces(m), PLUME(), par)
    at = o.data.color_attributes.new("c", "FLOAT_COLOR", "POINT")
    tip = np.tile(np.repeat(np.linspace(1.0, .55, 7), 3), m)
    q = np.repeat(cl * r.uniform(.72, 1.25, m)[:, None], 21, 0) * tip[:, None] * dark
    at.data.foreach_set("color", np.c_[np.clip(q, 0, 1), np.ones(m * 21)].astype(np.float32).ravel())
    return o


def PLUME():
    return bpy.data.materials.get("w_plm") or J.skin("w_plm", .72, .25, 60., .05, .06)


def quills(par, P0, D, N, L_, w, col, tip, name="qui"):
    """Long feathers (arrays), dark bars near the tip."""
    m = len(P0)
    D = np.array(D, float)
    D /= np.linalg.norm(D, axis=1)[:, None]
    V_ = P.leaves(P0, D, N, L_, w, lift=.10, cup=.20)
    o = K.mesh(name, V_, P.lfaces(m), PLUME(), par)
    at = o.data.color_attributes.new("c", "FLOAT_COLOR", "POINT")
    q = np.tile(np.repeat(np.array((0, 0, 0, 1, 0, 1, 1.)), 3), m)[:, None]
    c = np.array(col) * (1 - q) + np.array(tip) * q
    at.data.foreach_set("color", np.c_[c, np.ones(len(c))].astype(np.float32).ravel())
    o.modifiers.new("t", "SOLIDIFY").thickness = .002
    return o


def eye_(par, loc, r, yaw, iris=(.92, .50, .03), lidm=None, slit=True):
    """An eye that looks sideways out of a head: returns (pupil empty, [(lid empty, up)])."""
    e = K.empty("aey", loc, par)
    e.rotation_euler.z = yaw
    k = r / .050
    e.scale = (k,) * 3
    K.prim("uv_sphere", "ae", K.pbr("w_ew", (.16, .09, .03), .2, coat=1.), e, scale=(.050, .044, .050), segments=36, ring_count=22)
    p = K.empty("apu", (0, 0, 0), e)
    K.prim("uv_sphere", "ae", K.pbr("w_ir%d" % int(iris[1] * 100), iris, .1, coat=1., emit=iris, es=.16), p, loc=(0, -.030, 0), scale=(.040, .020, .040), segments=30, ring_count=18)
    K.prim("uv_sphere", "ae", K.pbr("w_pu", (.004, .003, .002), .04, coat=1.), p, loc=(0, -.046, 0), scale=(.011 if slit else .021, .010, .030 if slit else .021), segments=20, ring_count=12)
    K.prim("uv_sphere", "ae", K.pbr("w_gl", (1, .95, .85), .1, emit=(1, .95, .8), es=1.4), p, loc=(.016, -.054, .017), radius=.0065, segments=12, ring_count=8)
    ld = []
    for up in (1, -1):
        q = K.empty("ali", (0, 0, 0), e)
        o = K.prim("uv_sphere", "al", lidm, q, scale=(.0590, .0575, .0590), segments=36, ring_count=24)
        K.keep(o, lambda c, up=up: c.z * up > -.02)
        ld.append((q, up))
    return p, ld


def lids(LD, lid, low=.35):
    for q, up in LD:
        q.rotation_euler.x = -(lerp(1.25, .02, lid) if up > 0 else lerp(-1.05, -.02, lid + low * (1 - lid)))


# ---------------------------------------------------------------- Velo
VL = [(0, -.86, .46), (0, -.76, .34), (0, -.66, .17), (0, -.44, .08), (0, -.24, .0), (0, .1, .0), (0, .5, .02), (0, 1.0, .05), (0, 1.5, .10)]


class Raptor:
    """Velo, 2.1 long, hip at .62. kind: "live" feathered, "bone" a skeleton, "film" the naked cinema monster of rubber, "ovi" a crested cousin with a beak.

    set(t, walk=metres or None, look=(yaw, pitch), jaw, lid, eye, tail=(yaw, pitch), arms=((shoulder, elbow, spread) right -x, left +x), legs=((hip, knee), (hip, knee)) or None, claw=(right, left), crouch, pitch, breathe)."""

    def __init__(self, loc=(0, 0, 0), rot=0., s=1., kind="live", par=None, coat=2400):
        E = self.E = K.empty("vel", loc, par)
        E.rotation_euler.z, E.scale = rot, (s,) * 3
        self.kind, bone = kind, kind == "bone"
        B = self.B = K.empty("vbd", (0, 0, .62), E)
        self.H, self.EY, self.LD = K.empty("vhd", (0, -.80, .44), B), [], []
        self.J = K.empty("vjw", (0, .0, .0), self.H)
        self.T = []
        if bone:
            m = BONE()
            J.beast("v34_skull", J.skin("w_sku", .62, .3, 60., 0., .05), self.H)
            j = J.beast("v34_jaw", m, self.J)
            j.scale = (.95, 1, .62)
            spine(B, [(0, -.80, .43), (0, -.74, .30), (0, -.65, .16), (0, -.50, .10)], 9, .024, .030, .02, .03)
            spine(B, [(0, -.50, .10), (0, -.25, .085), (0, .14, .075)], 15, .028, .028, .045, .05)
            spine(B, [(0, .14, .075), (0, .6, .05), (0, 1.44, .09)], 25, .024, .007, .03, .0)
            for q in (-1, 1):
                for i in range(11):
                    y, u = -.48 + .046 * i, math.sin(PI * (i + 1.5) / 13)
                    K.tube("rib", [(q * .02, y, .08), (q * (.05 + .07 * u), y + .012, .06), (q * (.06 + .075 * u), y + .035, -.03 * u), (q * (.03 + .05 * u), y + .05, -.05 - .10 * u)], .0072, m, B, [1.2, 1, .9, .6])
                K.tube("plv", [(q * .035, -.06, .10), (q * .055, .04, .12), (q * .045, .16, .09)], .022, m, B, [.6, 1.3, .6])
                K.tube("plv", [(q * .05, .04, .02), (q * .030, .10, -.10), (q * .012, .17, -.20)], .014, m, B, [1.3, .9, 1.1])
                K.tube("plv", [(q * .05, .05, .02), (q * .030, .15, -.05), (q * .02, .22, -.09)], .012, m, B, [1.3, .8, .8])
                K.tube("scp", [(q * .10, -.40, -.03), (q * .10, -.30, .05), (q * .075, -.16, .085)], .012, m, B, [1.4, .9, 1.2])
        else:
            sk = {"live": lambda: J.skin("w_vsk", .6, .3, 40., .05, .05), "film": lambda: J.skin("w_vfl", .22, .10, 30., .9, .0), "ovi": lambda: J.skin("w_vov", .6, .3, 40., .05, .05)}[kind]()
            self.sk = sk
            b, hd, jw = J.beast("v34_body", sk, B), J.beast("v34_head", sk, self.H), J.beast("v34_jaw", sk, self.J)
            self.parts = [b, hd, jw]
            if kind != "film":
                coat_(B, "v34_body", coat, VL, .085, .0135, None)
                coat_(self.H, "v34_head", 420, [(0, -.30, .0), (0, -.10, .05), (0, .06, .02)], .040, .0070, lambda p, N: p[:, 1] > -.165, 3)
                n = 11                                                       # the crest on the nape, the fan at the end of the tail
                quills(self.H, np.stack([.022 * np.sin(np.arange(n) * 2.1), np.linspace(-.10, .05, n), np.linspace(.080, .062, n)], 1), [(.25 * math.sin(i * 2.1), .75, .62) for i in range(n)],
                       [(0, -.62, .75)] * n, .085, .010, (.52, .13, .025), (.95, .50, .05))
                n = 17
                for q in (-1, 1):
                    y = np.linspace(.62, 1.44, n)
                    quills(B, np.stack([q * .012 + 0 * y, y, .035 + .06 * (y - .62)], 1), [(q * lerp(.62, .22, i / n), .80, .04) for i in range(n)], [(0, 0, 1)] * n, np.linspace(.13, .24, n), .020, (.50, .26, .06), (.02, .055, .055))
            else:
                for i, x in enumerate((-.03, .03)):
                    pass
            iv = K.pbr("w_iv", (.84, .72, .48), .3, coat=.5)
            if kind != "ovi":
                for q in (-1, 1):
                    for i in range(12):
                        y = -.120 - .0165 * i
                        w = float(np.interp(y, (-.31, -.2, -.1), (.016, .029, .044)))
                        z = float(np.interp(y, (-.31, -.2, -.1), (-.016, -.016, -.022)))
                        h_ = .022 + .008 * math.sin(i * 1.9)
                        K.prim("cone", "vt", iv, self.H, loc=(q * w, y, z - h_ / 2 + .004), rot=(PI + .2, 0, 0), radius1=.0052, radius2=.0004, depth=h_, vertices=10)
                        if i < 10:
                            K.prim("cone", "vt", iv, self.J, loc=(q * w * .78, y, -.021), rot=(-.12, 0, 0), radius1=.0042, radius2=.0004, depth=h_ * .8, vertices=10)
            else:
                K.tube("obk", [(0, -.22, .02), (0, -.30, -.005), (0, -.325, -.045)], .030, K.pbr("w_obk", (.60, .30, .05), .3, coat=.6), self.H, [1.2, .9, .3])
                cr = K.pbr("w_ocr", (.03, .30, .17), .35, coat=.5, bump=.3, bscale=30)
                K.tube("ocr", [(0, -.24, .03), (0, -.20, .10), (0, -.12, .135), (0, -.04, .10)], .022, cr, self.H, [.5, 1.2, 1.3, .6])
            lm = K.pbr("w_vld" + kind, {"live": (.02, .10, .085), "film": (.10, .13, .03), "ovi": (.10, .16, .05)}[kind], .6, bump=.4, bscale=60)
            for q in (-1, 1):
                p, ld = eye_(self.H, (q * .049, -.112, .045), .026, q * 1.12, (.95, .52, .03), lm)
                self.EY.append(p)
                self.LD += ld
        m = BONE() if bone else None
        clw = CLAW(1 if bone else 0)
        self.AR, self.LG, self.CW = [], [], []
        for q in (-1, 1):                                                    # arms
            S_ = K.empty("vsh", (q * .105, -.41, -.055), B)
            e = K.empty("vel_", (0, .085, -.115), S_)
            w = K.empty("vwr", (0, -.140, -.020), e)
            if bone:
                bn(S_, (0, 0, 0), (0, .085, -.115), .0105, m)
                bn(e, (-.010, 0, 0), (-.007, -.140, -.020), .0068, m)
                bn(e, (.010, 0, 0), (.007, -.140, -.020), .0058, m)
            else:
                am = K.pbr("w_arm" + kind, {"live": (.42, .16, .035), "film": (.17, .20, .055), "ovi": (.10, .20, .07)}[kind], .7, bump=.4, bscale=40)
                K.tube("vam", [(0, -.01, .02), (0, .045, -.06), (0, .085, -.115)], .034, am, S_, [1.2, 1, .75])
                K.tube("vam", [(0, 0, 0), (0, -.07, -.010), (0, -.145, -.020)], .023, am, e, [1.1, 1, .7])
                if kind != "film":
                    n = 13
                    y = np.linspace(.0, -.19, n)
                    quills(e, np.stack([q * .012 + 0 * y, y, -.008 + .10 * y], 1), [(q * .42, lerp(.92, .20, i / n), lerp(-.18, -.42, i / n)) for i in range(n)], [(q * .55, -.1, .8)] * n, np.linspace(.16, .27, n), .021, (.52, .20, .035), (.02, .055, .055))
            for j, (x, l) in enumerate(((-.014, .062), (.002, .092), (.016, .080))):
                t0, t1 = (x * .5, -.01, 0), (x * 1.6, -l, -.012)
                (bn(w, t0, t1, .0044, m) if bone else K.tube("vfg", [t0, t1], .0088, K.pbr("w_scl", (.42, .24, .09), .5, bump=.4, bscale=90), w, [1.1, .8]))
                K.tube("vcl", [t1, (x * 1.8, -l - .020, -.012), (x * 1.8, -l - .032, -.032)], .0070, clw, w, [1.2, .8, .1])
            self.AR.append((S_, e, w, q))
        for q in (-1, 1):                                                    # legs
            h = K.empty("vhp", (q * .078, .04, .005), B)
            k = K.empty("vkn", (0, -.12, -.25), h)
            if bone:
                bn(h, (0, 0, 0), (0, -.12, -.25), .0165, m)
                bn(k, (0, 0, 0), (0, .20, -.17), .0125, m)
                bn(k, (0, .20, -.17), (0, .08, -.345), .0105, m)
                for x in (.026, -.012):
                    bn(k, (-q * x * -.5, .08, -.345), (q * x * 1.5, -.115, -.366), .0062, m)
                bn(k, (-q * .020, .075, -.335), (-q * .046, -.010, -.275), .0075, m)
            else:
                for nm, e in (("v34_thigh", h), ("v34_shin", k)):
                    o = J.beast(nm, sk, e)
                    if q < 0:
                        o.scale.x = -1
                    self.parts.append(o)
                if kind != "film":
                    coat_(h, "v34_thigh", 420, [(0, -.12, .10), (0, -.05, -.05), (0, .02, -.33)], .070, .0125, None, 5)
            c = K.empty("vck", (-q * .046, -.010, -.275), k)
            a = np.linspace(0, 2.0, 9)
            K.tube("sik", [(0, -.052 * math.sin(b), .010 + .046 * (1 - math.cos(b)) * -1 + .012) for b in a], .0125, clw, c, [1.25, 1.2, 1.1, 1.0, .85, .7, .5, .28, .04])
            for x in (.039, -.018):
                K.tube("vtc", [(q * x, -.115, -.364), (q * x, -.150, -.358), (q * x, -.168, -.371)], .0078, clw, k, [1.2, .8, .1])
            self.LG.append((h, k, q))
            self.CW.append(c)
        if kind == "ovi":
            hue(self, ((.55, 1.3, .9), (.10, .22, .12)))

    def set(self, t, walk=None, look=(0, 0), jaw=0., lid=.15, eye=(0, 0), tail=(0, 0), arms=((0, 0, 0), (0, 0, 0)), legs=None, claw=(0, 0), crouch=0., pitch=0., breathe=1., wrist=(0, 0)):
        br = math.sin(t * 2.1) * breathe
        if walk is not None:
            legs = []
            for q in (0, .5):
                a = (walk / .95 + q) % 1
                sw = lerp(-1, 1, a / .5) if a < .5 else lerp(1, -1, ease((a - .5) / .5))
                up = math.sin(PI * (a - .5) / .5) if a > .5 else 0
                legs.append((.52 * sw - .30 * up, .05 + .75 * up))
            self.B.location.z = .62 - .018 * math.cos(4 * PI * walk / .95) - crouch
            self.B.rotation_euler = (pitch, .03 * math.sin(2 * PI * walk / .95), .03 * math.sin(2 * PI * walk / .95))
        else:
            self.B.location.z = .62 + .004 * br - crouch
            self.B.rotation_euler = (pitch, 0, 0)
            if legs is None:                                                 # knees bend when it crouches
                c = math.acos(max(-1, min(1, 1 - crouch * 1.9)))
                legs = ((-pitch - c * .55, c * 1.05), (-pitch - c * .55, c * 1.05))
        for (h, k, q), (a, b) in zip(self.LG, legs):
            h.rotation_euler, k.rotation_euler = (a, 0, 0), (b, 0, 0)
        for c, a in zip(self.CW, claw):
            c.rotation_euler = (a, 0, 0)
        for (s, e, w, q), (a, b, c), v in zip(self.AR, arms, (wrist, wrist) if isinstance(wrist[0], (int, float)) else wrist):
            s.rotation_euler = (a + .02 * br, -q * c, 0)
            e.rotation_euler = (b, 0, 0)
            w.rotation_euler = (v[0], 0, -q * v[1])
        self.H.rotation_euler = (look[1] - pitch * .8 + .02 * br, .25 * look[0] * 0, look[0])
        self.J.rotation_euler.x = jaw
        for p in self.EY:
            p.rotation_euler = (eye[1] * .5, 0, eye[0] * .6)
        lids(self.LD, lid)


def hue(R, k):
    """Another coat for the same sculpt: multiplies the painted colours, adds a tone."""
    todo = [R.E]
    while todo:
        o = todo.pop()
        todo += list(o.children)
        if o.type == "MESH" and "c" in o.data.color_attributes:
            a = o.data.color_attributes["c"]
            c = np.zeros(len(a.data) * 4, np.float32)
            a.data.foreach_get("color", c)
            c = c.reshape(-1, 4)
            g = c[:, :3].mean(1, keepdims=True)
            c[:, :3] = np.clip((c[:, :3] * .35 + g * .65) * k[0] + np.array(k[1]) * g, 0, 1)
            a.data.foreach_set("color", c.ravel())


# ---------------------------------------------------------------- Proto
class Proto:
    """Proto, 2.2 long, .95 high at the frill. kind "live" or "bone". set(t, walk, look=(yaw, pitch), jaw, lid, eye, crouch, pitch, roll, chew, tail, legs=(4 angles) or None)."""

    def __init__(self, loc=(0, 0, 0), rot=0., s=1., kind="live", par=None):
        E = self.E = K.empty("pro", loc, par)
        E.rotation_euler.z, E.scale = rot, (s,) * 3
        bone = kind == "bone"
        B = self.B = K.empty("pbd", (0, 0, 0), E)
        h = self.H = K.empty("phd", (0, -.64, .74), B)
        self.J, self.EY, self.LD, self.LG = K.empty("pjw", (0, -.01, -.02), h), [], [], []
        if bone:
            m, sk = BONE(), J.skin("w_sku", .62, .3, 60., 0., .05)
            J.beast("p34_skull", sk, h)
            J.beast("p34_jaw", m, self.J).scale = (.95, 1, .9)
            spine(B, [(0, -.62, .74), (0, -.45, .74), (0, 0, .80), (0, .45, .76)], 21, .038, .038, .04, .06)
            spine(B, [(0, .45, .76), (0, .95, .62), (0, 1.55, .40)], 24, .034, .009, .10, .02)
            for q in (-1, 1):
                for i in range(13):
                    y, u = -.40 + .062 * i, math.sin(PI * (i + 2.2) / 16)
                    K.tube("rib", [(q * .03, y, .78), (q * (.10 + .12 * u), y + .01, .74), (q * (.12 + .15 * u), y + .03, .60), (q * (.08 + .13 * u), y + .04, .60 - .24 * u)], .0115, m, B, [1.2, 1, .9, .6])
                K.tube("plv", [(q * .06, .26, .80), (q * .12, .44, .82), (q * .08, .64, .74)], .034, m, B, [.6, 1.4, .6])
                K.tube("plv", [(q * .12, .45, .70), (q * .10, .56, .56), (q * .05, .74, .46)], .022, m, B, [1.3, .8, .9])
                K.tube("scp", [(q * .19, -.32, .48), (q * .20, -.24, .66), (q * .12, -.08, .82)], .026, m, B, [1.4, .9, 1.3])
        else:
            sk = J.skin("w_psk", .62, .55, 24., .08, .05)
            J.beast("p34_body", sk, B), J.beast("p34_head", sk, h), J.beast("p34_jaw", sk, self.J)
            lm = K.pbr("w_pld", (.14, .15, .05), .7, bump=.5, bscale=60)
            for q in (-1, 1):
                p, ld = eye_(h, (q * .128, -.215, .052), .044, q * 1.02, (.55, .27, .05), lm, False)
                self.EY.append(p)
                self.LD += ld
        for nm, y, z, x, ph in (("p34_fore", -.30, .50, .185, 0.), ("p34_hind", .44, .54, .175, .5)):
            for q in (-1, 1):
                e = K.empty("plg", (q * x, y, z), B)
                if bone:
                    f = -.02 if y < 0 else .03
                    g = (0, .06, -.25) if y < 0 else (0, -.08, -.24)
                    bn(e, (0, 0, 0), g, .024, m)
                    bn(e, g, (0, f, -z + .07), .018, m)
                    for a in (-.6, 0, .6):
                        bn(e, (.03 * math.sin(a), f, -z + .06), (.09 * math.sin(a), f - .11 * math.cos(a), -z + .015), .010, m)
                else:
                    o = J.beast(nm, sk, e)
                    if q < 0:
                        o.scale.x = -1
                self.LG.append((e, ph + (0 if q < 0 else .5), q, z))

    def set(self, t, walk=None, look=(0, 0), jaw=0., lid=.22, eye=(0, 0), crouch=0., pitch=0., roll=0., chew=0., legs=None, breathe=1.):
        br = math.sin(t * 1.5) * breathe
        for i, (e, ph, q, z) in enumerate(self.LG):
            if walk is not None:
                a = (walk / .75 + ph) % 1
                sw = lerp(-1, 1, a / .6) if a < .6 else lerp(1, -1, ease((a - .6) / .4))
                up = math.sin(PI * (a - .6) / .4) if a > .6 else 0
                e.rotation_euler, e.location.z = (.42 * sw - .25 * up, 0, 0), z + .05 * up
            else:
                r = (legs[i] if legs else 0.) - pitch
                e.rotation_euler, e.location.z = (r, q * crouch * -1.1, 0), z + crouch * .72
        s = math.sin(2 * PI * walk / .75) if walk is not None else 0
        self.B.rotation_euler = (pitch, roll + .025 * s, .02 * s)
        self.B.location.z = .005 * br - crouch + (.012 * math.cos(4 * PI * walk / .75) if walk is not None else 0)
        self.H.rotation_euler = (look[1] - pitch * .7 + .02 * br, 0, look[0])
        self.J.rotation_euler.x = jaw + chew * (.07 + .07 * math.sin(t * 8))
        for p in self.EY:
            p.rotation_euler = (eye[1] * .5, 0, eye[0] * .6)
        lids(self.LD, lid)


# ---------------------------------------------------------------- the dunes
def SANDM(k=0):
    """0 honey, 1 pale moonlit, 2 red sandstone."""
    a, b = (((.66, .36, .105), (.82, .52, .20)), ((.46, .33, .17), (.58, .44, .24)), ((.52, .19, .055), (.66, .30, .10)))[k]
    return K.pbr("w_snd%d" % k, a, .95, bump=.55, bscale=34, col2=b, cscale=1.4)


def dunes(look="eve34", k=1., seed=1, m=0, flat=4.5, amp=1.7, size=(90, 90), y0=34, n=260, c=(0, 1.5), rip=.012):
    """Dunes with wind ripples, level round c. Returns h(x, y)."""
    P.air(look, k)

    def h(x, y):
        r = math.hypot(x - c[0], (y - c[1]) * .9)
        f = ease(max(0, min(1, (r - flat) / 9)))
        b = K.fbm(x * .075 + seed, y * .055, seed, 3)
        d = abs(K.fbm(x * .06 + 7 + seed, y * .085 + 3, seed + 5, 2))
        rp = rip * math.sin(9 * y + 2.2 * x + 3 * K.fbm(x * .4, y * .4, seed, 3))
        return f * amp * (1.3 * (1 - d * 2.0) + 1.1 * b + .012 * max(0, y - 8)) + rp + .03 * K.fbm(x * .5, y * .5, seed, 3)

    xs, ys = np.linspace(-size[0] / 2, size[0] / 2, n), np.concatenate([np.linspace(-6, 9, n // 2), np.linspace(9.2, y0 + size[1] / 2, n - n // 2)])
    xs = np.sign(xs) * (np.abs(xs) / (size[0] / 2)) ** 1.7 * size[0] / 2
    K.mesh("dun", [(x, y, h(x, y)) for y in ys for x in xs], OK.grid(n, len(ys)), SANDM(m))
    return h


def grains(n=300, seed=1, col=(1, .70, .30), es=1.0):
    """Blown sand: set(t, wind, k): low streams of grains that run along the ground."""
    D = W.Dots(n, col, es, "grn%d" % seed)
    r = np.random.default_rng(seed).random((n, 4))

    def f(t, k=1., sp=3., box_=((-5, 5), (.5, 9), (.02, 1.2))):
        (x0, x1), (y0, y1), (z0, z1) = box_
        x = x0 + ((r[:, 0] + t * sp * (.6 + .8 * r[:, 3]) / (x1 - x0)) % 1) * (x1 - x0)
        z = z0 + (z1 - z0) * r[:, 2] ** 3 + .05 * np.sin(5 * t + 9 * r[:, 3])
        D.set(np.stack([x, y0 + (y1 - y0) * r[:, 1], z], -1), k * (.004 + .008 * r[:, 3]))
    return f


def key(k=1., tgt=(0, 1.6, .9)):
    K.light("AREA", (-2.4, -1.8, 2.8), 90 * k, (1, .84, .58), 1., tgt).visible_glossy = False
    K.light("AREA", (2.8, .6, 1.8), 34 * k, (.45, 1, .78), 1., tgt).visible_glossy = False


# ---------------------------------------------------------------- the pose of the find
def locked(R, Q, t=0., k=1., wig=0.):
    """The pose of the find: Velo on its back under the head of Proto, one arm in the beak, the sickle claw at the throat. Q = Proto at the place (its E), R = Velo. k 0..1: how firmly the beak is shut."""
    x, y, z = Q.E.location
    s = Q.E.scale.x
    a = Q.E.rotation_euler.z
    w = wig * math.sin(9 * t)
    Q.set(t, crouch=.09, look=(.10 + .03 * w, .16 + .05 * w), jaw=lerp(.45, .17, k), pitch=.06, breathe=0 if not wig else 1)
    off = Vector((-.10, -.66, .17))
    R.E.location = Vector((x, y, z)) + Matrix.Rotation(a, 3, "Z") @ (off * s)
    R.E.rotation_euler = (0, PI - .42, a)
    R.set(t, look=(.25, -.45 + .06 * w), jaw=.38, arms=((-.95, -.55, .10), (-1.25, .15, .35)), legs=((-1.25 + .05 * w, 1.5), (-.95 - .06 * w, .85)), claw=(-.5, -.7), pitch=0, breathe=0 if not wig else 1)
    R.B.location.z = 0


# ---------------------------------------------------------------- the office: a round tent
def ORANGE():
    return K.pbr("w_org", (.62, .185, .020), .5, bump=.2, bscale=30, coat=.3)


def FELTW():
    return K.pbr("w_fw", (.72, .60, .40), .95, bump=.6, bscale=50, col2=(.62, .49, .30), cscale=5)


def tent(loc=(0, 0, 0), s=1., rot=0., lit=True):
    """The round felt tent from outside, 4.6 wide, 2.5 high; orange door on -y (hinge empty returned), a crown with smoke, rust and emerald bands. Returns (E, hinge)."""
    E = K.empty("ger", loc)
    E.scale, E.rotation_euler.z = (s,) * 3, rot
    V.lathe("ger", [(2.30, 0), (2.32, .1), (2.30, 1.45), (2.36, 1.52), (1.5, 2.10), (.55, 2.45), (.45, 2.47)], FELTW(), E, n=140)
    for z, h_, m in ((.52, .07, ORANGE()), (1.16, .07, K.pbr("w_grn", (.018, .17, .095), .7, bump=.3, bscale=50))):
        V.lathe("gbd", [(2.325, z - h_ / 2), (2.34, z), (2.325, z + h_ / 2)], m, E, n=140)
    for i in range(18):
        a = 2 * PI * i / 18
        K.tube("grp", [(2.35 * math.cos(a), 2.35 * math.sin(a), 1.50), (1.52 * math.cos(a), 1.52 * math.sin(a), 2.12), (.52 * math.cos(a), .52 * math.sin(a), 2.48)], .010, L.O.WOOD(2), E)
    ring(ORANGE(), E, (0, 0, 2.48), .47, .040)
    for i in range(4):
        a = PI / 4 * i
        K.tube("gcr", [(.46 * math.cos(a), .46 * math.sin(a), 2.48), (0, 0, 2.60), (-.46 * math.cos(a), -.46 * math.sin(a), 2.48)], .018, ORANGE(), E)
    box(mat("w_dk", (.030, .016, .008), .9), E, (0, -2.30, .80), (.92, .08, 1.52))
    if lit:
        box(glow("w_dl", (1, .56, .16), 1.6), E, (0, -2.345, .80), (.84, .005, 1.44), bevel=0)
    for q in (-1, 1):
        box(ORANGE(), E, (q * .49, -2.36, .82), (.09, .12, 1.64))
    box(ORANGE(), E, (0, -2.36, 1.60), (1.10, .13, .10))
    hg = K.empty("ghg", (-.44, -2.37, 0), E)
    box(ORANGE(), hg, (.44, 0, .80), (.86, .05, 1.48))
    G_ = K.pbr("w_grn", (.018, .17, .095), .7, bump=.3, bscale=50)
    for z in (.45, 1.15):
        box(G_, hg, (.44, -.030, z), (.62, .02, .50))
        ring(GOLD(), hg, (.44, -.045, z), .15, .012, (PI / 2, 0, 0))
        ring(GOLD(), hg, (.44, -.045, z), .07, .010, (PI / 2, 0, 0))
    ball(GOLD(), hg, (.80, -.05, .82), .030)
    return E, hg


def rug(loc=(0, 0, .004), r=1.7, seed=1):
    """A round felt rug: rings of emerald, honey and rust with a wave of horns."""
    n, k = 260, 130
    a, q = np.meshgrid(np.linspace(0, 2 * PI, n), np.linspace(0, 1, k))
    v = np.stack([r * q * np.cos(a), r * q * np.sin(a), .012 + .006 * np.sin(24 * q)], -1).reshape(-1, 3)
    o = K.mesh("rug", v, OK.grid(n, k), J.skin("w_rug", .95, .5, 60., 0., 0.), None, loc=loc)
    C_ = np.array(((.36, .080, .015), (.62, .34, .070), (.018, .17, .105), (.72, .58, .36)))
    w = q + .035 * np.sin(12 * a) * (np.abs(q - .62) < .14)
    i = np.select([w < .16, w < .20, w < .46, w < .50, w < .74, w < .78, w < .94], [1, 3, 0, 1, 2, 3, 0], 1)
    c = C_[i.ravel()]
    o.data.color_attributes.new("c", "FLOAT_COLOR", "POINT").data.foreach_set("color", np.c_[c, np.ones(len(c))].astype(np.float32).ravel())
    return o


def inside(k=1., stove=True, look="nit34", door=False):
    """Inside the tent, seen from the door: a lattice wall (radius 2.7 round (0, 1.2)), orange poles that meet in the crown, painted chests, a small iron stove, the rug. Returns dict(st=stove glow light)."""
    P.air(look, .35)
    d = {}
    c, r = (0, 1.2), 2.75
    a = np.linspace(-.24 * PI, 1.24 * PI, 150)
    v = [(c[0] + r * math.cos(b), c[1] + r * math.sin(b), z) for z in (0, 1.0, 2.0) for b in a]
    K.mesh("wal", v, OK.grid(150, 3), K.pbr("w_wal", (.52, .33, .13), .95, bump=.6, bscale=40, col2=(.42, .25, .085), cscale=3))
    v = [(c[0] + lerp(r, .55, u) * math.cos(b), c[1] + lerp(r, .55, u) * math.sin(b), lerp(2.0, 3.35, u ** .9)) for u in np.linspace(0, 1, 9) for b in a]
    K.mesh("rof", v, OK.grid(150, 9), K.pbr("w_rof", (.50, .33, .14), .95, bump=.6, bscale=40, col2=(.42, .26, .10), cscale=3))
    n = 46
    for s in (-1, 1):                                                        # the lattice
        for i in range(n):
            b = lerp(-.23 * PI, 1.23 * PI, i / (n - 1))
            K.tube("lat", [(c[0] + (r - .04) * math.cos(b + s * .21 * (u - .5)), c[1] + (r - .04) * math.sin(b + s * .21 * (u - .5)), .08 + 1.86 * u) for u in (0, .25, .5, .75, 1)], .014, O.WOOD(2), None)
    for i in range(24):
        b = lerp(-.23 * PI, 1.23 * PI, i / 23)
        K.tube("pol", [(c[0] + (r - .03) * math.cos(b), c[1] + (r - .03) * math.sin(b), 1.97), (c[0] + .56 * math.cos(b), c[1] + .56 * math.sin(b), 3.30)], .026, ORANGE(), None, [1, .8])
    ring(ORANGE(), None, (c[0], c[1], 3.32), .55, .05)
    K.terrain("flr", K.pbr("w_flr", (.30, .165, .060), .9, bump=.5, bscale=30), (12, 12), 40, lambda x, y: -.01)
    rug((0, 1.45, .0), 1.75)
    for x, y, rz, m in ((-1.75, 2.75, .55, ORANGE()), (1.75, 2.75, -.55, K.pbr("w_grn", (.018, .17, .095), .7, bump=.3, bscale=50))):       # chests
        e = K.empty("cht", (x, y, 0))
        e.rotation_euler.z = rz
        box(m, e, (0, 0, .30), (.95, .42, .56))
        box(GOLD(), e, (0, 0, .59), (.99, .46, .025))
        for q in (-.24, .24):
            ring(GOLD(), e, (q, -.215, .31), .13, .010, (PI / 2, 0, 0))
            ball(GOLD(), e, (q, -.215, .31), .022)
    for x, z, w, h_, m in ((-.95, 1.35, .62, .80, 0), (.95, 1.35, .62, .80, 1)):                # felt hangings
        e = K.empty("hng", (x, 3.72 - .16 * abs(x), z))
        e.rotation_euler.z = -.38 * x
        box((K.pbr("w_hg0", (.018, .16, .105), .95, bump=.6, bscale=50), K.pbr("w_hg1", (.40, .090, .015), .95, bump=.6, bscale=50))[m], e, (0, 0, 0), (w, .02, h_), bevel=.004)
        ring(SAFF(), e, (0, -.015, 0), .17, .016, (PI / 2, 0, 0))
        ring(SAFF(), e, (0, -.015, 0), .09, .012, (PI / 2, 0, 0))
    if stove:
        e = K.empty("stv", (-2.0, 1.55, 0))
        V.lathe("stv", [(.24, .10), (.27, .14), (.27, .52), (.24, .56), (0, .57)], IRON(), e, n=60)
        for i in range(3):
            b = 2.1 * i
            cyl(IRON(), e, (.2 * math.cos(b), .2 * math.sin(b), .06), .02, .12)
        cyl(IRON(), e, (0, .10, 1.85), .055, 2.6)
        box(glow("w_stv", (1, .36, .05), 5.), e, (.10, -.245, .32), (.16, .02, .13))
        d["st"] = K.light("POINT", (-1.75, 1.15, .45), 30 * k, (1, .42, .10), .08)
        d["st"].visible_glossy = False
        d["pot"] = kettle(e, (0, 0, .575), .9)
    lan = K.empty("lan", (0, 1.9, 2.55))                                    # the lamp in the middle
    K.tube("lan", [(0, 0, 0), (0, 0, .75)], .006, IRON(), lan)
    V.lathe("lan", [(.05, .0), (.17, -.03), (.20, -.07), (.17, -.075)], GOLD(), lan)
    ball(glow("w_lan", (1, .66, .24), 3.2), lan, (0, 0, -.11), .075)
    d["lan"] = lan
    q = K.light("POINT", (0, 1.7, 2.35), 85 * k, (1, .70, .32), .12)
    q.visible_glossy = False
    K.light("AREA", (-1.7, -1.6, 2.1), 95 * k, (1, .82, .56), 1.2, (0, 1.6, .8)).visible_glossy = False
    K.light("AREA", (2.0, -.8, 1.8), 40 * k, (.45, 1, .74), 1.2, (0, 1.6, .8)).visible_glossy = False
    return d


def kettle(par=None, loc=(0, 0, 0), s=1.):
    """A copper tea kettle, spout to -x."""
    E = K.empty("ktl", loc, par)
    E.scale = (s,) * 3
    c = H.COPPER()
    V.lathe("ktl", [(0, 0), (.13, 0), (.155, .03), (.16, .09), (.12, .165), (.07, .19), (.07, .20), (.075, .205), (.03, .225), (0, .23)], c, E, n=70)
    ball(GOLD(), E, (0, 0, .245), .018)
    K.tube("ktl", [(-.12, 0, .07), (-.20, 0, .11), (-.235, 0, .19), (-.265, 0, .20)], .022, c, E, [1.3, 1, .7, .6])
    K.tube("ktl", [(-.10, 0, .17), (-.09, 0, .29), (0, 0, .33), (.09, 0, .29), (.10, 0, .17)], .011, O.WOOD(1), E)
    return E


def bowl(par=None, loc=(0, 0, 0), s=1., tea=True):
    """A small tea bowl without a handle."""
    E = K.empty("tbw", loc, par)
    E.scale = (s,) * 3
    V.lathe("tbw", [(0, 0), (.030, 0), (.034, .010), (.062, .040), (.074, .072), (.069, .072), (.055, .040), (.02, .014), (0, .012)], mat("w_bwl", (.018, .16, .115), .2, coat=1.), E, n=60)
    if tea:
        cyl(mat("w_tea", (.32, .13, .025), .08, coat=1.), E, (0, 0, .058), .066, .003, n=50)
    return E


def file_(par=None, loc=(0, 0, 0), s=1., fat=.05, png=None):
    """The file: a rust folder with loose sheets, a string; flat on z = 0. Cover = empty "fcv" (hinge on the left)."""
    E = K.empty("fil", loc, par)
    E.scale = (s,) * 3
    m = K.pbr("w_fil", (.42, .105, .018), .8, bump=.3, bscale=50)
    box(m, E, (0, 0, .005), (.34, .46, .010), bevel=.003)
    q = random.Random(3)
    for i in range(6):
        box(CREAM(), E, (q.uniform(-.012, .012), q.uniform(-.012, .012), .012 + fat * i / 6), (.31, .43, fat / 7), (0, 0, q.uniform(-.05, .05)), bevel=0)
    c = K.empty("fcv", (-.17, 0, fat + .016), E)
    box(m, c, (.17, 0, 0), (.34, .46, .008), bevel=.003)
    if png:
        OK.sign(png, .24, .12, c, (.17, .07, .010), CREAM(), (-PI / 2, 0, 0)).scale = (1, .25, 1)
    return E


# ---------------------------------------------------------------- things that are weighed, pricked, popped
class Plank:
    """The scale of the office: a plank on a drum. set(a): a > 0 = the right end goes down. Ends l from the middle; top(x) gives the height."""

    def __init__(self, loc=(0, 0, 0), l=1.6, h=.42):
        E = self.E = K.empty("plk", loc)
        self.l, self.h = l, h
        cyl(H.COPPER(), E, (0, 0, h * .46), h * .46, .62, (PI / 2, 0, 0), n=90)
        for y in (-.32, .32):
            ring(GOLD(), E, (0, y, h * .46), h * .34, .014, (PI / 2, 0, 0))
        B = self.B = K.empty("plb", (0, 0, h), E)
        box(O.WOOD(0), B, (0, 0, 0), (2 * l, .62, .055))
        for q in (-1, 1):
            box(ORANGE(), B, (q * (l - .06), 0, .004), (.10, .64, .064))

    def set(self, a):
        self.a = a
        self.B.rotation_euler.y = a

    def top(self, x):
        return self.h + .03 - x * math.sin(self.a)


class Film:
    """The cinema monster: Velo of rubber, four times too big, with a valve and a plug. set(t, air 1..0, ...): it loses its air."""

    def __init__(self, loc=(0, 0, 0), rot=0., s=2.6):
        self.R = Raptor(loc, rot, s, "film")
        hue(self.R, ((.30, .42, .10), (.10, .20, .015)))
        self.s, self.P0 = s, []
        for o in self.R.parts:
            v = np.zeros(len(o.data.vertices) * 3, np.float32)
            o.data.vertices.foreach_get("co", v)
            n = np.zeros(len(o.data.vertices) * 3, np.float32)
            o.data.vertex_normals.foreach_get("vector", n)
            self.P0.append((o, v.reshape(-1, 3), n.reshape(-1, 3)))
        e = self.V = K.empty("vlv", (.115, .10, .02), self.R.B)
        cyl(GOLD(), e, (.02, 0, 0), .020, .06, (0, PI / 2, 0))
        cyl(ORANGE(), e, (.055, 0, 0), .028, .02, (0, PI / 2, 0))

    def set(self, t, air=1., **k):
        f = 1 - air
        for o, v, n in self.P0:
            w = np.sin(v[:, 1] * 40 + 9 * t)[:, None] * np.cos(v[:, 2] * 50)[:, None]
            A.put(o, v - n * (.040 * f * (1 + .55 * w)))
        self.R.set(t, **k)
        self.R.B.scale = (1, 1, 1 - .45 * f)


def sickle(par=None, s=1., k=0):
    """The famous claw, big: 1 long from the root (origin) along -y, bent down to the point."""
    E = K.empty("skl", (0, 0, 0), par)
    E.scale = (s,) * 3
    a = np.linspace(0, 1.75, 16)
    K.tube("skl", [(0, -.62 * math.sin(b) * 1.1, -.62 * (1 - math.cos(b))) for b in a], .150, CLAW(k), E, [1.25, 1.2, 1.12, 1.05, .98, .9, .82, .74, .65, .56, .46, .36, .26, .17, .08, .02])
    for q in (-1, 1):
        K.tube("skg", [(q * (.150 * u_), -.62 * math.sin(b) * 1.1, -.62 * (1 - math.cos(b))) for b, u_ in zip(a[2:12], np.linspace(1.08, .40, 10))], .018, CLAW(1 - k), E, [.5, 1, 1, .4])
    return E


class Robleg:
    """A leg of steel and brass with the sickle claw, on a frame: set(k): 0 raised .. 1 the claw is in the melon. The melon top is at (0, -.55, .62)."""

    def __init__(self, loc=(0, 0, 0), s=1.):
        E = self.E = K.empty("rlg", loc)
        E.scale = (s,) * 3
        S_ = U.STEEL()
        for q in (-1, 1):
            K.tube("rfr", [(q * .42, .30, 0), (q * .36, .30, 1.95), (0, .30, 2.02)], .035, ORANGE(), E)
        box(O.WOOD(0), E, (0, .05, .02), (1.25, 1.3, .05))
        h = self.h = K.empty("rh", (0, .25, 1.70), E)
        cyl(GOLD(), h, (0, 0, 0), .13, .16, (0, PI / 2, 0))
        K.tube("rl", [(0, 0, 0), (0, -.20, -.52)], .055, S_, h, [1.2, 1])
        k = self.k = K.empty("rk", (0, -.20, -.52), h)
        cyl(GOLD(), k, (0, 0, 0), .09, .13, (0, PI / 2, 0))
        K.tube("rl", [(0, 0, 0), (0, .16, -.42)], .042, S_, k)
        K.tube("rp", [(.05, -.06, .05), (.05, .14, -.34)], .016, GOLD(), k)
        f = self.f = K.empty("rf", (0, .16, -.42), k)
        cyl(GOLD(), f, (0, 0, 0), .07, .11, (0, PI / 2, 0))
        for x in (-.035, .055):
            K.tube("rt", [(x, 0, 0), (x * 1.6, -.20, -.10), (x * 1.8, -.33, -.10)], .026, S_, f, [1.2, 1, .7])
        c = self.c = K.empty("rc", (-.075, -.10, -.02), f)
        sickle(c, .27)

    def set(self, k, t=0.):
        self.h.rotation_euler.x = lerp(-.75, -.32, k)
        self.k.rotation_euler.x = lerp(.95, .15, k)
        self.f.rotation_euler.x = lerp(-.1, .25, k)
        self.c.rotation_euler.x = lerp(-.9, .15, k)


def melon(par=None, loc=(0, 0, 0), r=.30, holes=()):
    """A green melon with dark stripes; holes = small wounds [(x, y, z) on the unit ball]."""
    E = K.empty("mln", loc, par)
    n, k = 96, 60
    a, b = np.meshgrid(np.linspace(0, 2 * PI, n), np.linspace(0, PI, k))
    v = np.stack([r * 1.12 * np.cos(b), r * np.sin(b) * np.cos(a), r * np.sin(b) * np.sin(a)], -1).reshape(-1, 3)
    o = K.mesh("mln", v, OK.grid(n, k), J.skin("w_mln", .3, .1, 30., .5, .05), E)
    w = .5 + .5 * np.sin(9 * a + .8 * np.sin(7 * b) + .5 * np.sin(17 * b))
    s = np.clip((w - .55) / .12, 0, 1)[..., None]
    c = ((1 - s) * np.array((.13, .30, .055)) + s * np.array((.014, .085, .025))).reshape(-1, 3)
    o.data.color_attributes.new("c", "FLOAT_COLOR", "POINT").data.foreach_set("color", np.c_[c, np.ones(len(c))].astype(np.float32).ravel())
    H_ = []
    for x, y, z in holes:
        q = ball(mat("w_hol", (.10, .012, .006), .4), E, (x * r * 1.12, y * r, z * r), (.026, .026, .012))
        q.rotation_euler = (math.atan2(-y, z) if z else 0, 0, 0)
        H_.append(q)
    return E, H_


def medal(par=None, s=1.):
    """A gold medal on a rust ribbon; origin = the top of the ribbon, hangs along -z, .30 long."""
    E = K.empty("mdl", (0, 0, 0), par)
    E.scale = (s,) * 3
    m = K.pbr("w_rib", (.42, .10, .015), .6, bump=.2, bscale=80)
    K.tube("mdl", [(-.10, 0, 0), (0, -.01, -.20)], .016, m, E)
    K.tube("mdl", [(.10, 0, 0), (0, -.01, -.20)], .016, m, E)
    cyl(GOLD(), E, (0, -.015, -.265), .072, .016, (PI / 2, 0, 0))
    ring(GOLD(), E, (0, -.026, -.265), .058, .006, (PI / 2, 0, 0))
    K.tube("mdc", [(.028, -.030, -.232), (-.012, -.030, -.250), (-.026, -.030, -.300)], .011, GOLD(), E, [1.2, 1, .1])
    return E


def board(loc=(0, 0, 0), s=1., rot=0.):
    """The score board: two hooks with number leaves, a picture of a claw on the left, of a beak on the right. set(l, r) turns the leaves (0, 1, 2; between = in flight)."""
    E = K.empty("scb", loc)
    E.scale, E.rotation_euler.z = (s,) * 3, rot
    g = K.pbr("w_grn", (.018, .17, .095), .7, bump=.3, bscale=50)
    box(O.WOOD(1), E, (0, .03, 1.35), (1.9, .06, 1.12))
    box(g, E, (0, -.005, 1.35), (1.8, .03, 1.02))
    for q in (-1, 1):
        cyl(O.WOOD(1), E, (q * .82, .05, .42), .035, .90)
    c = sickle(E, .27)
    c.location, c.rotation_euler = (-.60, -.06, 1.78), (0, 0, PI / 2)
    K.tube("sbk", [(.36, -.06, 1.72), (.52, -.06, 1.74), (.62, -.06, 1.67), (.64, -.06, 1.58)], .05, CLAW(1), E, [1.3, 1.2, .8, .1])
    K.tube("sbk", [(.38, -.06, 1.62), (.50, -.06, 1.61), (.57, -.06, 1.63)], .035, CLAW(1), E, [1.2, 1, .2])
    LF = []
    for q in (-1, 1):
        for i in range(3):
            h_ = K.empty("slf", (q * .46, -.04 - .012 * (2 - i), 1.50), E)
            box(CREAM(), h_, (0, 0, -.25), (.42, .008, .48), bevel=.004)
            U.number(str(i), .48, mat("w_num", (.30, .060, .010), .5), h_, (0, -.012, -.25))
            LF.append((h_, q, i))

    def f(a, b):
        for h_, q, i in LF:
            v = a if q < 0 else b
            h_.rotation_euler.x = -lerp(0, 2.75, ease(max(0, min(1, v - i)))) if i < 2 else 0
            h_.scale = (1 if i - 1 < v < i + 1 else .0001,) * 3
    return E, f


def nest(loc=(0, 0, 0), s=1., n=15, open_=None):
    """The ring of long eggs at the Flaming Cliffs, blue green grey with fine ribs, in a crater of red sand. Returns (E, eggs)."""
    E = K.empty("nst", loc)
    E.scale = (s,) * 3
    a, r = np.meshgrid(np.linspace(0, 2 * PI, 90), np.linspace(0, 1, 30))
    z = .16 * np.exp(-((r - .68) / .16) ** 2) - .02 * r
    K.mesh("nst", np.stack([.62 * r * np.cos(a), .62 * r * np.sin(a), z], -1).reshape(-1, 3), OK.grid(90, 30), SANDM(2), E)
    m = K.pbr("w_egg", (.30, .36, .24), .45, bump=.5, bscale=60, col2=(.42, .42, .25), cscale=8, coat=.15)
    L_ = []
    for i in range(n):
        b, k = 2 * PI * i / n * (1.0 if i < 10 else 2.0) + (.3 if i >= 10 else 0), (.27 if i < 10 else .13)
        e = K.empty("egg", (k * math.cos(b), k * math.sin(b), .055 if i < 10 else .085), E)
        e.rotation_euler = (0, -.42 if i < 10 else -.8, b)
        ball(m, e, (0, 0, 0), (.088, .036, .036))
        L_.append(e)
    return E, L_


def eyering(loc=(0, 0, 0), r=1., n=15, col=(.95, .50, .03), rot=0.):
    """An eye as big as a house, cut open: overlapping plates of bone in a ring, a honey iris behind it with a hole. set(open 0..1, t): the iris opens; faces -y."""
    E = K.empty("erg", loc)
    E.scale, E.rotation_euler.z = (r,) * 3, rot
    m = BONE()
    for i in range(n):
        a = 2 * PI * i / n
        e = K.empty("epl", (0, 0, 0), E)
        e.rotation_euler = (0, a, 0)
        q, s = np.meshgrid(np.linspace(-1, 1, 14), np.linspace(0, 1, 12))
        w = (PI / n) * 1.28 * (1 - .10 * np.abs(s - .5))
        rr = .62 + .36 * s
        v = np.stack([rr * np.sin(q * w), -.10 * np.sin(PI * s) - .035 * q - .10 * (1 - s), rr * np.cos(q * w)], -1).reshape(-1, 3)
        o = K.mesh("epl", v, OK.grid(14, 12), m, e)
        o.modifiers.new("t", "SOLIDIFY").thickness = .022
    n2, k = 180, 26
    a, s = np.meshgrid(np.linspace(0, 2 * PI, n2), np.linspace(0, 1, k))
    ir = K.mesh("eir", np.zeros((n2 * k, 3)), OK.grid(n2, k), J.skin("w_ir%.2f" % col[1], .25, .3, 30., 1., 0.), E)
    c = np.array(col)[None, None] * (.45 + .75 * (.5 + .5 * np.sin(61 * a + 5 * np.sin(9 * a)))[..., None] * (.4 + .6 * s[..., None])) + np.array((.02, .06, .02)) * (1 - s[..., None])
    ir.data.color_attributes.new("c", "FLOAT_COLOR", "POINT").data.foreach_set("color", np.c_[np.clip(c.reshape(-1, 3), 0, 1), np.ones(n2 * k)].astype(np.float32).ravel())
    cyl(mat("w_blk", (.003, .003, .002), .1, coat=1.), E, (0, .10, 0), .70, .02, (PI / 2, 0, 0), n=90)
    ball(K.pbr("w_gl", (1, .95, .85), .1, emit=(1, .95, .8), es=1.4), E, (-.22, -.14, .25), (.07, .02, .05))

    def f(op, t=0.):
        r0 = lerp(.14, .52, op) + .006 * math.sin(3 * t)
        R = r0 + (.70 - r0) * s
        A.put(ir, np.stack([R * np.cos(a), -.05 + .06 * s ** 2 + .008 * np.sin(61 * a) * s, R * np.sin(a)], -1).reshape(-1, 3))
    f(.4)
    return E, f


class Fall:
    """The third fighter: a high dune that comes down. set(k, t): k 0 it stands .. 1 it has buried everything up to height `deep` round (0, 2). Moves towards -y."""

    def __init__(self, w=26, y1=16, deep=.75, seed=2, m=0, n=(190, 200), H_=7.):
        self.x, self.y = np.meshgrid(np.sign(np.linspace(-1, 1, n[0])) * np.abs(np.linspace(-1, 1, n[0])) ** 1.5 * w, np.linspace(-5, y1 + 14, n[1]))
        self.o = K.mesh("fal", np.zeros((n[0] * n[1], 3)), OK.grid(*n), SANDM(m))
        self.deep, self.H, self.y1 = deep, H_, y1
        X, Y_ = self.x, self.y
        self.n1 = CO.noise(X * .22 + seed, Y_ * .22, 3) if hasattr(CO, "noise") else 0 * X
        self.n2 = CO.noise(X * 1.3 + seed, Y_ * 1.3 + 4, 3)
        self.D = W.Dots(900, (.80, .46, .16), .15, "fald")
        self.q = np.random.default_rng(seed).random((900, 4))

    def z(self, k):
        X, Y_ = self.x, self.y
        y1, H_ = self.y1, self.H
        s0 = np.clip((Y_ - (y1 - 9) + 1.2 * self.n1) / 9, 0, 1)
        stand = H_ * s0 ** 1.25 * (1 - .10 * np.abs(X) / 26)
        f = lerp(y1 - 6, -7, k)                                              # the front runs towards us
        s1 = np.clip((Y_ - f + 1.1 * self.n1 + .35 * self.n2) / 3.2, 0, 1)
        q = np.clip((Y_ - f) / (y1 - f + 1), 0, 1)
        lie = lerp(self.deep, H_ * .62, q ** 1.7) * (s1 * (2 - s1)) ** .8 * (1 + .10 * self.n2 * (1 - k))
        lie = lie + 2.3 * (1 - k) ** .7 * np.exp(-((Y_ - f - 2.6 + .5 * self.n1) / 1.7) ** 2) * (1 + .25 * self.n2)
        u = ease(min(1, k * 2.2))
        return lerp(stand, lie, u) + .010 * np.sin(8 * Y_ + 2 * X) * (k in (0, 1)), f

    def set(self, k, t=0.):
        z, f = self.z(k)
        A.put(self.o, np.stack([self.x, self.y, z + .035 * self.n2], -1).reshape(-1, 3))
        q = self.q
        a = max(0, min(1, k * 8)) * max(0, min(1, (1 - k) * 6))
        ph = (q[:, 0] + 1.6 * t * (.7 + .6 * q[:, 3])) % 1
        self.D.set(np.stack([(q[:, 1] - .5) * 16, f + 1.4 - 3.2 * ph, .25 + 2.6 * q[:, 2] * ph * (1.3 - ph) + .4 * q[:, 2]], -1), a * (.006 + .026 * q[:, 3] ** 2))


def lantern(loc=(0, 0, 0), s=1., watt=5, par=None):
    """A small paper lantern that stands on the sand. Returns (E, on(k))."""
    E = K.empty("ltn", loc, par)
    E.scale = (s,) * 3
    m = K.pbr("w_ltn", (.95, .60, .20), .6, emit=(1, .56, .14), es=1.6)
    m = m.copy()
    V.lathe("ltn", [(.050, .012), (.075, .05), (.080, .10), (.070, .15), (.045, .18)], m, E, n=40)
    cyl(GOLD(), E, (0, 0, .008), .055, .016)
    cyl(GOLD(), E, (0, 0, .186), .048, .014)
    l_ = K.light("POINT", (0, -.02, .30), watt, (1, .60, .20), .05, None, E)
    l_.visible_glossy = False

    def on(k, t=0.):
        f = k * (1 + .08 * math.sin(11 * t + loc[0] * 9) + .05 * math.sin(17 * t + loc[1] * 5))
        H.power(m, .02 + 1.6 * f)
        l_.data.energy = watt * f
    on(0)
    return E, on


def camera_(par=None, s=1.):
    """An old camera of wood and brass on three legs with a round flash pan; looks to -y; lens at z = 1.25. Returns (E, flash ball)."""
    E = K.empty("cmr", (0, 0, 0), par)
    E.scale = (s,) * 3
    for a in (.5, 2.6, 4.7):
        K.tube("cml", [(0, 0, 1.08), (.42 * math.cos(a), .42 * math.sin(a), 0)], .020, O.WOOD(1), E)
    box(O.WOOD(0), E, (0, .06, 1.26), (.36, .30, .34))
    n = 7
    for i in range(n):
        box(mat("w_bel", (.030, .055, .040), .7), E, (0, -.10 - .022 * i, 1.26), (.28 - .014 * i, .016, .27 - .014 * i))
    box(O.WOOD(1), E, (0, -.27, 1.26), (.26, .03, .26))
    cyl(GOLD(), E, (0, -.32, 1.26), .078, .10, (PI / 2, 0, 0))
    cyl(mat("w_ln", (.006, .030, .025), .03, coat=1.), E, (0, -.371, 1.26), .062, .006, (PI / 2, 0, 0))
    K.tube("cmf", [(.18, .05, 1.36), (.24, .05, 1.62)], .012, GOLD(), E)
    V.lathe("cmf", [(0, 0), (.09, .02), (.13, .07), (.125, .07), (.08, .03), (0, .015)], GOLD(), E).location = (.24, .05, 1.62)
    fl = ball(glow("w_fls", (1, .86, .56), 9.), E, (.24, .03, 1.72), .10)
    fl.scale = (.0001,) * 3
    return E, fl


def skel_pair(loc=(0, 0, 0), rot=1.35, s=1., t=0.):
    """The two as they were found, in the sand. Returns (R, Q)."""
    R, Q = Raptor(kind="bone", s=s), Proto(loc, rot, s, "bone")
    locked(R, Q, t)
    return R, Q


def buried(h, c, r=1.5, k=.22):
    """A lid of sand round the bones: a disc of dune that rises to k. (Use with dunes.)"""
    n = 70
    a, q = np.meshgrid(np.linspace(0, 2 * PI, n), np.linspace(0, 1, 40))
    x, y = c[0] + r * q * np.cos(a) * 1.35, c[1] + r * q * np.sin(a)
    z = k * (1 - q ** 2) ** 1.5 * (1 + .25 * CO.noise(x * 2, y * 2, 3)) - .03 * q
    return K.mesh("bur", np.stack([x, y, z + c[2]], -1).reshape(-1, 3), OK.grid(n, 40), SANDM(h))
