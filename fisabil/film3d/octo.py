"""Inky and his relatives: a soft body, eight arms with suckers that move on their own, and a skin that changes colour.

O = Octo(size, col, dots)          an octopus; O.R is its root empty (z = 0 is the floor under it, it looks towards -y)
O.pose(t, look, wide, lid, arms, tilt, breath, squash, web)   once per frame
   arms: {index: spec}; every arm without a spec rests on the floor and wriggles. spec is a dict:
     plane arms   dict(az, up, curl, wave, len)   leaves in direction az, climbs by `up`, curls by `curl` towards the tip
     reaching     dict(to=(x, y, z), via=(x, y, z), hook=.6)   the tip goes to a point in the frame of the root
O.skin(col, dots, amount, bump, scale, glow)      new colours, any time
arm(par, n) + .set(P, U)           one loose arm along a line of points (Inky, stealing something)
"""
import math

try:
    import bpy
    import kit as K
    import numpy as np
    from mathutils import Vector
except ImportError:
    pass
PI = math.pi
CORAL, CREAM = (.86, .16, .055), (1, .56, .30)
N, M = 46, 14                                                       # rings along an arm, points round it


def skin(name, col=CORAL, dots=(.42, .03, .03), amount=.55, bump=.35, scale=26., sss=.18):
    """A wet skin with chromatophores. Returns (material, set)."""
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    nt = m.node_tree
    A, L = nt.nodes.new, nt.links.new
    b = nt.nodes["Principled BSDF"]
    I = b.inputs
    I["Roughness"].default_value, I["Coat Weight"].default_value, I["Coat Roughness"].default_value = .34, .55, .12
    I["Subsurface Weight"].default_value, I["Subsurface Radius"].default_value, I["Subsurface Scale"].default_value = sss, (.12, .05, .04), 1.
    at = A("ShaderNodeAttribute")
    at.attribute_name = "rest"
    vo, vr, no, nr, mu, mx, bp, ad = A("ShaderNodeTexVoronoi"), A("ShaderNodeMapRange"), A("ShaderNodeTexNoise"), A("ShaderNodeMapRange"), A("ShaderNodeMath"), A("ShaderNodeMix"), A("ShaderNodeBump"), A("ShaderNodeMath")
    no.inputs["Scale"].default_value, no.inputs["Detail"].default_value = 3.2, 3
    L(at.outputs["Vector"], vo.inputs["Vector"])
    L(at.outputs["Vector"], no.inputs["Vector"])
    vr.inputs["From Min"].default_value, vr.inputs["From Max"].default_value = .16, .40
    vr.inputs["To Min"].default_value, vr.inputs["To Max"].default_value = 1, 0
    nr.inputs["From Min"].default_value, nr.inputs["From Max"].default_value = .36, .64
    nr.inputs["To Min"].default_value, nr.inputs["To Max"].default_value = .15, 1
    L(vo.outputs["Distance"], vr.inputs[0])
    L(no.outputs[0], nr.inputs[0])
    mu.operation = "MULTIPLY"
    L(vr.outputs[0], mu.inputs[0])
    L(nr.outputs[0], mu.inputs[1])
    ad.operation = "MULTIPLY"
    L(mu.outputs[0], ad.inputs[0])
    mx.data_type = "RGBA"
    L(ad.outputs[0], mx.inputs[0])
    L(mx.outputs[2], I["Base Color"])
    L(mx.outputs[2], I["Emission Color"])
    bp.inputs["Distance"].default_value = .03
    L(vr.outputs[0], bp.inputs["Height"])
    L(bp.outputs[0], I["Normal"])

    def f(col=None, dots=None, amount=None, bump=None, scale=None, glow=None, rough=None):
        if col is not None:
            mx.inputs[6].default_value = (*col, 1)
        if dots is not None:
            mx.inputs[7].default_value = (*dots, 1)
        if amount is not None:
            ad.inputs[1].default_value = amount
        if bump is not None:
            bp.inputs["Strength"].default_value = bump
        if scale is not None:
            vo.inputs["Scale"].default_value = scale
        if glow is not None:
            I["Emission Strength"].default_value = glow
        if rough is not None:
            I["Roughness"].default_value = rough
    f(col, dots, amount, bump, scale, 0.)
    return m, f


def _attr(o, P):
    a = o.data.attributes.new("rest", "FLOAT_VECTOR", "POINT")
    a.data.foreach_set("vector", np.asarray(P, np.float32).ravel())


def _frames(P, U):
    T = np.gradient(P, axis=0)
    T /= np.linalg.norm(T, axis=1, keepdims=True) + 1e-9
    U = U - (U * T).sum(1, keepdims=True) * T
    U /= np.linalg.norm(U, axis=1, keepdims=True) + 1e-9
    return T, U, np.cross(T, U)


class arm:
    """One arm: a tapering, slightly flattened tube with two rows of suckers on its lower side."""

    def __init__(self, par, mat, cup, r=.075, length=1.2, seed=0., name="ar", tip=.06):
        self.len, self.r = length, r
        s = np.linspace(0, 1, N)
        self.rad = r * ((1 - s) ** .85 * (1 - tip) + tip)
        self.rad[-1] = r * .012
        q = np.arange(M) * 2 * PI / M
        self.c, self.s = np.cos(q), np.sin(q)
        F = [(i * M + k, i * M + (k + 1) % M, (i + 1) * M + (k + 1) % M, (i + 1) * M + k) for i in range(N - 1) for k in range(M)]
        self.o = K.mesh(name, np.zeros((N * M, 3)), F, mat, par)
        a = s * length
        rest = np.stack([np.repeat(a + seed * 3.1, M), (self.rad[:, None] * self.c).ravel() + seed, (self.rad[:, None] * self.s).ravel()], 1)
        _attr(self.o, rest)
        n = self.n = 26
        self.sp = 1 - (1 - np.linspace(.0, .93, n)) ** 1.0
        self.sp = .05 + .90 * (np.arange(n) / n) ** .82
        cy, V, G = 10, [], []
        for ring, (rr, h) in enumerate(((1., 0.), (1.04, .42), (.80, .70), (.46, .46), (.20, .12))):    # a little cup
            V += [(rr * math.cos(2 * PI * k / cy), rr * math.sin(2 * PI * k / cy), h) for k in range(cy)]
        for ring in range(4):
            G += [(ring * cy + k, ring * cy + (k + 1) % cy, (ring + 1) * cy + (k + 1) % cy, (ring + 1) * cy + k) for k in range(cy)]
        G.append(tuple(40 + k for k in range(cy)))
        self.V = np.array(V)
        nv = len(V)
        self.cups = K.mesh(name + "c", np.zeros((2 * n * nv, 3)), [tuple(x + j * nv for x in g) for j in range(2 * n) for g in G], cup, par)
        self.fi = self.sp * (N - 1)

    def set(self, P, U, grow=1.):
        """P: N points. U: N vectors that point to the side with the suckers."""
        P = np.asarray(P, float)
        T, U, W = _frames(P, np.asarray(U, float))
        R = (self.rad * grow)[:, None, None]
        co = P[:, None] + R * (self.c[None, :, None] * U[:, None] * .92 + self.s[None, :, None] * W[:, None] * 1.06)
        self.o.data.vertices.foreach_set("co", co.astype(np.float32).ravel())
        self.o.data.update()
        i = self.fi.astype(int)
        w = (self.fi - i)[:, None]
        mixw = lambda X: X[i] * (1 - w) + X[np.minimum(i + 1, N - 1)] * w
        p, t, u, v = mixw(P), mixw(T), mixw(U), mixw(W)
        r = (np.interp(self.fi, np.arange(N), self.rad) * grow)[:, None]
        out = []
        for q in (-1, 1):
            d = u * .86 + q * .50 * v
            d /= np.linalg.norm(d, axis=1, keepdims=True)
            e = np.cross(t, d)
            off = p + t * r * .30 * q
            out.append((off + d * r * .80)[:, None] + r[:, None] * .40 * (self.V[None, :, :1] * t[:, None] + self.V[None, :, 1:2] * e[:, None] + self.V[None, :, 2:] * .9 * d[:, None]))
        self.cups.data.vertices.foreach_set("co", np.stack(out).astype(np.float32).ravel())
        self.cups.data.update()

    def show(self, on=True):
        self.o.hide_render = self.cups.hide_render = not on


def plane(p0, az, L, up=0., curl=0., wave=0., t=0., ph=0., floor=None, side=0., first=0., r=.07):
    """An arm that leaves p0 in direction az (0 = +x). Returns (points, underside)."""
    s = np.linspace(0, 1, N)
    fi = first * np.exp(-s * 7) + up * np.sin(PI * np.clip(s * 1.1, 0, 1)) + curl * s ** 2.4 * 4.2 + wave * .55 * s * np.sin(t * 1.9 + ph - s * 5)
    ps = az + side * s ** 1.3 * 2. + wave * .9 * s * np.sin(t * 1.4 + ph * 1.7 - s * 6)
    d = np.stack([np.cos(fi) * np.cos(ps), np.cos(fi) * np.sin(ps), np.sin(fi)], 1)
    P = np.asarray(p0, float) + np.vstack([np.zeros(3), np.cumsum(d[:-1], 0)]) * L / (N - 1)
    U = np.stack([np.sin(fi) * np.cos(ps), np.sin(fi) * np.sin(ps), -np.cos(fi)], 1)
    if floor is not None:
        lo = floor + r * (1 - s) ** .85 * .9 + .004
        z = P[:, 2]
        k = lo + .012 * np.log1p(np.exp(np.clip((z - lo) / .012, -40, 40)))
        P[:, 2] = np.where(z - lo > .4, z, k)
    return P, U


def reach(p0, out, to, via=None, hook=0., under=(0, 0, -1), hside=1.):
    """An arm that goes to a point; the last part curls round it by `hook` turns."""
    p0, to, out = np.asarray(p0, float), np.asarray(to, float), np.asarray(out, float)
    D = np.linalg.norm(to - p0)
    a = p0 + out / (np.linalg.norm(out) + 1e-9) * D * .40
    b = np.asarray(via, float) if via is not None else (a + to) / 2 + np.array((0, 0, .22 * D))
    s = np.linspace(0, 1, N)
    k = .74 if hook else 1.
    q = np.clip(s / k, 0, 1)[:, None]
    P = p0 * (1 - q) ** 3 + 3 * a * q * (1 - q) ** 2 + 3 * b * q * q * (1 - q) + to * q ** 3
    U = np.tile(np.asarray(under, float), (N, 1))
    if hook:
        d = to - b
        d /= np.linalg.norm(d) + 1e-9
        u = np.asarray(under, float) - np.dot(under, d) * d
        u /= np.linalg.norm(u) + 1e-9
        j = np.where(s > k)[0]
        g = (s[j] - k) / (1 - k)
        ang = 2 * PI * hook * g ** .8 * hside
        st = np.linalg.norm(P[j[0] - 1] - P[j[0] - 2])
        dd = np.cos(ang)[:, None] * d + np.sin(ang)[:, None] * u
        P[j] = P[j[0] - 1] + np.cumsum(dd * st * (1 - .45 * g[:, None]), 0)
        U[j] = (np.cos(ang)[:, None] * u - np.sin(ang)[:, None] * d) * hside
        U[:j[0]] = u
    return P, U


class Octo:
    AZ = [math.radians(a) for a in (-68, -22, 24, 68, 112, 156, 202, 248)]                 # 0 and 7 are the front pair

    def __init__(self, s=1., col=CORAL, dots=(.42, .03, .03), amount=.55, cup=CREAM, name="oc", L=1.15, par=None, eye=(1, .74, .16), seed=0.):
        self.R = K.empty(name, (0, 0, 0), par)
        self.R.scale = (s,) * 3
        self.m, self.skin = skin(name + "s", col, dots, amount)
        self.cupm = K.pbr(name + "cup", cup, .42, sss=.25, coat=.4)
        self.L, self.name = L, name
        self.B = K.empty(name + "b", (0, 0, 0), self.R)
        self.arms = [arm(self.R, self.m, self.cupm, .088, L, i + seed, name + "a%d" % i) for i in range(8)]
        self.z = np.array((.02, .05, .11, .18, .25, .32, .40, .48, .55, .61, .67, .74, .83, .93, 1.03, 1.13, 1.21, 1.27, 1.30, 1.312))
        self.w = np.array((.02, .20, .235, .225, .205, .195, .205, .222, .222, .205, .195, .225, .285, .325, .335, .305, .240, .155, .080, .004))
        self.nk = 40
        q = np.arange(self.nk) * 2 * PI / self.nk
        self.cq, self.sq = np.cos(q), np.sin(q)
        n = len(self.z)
        F = [(i * 40 + k, i * 40 + (k + 1) % 40, (i + 1) * 40 + (k + 1) % 40, (i + 1) * 40 + k) for i in range(n - 1) for k in range(40)]
        self.body = K.mesh(name + "m", self._body(0, 0, 0, 0), F, self.m, self.B)
        _attr(self.body, self._body(0, 0, 0, 0) + seed)
        md = self.body.modifiers.new("s", "SUBSURF")
        md.levels = md.render_levels = 1
        wh = K.pbr("ocw", eye, .10, coat=1., emit=eye, es=.12)
        bk = K.pbr("5k", (.01, .01, .02), .04, coat=1.)
        gl = K.pbr("5w", (1, 1, 1), .08, coat=1., emit=(1, 1, 1), es=.12)
        self.E = []
        r = self.er = .108
        for q in (-1, 1):
            e = K.empty(name + "e", (0, 0, 0), self.B)
            K.prim("uv_sphere", "ow", wh, e, scale=(r, r * .80, r), segments=44, ring_count=30)
            p = K.empty("op", (0, -r * .62, 0), e)
            K.prim("uv_sphere", "op", bk, p, scale=(r * .62, r * .26, r * .36), segments=36, ring_count=24)
            K.prim("uv_sphere", "og", gl, p, loc=(r * .24, -r * .20, r * .16), scale=(r * .13, r * .07, r * .13), segments=16, ring_count=10)
            up = K.empty("ou", (0, 0, 0), e)
            lo = K.empty("ol", (0, 0, 0), e)
            for E, sg in ((up, 1), (lo, -1)):
                V, G = [], []
                for i in range(11):
                    for k in range(21):
                        a, b = PI / 2 * i / 10, PI * k / 20
                        x = (math.cos(a) * math.cos(b), -math.sin(b) * math.cos(a), sg * math.sin(a))
                        V.append(tuple(c * r * 1.10 * f for c, f in zip(x, (1, .86, 1.))))
                G = [(i * 21 + k, i * 21 + k + 1, (i + 1) * 21 + k + 1, (i + 1) * 21 + k) for i in range(10) for k in range(20)]
                o = K.mesh("old", V, G, self.m, E)
                _attr(o, np.array(V) + (0, 0, .5 + q))
                so = o.modifiers.new("s", "SOLIDIFY")
                so.thickness = -.014
            bs = K.prim("uv_sphere", "obs", self.m, e, loc=(0, r * .42, 0), scale=(r * 1.16, r * .86, r * 1.14), segments=36, ring_count=24)
            _attr(bs, np.array([v.co for v in bs.data.vertices]) * r + (0, 0, .5 + q))
            self.E.append((e, p, up, lo, q))
        self.F = K.tube(name + "f", [(.17, -.10, .30), (.24, -.17, .30), (.27, -.25, .33)], .05, self.m, self.B, [1.1, .9, .75])
        self.pose(0)

    def _body(self, tilt, breath, squash, t, side=0.):
        z, w = self.z, self.w * 1.
        g = np.clip((z - .62) / .69, 0, 1)
        w = w * (1 + breath * np.sin(PI * np.clip(g, 0, 1)) * (g > 0))
        k = 1 - .45 * squash
        zz = z * k
        w = w * (1 + .30 * squash)
        y = tilt * 1.05 * np.clip(z - .45, 0, 9) ** 1.25 * k                                 # the mantle leans back
        x = side * np.clip(z - .45, 0, 9) ** 1.25 * k
        zz = zz - abs(tilt) * .34 * np.clip(z - .55, 0, 9) ** 1.6
        X = x[:, None] + w[:, None] * self.cq
        Y = y[:, None] + w[:, None] * self.sq * np.where(z < .62, .94, 1.)[:, None]
        Z = np.repeat(zz[:, None], self.nk, 1)
        return np.stack([X, Y, Z], 2).reshape(-1, 3)

    def pose(self, t, look=(0, 0), wide=0., lid=.18, low=.0, arms=None, tilt=.55, breath=None, squash=0., side=0., blink=9., wave=1., floor=0., height=0., spread=1., warp=None):
        """lid: how far the upper lid comes down (0 .. 1). low: the lower lid (a smile). warp(P) -> P bends the body, points in body space."""
        br = .05 * math.sin(t * 2.1) if breath is None else breath
        P = self._body(tilt, br, squash, t, side)
        if warp:
            P = warp(P)
        self.body.data.vertices.foreach_set("co", P.astype(np.float32).ravel())
        self.body.data.update()
        self.B.location.z = height
        k = 1 - .45 * squash
        b = 0. if not 0 <= blink < .18 else 1 - abs(blink / .09 - 1)
        r = self.er
        for e, p, up, lo, q in self.E:
            e.location = (q * .150 + side * .02, -.155, .53 * k + .02)
            e.rotation_euler = (0, 0, q * .42)
            e.scale = (1 + .10 * wide,) * 3
            if warp:
                c = np.array(e.location)
                w = warp(np.stack([c, c + (.05, 0, 0), c + (0, 0, .05)]))
                e.location = w[0]
                e.scale = (max(.3, min(1.1, np.linalg.norm(w[1] - w[0]) / .05)) * (1 + .10 * wide),) * 3
            p.location = (look[0] * r * .40, -r * .62 + .14 * r * (abs(look[0]) + abs(look[1])) / 2, look[1] * r * .36)
            p.scale = (1 - .15 * wide, 1, 1 + .5 * wide)
            up.rotation_euler.x = -1.25 + 1.45 * min(1, max(lid - .35 * wide, b))
            lo.rotation_euler.x = 1.25 - 1.35 * max(low, .6 * b)
        for i, a in enumerate(self.arms):
            az = self.AZ[i]
            c = np.array((math.cos(az), math.sin(az), 0))
            p0 = c * .135 + (0, 0, .125 * k + height)
            sp = (arms or {}).get(i, {})
            if "P" in sp:
                a.set(np.asarray(sp["P"], float), sp["U"])
            elif "to" in sp:
                a.set(*reach(p0, sp.get("out", c + (0, 0, sp.get("lift", .3))), sp["to"], sp.get("via"), sp.get("hook", 0.), sp.get("under", (0, 0, -1)), sp.get("hside", 1.)), grow=sp.get("grow", 1.))
            else:
                a.set(*plane(p0, sp.get("az", az * 1.), self.L * sp.get("len", 1.) * spread, sp.get("up", 0.), sp.get("curl", .16 + .10 * math.sin(i * 2.1 + t * .8)), sp.get("wave", .42 * wave), t, i * 1.9,
                             floor if sp.get("floor", True) else None, sp.get("side", .22 * math.sin(i * 1.7 + 1)), sp.get("first", -.45)))


def loose(par=None, col=CORAL, dots=(.42, .03, .03), r=.085, length=1.4, name="la", cup=CREAM):
    """One arm of Inky that comes into the picture from somewhere. Use: A.set(*reach(...))"""
    m, f = skin(name + "s", col, dots)
    A = arm(par, m, K.pbr(name + "cup", cup, .42, sss=.25, coat=.4), r, length, 2., name)
    A.skin = f
    return A
