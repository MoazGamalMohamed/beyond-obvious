"""FS-H021 «كيف يصل ضوء المنار بعيدا؟» — the Fresnel lens.

A bare lamp sends light everywhere; a lens bends it into a beam toward the sea. A solid lens big enough for a
lighthouse is very heavy, thick glass absorbs light and cracks as it heats. Augustin Fresnel (1822; first used at
Cordouan, 1823): light bends only at the surfaces, so the lens is cut into concentric rings and the glass behind
each curved ring is removed — a thin lens that focuses like the thick one. Rings of glass prisms above and below
catch the steep rays and send them out too (catadioptric). The lens panels turn around the lamp, so a ship sees
flashes; the flash pattern (number of flashes per period) identifies the light. Big first-order lights reach
~20-25 nautical miles (37-46 km), i.e. more than thirty kilometres.

Cross-sections: lamp at the origin, beam along +x, side view (camera on -y). Lens: flat face at x = X0, curved
face x = X0 + TH*(1-(z/H)^2).
"""
import math

try:
    import kit3d as K
    import props as PR
except ImportError:      # post.py imports this file outside Blender
    K = PR = None

HIGHLIGHT = ["المنار", "كل", "يضيع", "العدسة", "الكثير", "يتشقق", "فرينل", "سطح", "حلقات", "رقيقة", "مواشير",
             "شعاع", "ومضات", "اسم", "ثلاثين", "حظيرة"]

P = lambda target, dist, yaw, pitch, lens=30: dict(target=target, dist=dist, yaw=yaw, pitch=pitch, lens=lens)
NIGHT = {"bg": "grad:0b1640:3a2a70", "clouds": False, "vignette": 0.35}
LAB = {"bg": "grad:1c1846:3e2c72", "clouds": False, "vignette": 0.3}
DAY = {"bg": "grad:9ad8ff:fff0c8", "clouds": True, "sun": (0.5, -0.6, 0.6)}

X0, H, TH = 1.4, 2.2, 1.1         # lens flat face, half-height, centre thickness
ZB = [0.0, 0.7, 1.3, 1.8, 2.2]     # ring edges (|z|)
BASE = 0.14                        # Fresnel lens base thickness
DEPTH = 0.6                        # cross-section slab thickness (along y)
YR = -0.45                         # rays drawn just in front of the slab


def thick(z):
    return TH * (1.0 - (z / H) ** 2)


def lens_poly(n=24):
    pts = [(X0, -H)]
    for k in range(n + 1):
        z = -H + 2 * H * k / n
        pts.append((X0 + thick(z), z))
    pts.append((X0, H))
    return pts


def ray(name, pts, m="yellow", r=0.035):
    """polyline of thin cylinders, joined into one object."""
    segs = [K.cyl_between("%s_%d" % (name, k), (a[0], YR, a[1]), (b[0], YR, b[1]), r, m)
            for k, (a, b) in enumerate(zip(pts[:-1], pts[1:]))]
    return K.join(segs, name) if len(segs) > 1 else segs[0]


def lamp(S, loc=(0, 0, 0), r=0.32):
    S.lamp = K.sphere("lamp", loc, r, "yellow", seg=20, rings=12)
    K.cyl("lampbase", (loc[0], loc[1], loc[2] - 0.75), 0.16, 1.0, "dark")
    S.anchors["lamp"] = loc


# ---------------- lighthouse (hook / far / rotation exterior) ----------------
def lighthouse(S, loc=(0, 0, 0), s=1.0):
    x, y, z = loc
    K.rock("isle", (x, y, z - 0.6 * s), 4.0 * s, "rock", seed=3)
    for k in range(5):
        K.cyl("lh%d" % k, (x, y, z + (1.6 + 1.6 * k) * s), (1.25 - 0.1 * k) * s, 1.6 * s,
              "red" if k % 2 == 0 else "white", r2=(1.15 - 0.1 * k) * s, verts=28)
    K.cyl("gal", (x, y, z + 9.7 * s), 1.2 * s, 0.2 * s, "dark", verts=28)
    K.cyl("lampl", (x, y, z + 10.4 * s), 0.65 * s, 1.2 * s, "yellow", verts=20)
    K.cyl("cap", (x, y, z + 11.3 * s), 0.9 * s, 0.6 * s, "red", verts=20, r2=0.05 * s)
    S.beam = K.empty("beam", (x, y, z + 10.4 * s))
    K.cyl("bm", (20.0 * s, 0, 0), 0.5 * s, 40.0 * s, "yellow", rot=(0, math.pi / 2, 0), parent=S.beam, r2=4.0 * s,
          verts=20)
    S.anchors["top"] = (x, y, z + 11.5 * s)


def ship(name, loc, s=1.0):
    root = K.empty(name, loc)
    K.box(name + "_h", (0, 0, 0.3 * s), (3.2 * s, 1.1 * s, 0.7 * s), "navy", parent=root)
    K.box(name + "_c", (-0.4 * s, 0, 0.95 * s), (1.2 * s, 0.8 * s, 0.6 * s), "white", parent=root)
    K.cyl(name + "_f", (0.3 * s, 0, 1.3 * s), 0.14 * s, 0.7 * s, "red", parent=root)
    return root


def shots(T):
    L = []
    add = lambda t0, b, a, name, lk: L.append(dict(t0=t0, build=b, anim=a, name=name, look=lk))

    # ---------------- hook: a lighthouse beam sweeps over a far ship ----------------
    def b0(S):
        K.box("sea", (0, 0, -0.5), (600, 600, 1.0), "navy")
        lighthouse(S)
        S.ship = ship("ship", (-16, 14, 0), s=2.0)
        S.ship.rotation_euler = (0, 0, -0.7)
        S.anchors.update(ship=(-16, 14, 2.5))

    def a0(S, u, lt, t):
        S.beam.rotation_euler = (0, 0, 2.2 + 1.3 * t)
        S.ship.location = (-16 + 0.5 * t, 14, 0.12 * math.sin(2 * t))
        K.cam_look((-46.0 + 4.0 * u, -44.0 + 4.0 * u, 9.0), (-7.0, 6.5, 5.0), 28)
    add(0.0, b0, a0, "hook", NIGHT)

    # ---------------- a bare lamp: light everywhere, most of it lost ----------------
    NR = 18
    ANG = [-math.pi + 2 * math.pi * (k + 0.5) / NR for k in range(NR)]

    def b1(S):
        lamp(S)
        S.rays, S.lost = [], []
        for k, a in enumerate(ANG):
            p0, p1 = (0.4 * math.cos(a), 0.4 * math.sin(a)), (5.0 * math.cos(a), 5.0 * math.sin(a))
            useful = abs(math.sin(a)) < 0.55 and math.cos(a) > 0
            S.rays.append(ray("r%d" % k, [p0, p1], "yellow"))
            S.lost.append(None if useful else ray("rl%d" % k, [p0, p1], "red"))
        S.anchors.update(up=(0, 0, 3.8), down=(0, 0, -3.8), sea=(4.0, 0, 0.0))

    def a1(S, u, lt, t):
        tb = T.w(1, 2)
        for k, a in enumerate(ANG):
            v = K.ease_out(K.seg(t, tb + 0.02 * k, tb + 0.02 * k + 0.4))
            lost = S.lost[k] is not None and t >= T.w(2, 0) + 0.05 * k
            K.hide(S.rays[k], v <= 0 or lost)
            if S.lost[k] is not None:
                K.hide(S.lost[k], not lost)
            if v > 0:
                S.rays[k].scale = (1, 1, 1)
        S.lamp.scale = (1 + 0.06 * math.sin(9 * t),) * 3
        K.cam_orbit((0.3, 0, 0.0), 14.0, -4 + 8 * u, 6, 28)
    add(T.l0(1), b1, a1, "bare", LAB)

    # ---------------- a lens bends the light into a beam toward the sea ----------------
    ZR = [-1.8, -1.2, -0.6, 0.0, 0.6, 1.2, 1.8]

    def beam_rays(S, prefix, zs, out_x=6.0, m="yellow"):
        out = []
        for k, z in enumerate(zs):
            ze = z * 0.98
            out.append(ray("%s%d" % (prefix, k), [(0.38 * X0 / math.hypot(X0, z), 0.38 * z / math.hypot(X0, z)),
                                                   (X0, ze), (X0 + thick(ze), ze), (out_x, ze)], m))
        return out

    def b2(S):
        lamp(S)
        S.lens = K.poly_prism("lens", lens_poly(), DEPTH, "glass")
        S.br = beam_rays(S, "b", ZR)
        S.anchors.update(lens=(X0 + 0.5, 0, H + 0.4), beam=(4.6, 0, 0.0))

    def a2(S, u, lt, t):
        tl = T.w(3, 3)
        g = K.back_out(K.seg(t, tl, tl + 0.5))
        S.lens.scale = (max(g, 0.02),) * 3
        S.lens.location = (X0 * (1 - max(g, 0.02)), 0, 0)
        for k, r in enumerate(S.br):
            K.hide(r, t < tl + 0.5 + 0.08 * k)
        K.cam_orbit((2.0, 0, 0.0), 13.0, -2 + 6 * u, 6, 28)
    add(T.l0(3), b2, a2, "lens", LAB)

    # ---------------- the solid lens a lighthouse would need: heavy, absorbs, cracks ----------------
    def b3(S):
        K.box("floor", (0, 0, -3.2), (40, 40, 0.4), "wood")
        S.big = K.poly_prism("big", [(x * 1.6 - 0.6, z * 1.25 - 0.2) for x, z in lens_poly()], 1.4, "glass")
        S.kid = K.Bean("kid", (-1.3, -1.8, -3.0), body="orange", h=1.1, rot=-0.6)
        S.cracks = []
        for k, (x, z, a) in enumerate(((2.9, 0.9, 0.5), (2.6, -1.1, -0.7), (2.0, 1.9, 1.0), (2.2, -2.1, -1.2))):
            pts = [(x, z), (x + 0.4 * math.cos(a), z + 0.4 * math.sin(a)), (x + 0.6 * math.cos(a - 0.6), z + 0.7 * math.sin(a + 0.3))]
            S.cracks.append(K.join([K.cyl_between("ck%d_%d" % (k, j), (p[0], -0.75, p[1]), (q[0], -0.75, q[1]), 0.04, "ink")
                                    for j, (p, q) in enumerate(zip(pts[:-1], pts[1:]))], "ck%d" % k))
        S.dim = [ray("d%d" % k, [(4.4, z), (8.0, z)], "orange", r=0.03) for k, z in enumerate((-1.4, 0.0, 1.4))]
        S.anchors.update(big=(1.6, 0, 2.8), kid=(-1.3, -1.8, -1.2))

    def a3(S, u, lt, t):
        S.kid.pose(t, arms=(1.1, 1.1), brow=0.9, mouth=0.8, look=(0.6, 0.2))
        for k, c in enumerate(S.cracks):
            K.hide(c, t < T.w(5, 4) + 0.15 * k)
        for r in S.dim:
            K.hide(r, t < T.w(5, 2))
        shake = 0.04 * math.sin(40 * t) if t >= T.w(5, 4) else 0.0
        S.big.location = (shake, 0, 0)
        K.cam_orbit((0.9, 0, -0.6), 18.5, -14 + 10 * u, 8, 28)
    add(T.l0(4), b3, a3, "heavy", LAB)

    # ---------------- Fresnel, then the light bends only at the surfaces ----------------
    def b4(S):
        b2(S)
        S.fr = K.Bean("fresnel", (-1.5, -1.2, -2.0), body="navy", h=1.3, rot=-0.5)
        S.marks = []
        for k, z in enumerate((-1.2, 0.6)):
            ze = z * 0.98
            S.marks.append(K.sphere("mk%d" % k, (X0, YR - 0.05, ze), 0.13, "pink", seg=12, rings=8))
            S.marks.append(K.sphere("mk%db" % k, (X0 + thick(ze), YR - 0.05, ze), 0.13, "pink", seg=12, rings=8))
        S.anchors.update(fr=(-1.5, -1.2, 0.2), surf=(X0 + thick(0.6), 0, 1.4), inside=(X0 + 0.45, 0, -0.3))

    def a4(S, u, lt, t):
        S.lens.scale = (1, 1, 1)
        S.lens.location = (0, 0, 0)
        K.hide(S.fr.root, t >= T.l0(7))
        S.fr.pose(t, arms=(0.3, 0.9 if t >= T.w(6, 4) else 0.3), brow=0.5, mouth=0.4)
        for k, r in enumerate(S.br):
            K.hide(r, t >= T.l0(7) and k not in (1, 4))
        for m in S.marks:
            K.hide(m, t < T.w(7, 3))
        if t < T.l0(7):
            K.cam_orbit((0.3, 0, -0.2), 15.0, -10 + 6 * K.seg(t, T.l0(6), T.l1(6)), 6, 28)
        else:
            K.cam_path(K.seg(t, T.l0(7), T.w(7, 4)), P((1.6, 0, 0.0), 13.0, -2, 4, 28), P((1.9, 0, 0.0), 8.5, 0, 2, 28))
    add(T.l0(6), b4, a4, "bend", LAB)

    # ---------------- cut into rings; remove the glass that does nothing ----------------
    def band_pieces(k):
        """(cap, dead) polygons of ring band k for the upper half (z >= 0); mirror for the lower half."""
        z0, z1 = ZB[k], ZB[k + 1]
        n = 8
        curve = [(X0 + thick(z0 + (z1 - z0) * j / n), z0 + (z1 - z0) * j / n) for j in range(n + 1)]
        xo = X0 + thick(z1)
        cap = [(xo, z0)] + curve[:-1] + [(xo, z1)] if k < len(ZB) - 2 else [(xo, z0)] + curve
        dead = [(X0, z0), (xo, z0), (xo, z1), (X0, z1)]
        return cap, dead, thick(z1)

    def b5(S):
        lamp(S)
        S.whole = K.poly_prism("whole", lens_poly(), DEPTH, "glass")
        S.caps, S.deads, S.shift = [], [], []
        for k in range(len(ZB) - 1):
            cap, dead, tz = band_pieces(k)
            for sd in (1, -1):
                c = K.poly_prism("cap%d_%d" % (k, sd), [(x, sd * z) for x, z in (cap if sd > 0 else cap[::-1])], DEPTH, "glass")
                d = K.poly_prism("dead%d_%d" % (k, sd), [(x, sd * z) for x, z in (dead if sd > 0 else dead[::-1])],
                                 DEPTH, "blue")
                S.caps.append(c)
                S.deads.append(d)
                S.shift.append(tz - BASE)
        S.base = K.box("fbase", (X0 + BASE / 2, 0, 0), (BASE, DEPTH, 2 * H), "glass")
        S.thin_rays = beam_rays(S, "t", ZR)
        S.anchors.update(lens=(X0 + 0.6, 0, H + 0.5), gone=(X0 + 1.2, 0, -H - 0.5))

    def a5(S, u, lt, t):
        tc, tr, tf = T.w(8, 3), T.w(8, 4), T.w(8, 5)
        cut = t >= tc
        K.hide(S.whole, cut)
        for c in S.caps:
            K.hide(c, not cut)
        g = K.ease(K.seg(t, tr, tf + 0.6))
        for k, (c, d) in enumerate(zip(S.caps, S.deads)):
            K.hide(d, not cut or g >= 1.0)
            d.location = (0, -3.0 * g, -0.2 * g)
            c.location = (-S.shift[k] * K.ease(K.seg(t, tf + 0.6, tf + 1.4)), 0, 0)
        K.hide(S.base, t < tf + 1.4)
        for k, r in enumerate(S.thin_rays):
            K.hide(r, t < T.w(9, 3) + 0.08 * k)
        z = K.seg(t, T.l0(8), T.l1(9))
        K.cam_orbit((1.8, 0, 0.0), 11.5 - 1.0 * z, -18 + 16 * z, 8, 28)
    add(T.l0(8), b5, a5, "rings", LAB)

    # ---------------- prisms above and below catch the escaping rays ----------------
    PZ = [(2.75, 0.62), (3.35, 0.74), (3.95, 0.86)]          # (height of prism centre, steepness)

    def b6(S):
        lamp(S)
        S.thin = []
        for k in range(len(ZB) - 1):
            cap, dead, tz = band_pieces(k)
            for sd in (1, -1):
                pts = [(x - (tz - BASE), sd * z) for x, z in (cap if sd > 0 else cap[::-1])]
                S.thin.append(K.poly_prism("fc%d_%d" % (k, sd), pts, DEPTH, "glass"))
        K.box("fbase", (X0 + BASE / 2, 0, 0), (BASE, DEPTH, 2 * H), "glass")
        S.prisms, S.esc, S.refl = [], [], []
        for k, (zc, _) in enumerate(PZ):
            for sd in (1, -1):
                xp = X0 + 0.25 + 0.15 * k
                tri = [(xp - 0.35, sd * (zc - 0.28)), (xp + 0.35, sd * (zc - 0.28)), (xp - 0.1, sd * (zc + 0.3))]
                if sd < 0:
                    tri = tri[::-1]
                S.prisms.append(K.poly_prism("pr%d_%d" % (k, sd), tri, DEPTH, "glass"))
                a = math.atan2(zc, xp)
                p0 = (0.38 * math.cos(a), sd * 0.38 * math.sin(a))
                hit = (xp - 0.05, sd * zc)
                S.esc.append(ray("e%d_%d" % (k, sd), [p0, (5.0 * math.cos(a), sd * 5.0 * math.sin(a))], "red"))
                S.refl.append(ray("f%d_%d" % (k, sd), [p0, hit, (6.5, sd * zc)], "yellow"))
        S.main = beam_rays(S, "m", ZR)
        S.anchors.update(prism=(X0 + 0.5, 0, 4.6), beam=(5.0, 0, 0.0))

    def a6(S, u, lt, t):
        tp = T.w(10, 3)
        for k, p in enumerate(S.prisms):
            v = K.back_out(K.seg(t, tp + 0.07 * k, tp + 0.07 * k + 0.4))
            K.hide(p, v <= 0)
            p.scale = (max(v, 0.02),) * 3
            cx = X0 + 0.25 + 0.15 * (k // 2)
            cz = (1 if k % 2 == 0 else -1) * PZ[k // 2][0]
            p.location = (cx * (1 - max(v, 0.02)), 0, cz * (1 - max(v, 0.02)))
        tr = T.w(10, 5)
        for k, (e, f) in enumerate(zip(S.esc, S.refl)):
            K.hide(e, t >= tr + 0.05 * k)
            K.hide(f, t < tr + 0.05 * k)
        K.cam_orbit((2.6, 0, 0.0), 15.0, -6 + 10 * u, 4, 28)
    add(T.l0(10), b6, a6, "prisms", LAB)

    # ---------------- the lens panels turn around the lamp: flashes ----------------
    def b7(S):
        K.cyl("floor", (0, 0, -2.2), 4.0, 0.3, "dark", verts=40)
        S.lamp = K.sphere("lamp", (0, 0, 0), 0.45, "yellow", seg=20, rings=12)
        S.drum = K.empty("drum", (0, 0, 0))
        for k in range(4):
            a = math.pi / 2 * k
            pan = K.empty("pan%d" % k, (1.5 * math.cos(a), 1.5 * math.sin(a), 0), parent=S.drum, rot=(0, 0, a))
            K.box("pf%d" % k, (0, 0, 0), (0.12, 2.0, 3.0), "glass", parent=pan)
            for j, rr in enumerate((0.35, 0.65, 0.92)):
                K.torus("pt%d_%d" % (k, j), (0.08, 0, 0), rr, 0.05, "teal", parent=pan, rot=(0, math.pi / 2, 0),
                        seg=32, rseg=6)
            for sd in (1, -1):
                K.box("pp%d_%d" % (k, sd), (-0.15, 0, sd * 1.85), (0.5, 2.0, 0.5), "glass", parent=pan)
            K.cyl("pb%d" % k, (9.5, 0, 0), 1.0, 16.0, "yellow", rot=(0, math.pi / 2, 0), parent=pan, r2=0.9, verts=16)
        S.anchors.update(drum=(0, 0, 2.6))

    def a7(S, u, lt, t):
        S.drum.rotation_euler = (0, 0, 0.9 * t)
        K.cam_orbit((0.0, 0, 0.4), 13.5, 20 + 8 * u, 18, 28)
    add(T.l0(12), b7, a7, "turn", LAB)

    def b8(S):
        b0(S)
        S.sailor = K.Bean("sailor", (-14.0, 12.4, 1.3), body="white", h=1.3, hat="cap", rot=math.radians(49))

    def a8(S, u, lt, t):
        S.beam.rotation_euler = (0, 0, 0.6 + 1.7 * t)
        S.ship.location = (-16, 14, 0.12 * math.sin(2 * t))
        S.sailor.root.location = (-14.0, 12.4, 1.3 + 0.12 * math.sin(2 * t))
        S.sailor.pose(t, arms=(0.4, 0.9), brow=0.6, mouth=0.4)
        K.cam_look((-28.0, 30.0, 5.0), (-4.0, 3.0, 7.5), 28)
    add(T.l0(13), b8, a8, "sailor", NIGHT)

    # ---------------- far: thirty kilometres and more ----------------
    def a9(S, u, lt, t):
        S.beam.rotation_euler = (0, 0, 2.3 + 0.35 * math.sin(1.2 * t))
        S.ship.location = (-16, 14, 0.12 * math.sin(2 * t))
        K.hide(S.sailor.root, True)
        K.cam_orbit((-8.0, 7.0, 4.0), 55.0 + 35.0 * u, -48 + 10 * u, 14, 28)
    add(T.l0(14), b8, a9, "far", NIGHT)

    # ---------------- teaser: a rope pen ----------------
    def bt(S):
        K.box("ground", (0, 0, -0.3), (200, 200, 0.6), "grass")
        n = 16
        for k in range(n):
            a = 2 * math.pi * k / n
            K.cyl("post%d" % k, (4.2 * math.cos(a), 4.2 * math.sin(a), 0.5), 0.09, 1.0, "wood_d")
        K.torus("rope", (0, 0, 0.8), 4.2, 0.05, "wood", seg=48, rseg=6)
        S.sh = [PR.Quad("sh%d" % k, "sheep", loc=(1.8 * math.cos(2.1 * k), 1.8 * math.sin(2.1 * k), 0), rot=1.3 * k, s=0.55)
                for k in range(4)]
        S.anchors.update(pen=(0, 0, 2.0))

    def at(S, u, lt, t):
        for k, q in enumerate(S.sh):
            q.walk(t + 0.4 * k, speed=0.0, head=0.2)
        K.cam_orbit((0, 0, 0.0), 15.0, -20 + 25 * u, 48, 28)
    add(T.w(15, 4), bt, at, "teaser", DAY)
    return L


# ============================ graphics ============================
def overlays(T):
    O = []
    def add(**k):
        O.append(k)
    Y_, W_, G_, R, B = (255, 221, 51), (255, 255, 255), (120, 230, 120), (255, 110, 90), (120, 200, 255)
    add(type="text", t0=0.0, t1=T.w(0, 3), text="كيف يصل بعيدا؟", x=0.5, y=0.12, size=120, fill=Y_)
    add(type="emoji", t0=T.w(0, 5), t1=T.l1(0) + 0.1, code="1f6a2", anchor="ship", dy=-80, size=120)
    add(type="card", t0=T.w(1, 5), t1=T.l1(1) + 0.1, text="في كل اتجاه", x=0.5, y=0.13, size=105, bg=Y_)
    add(type="card", t0=T.w(2, 3), t1=T.l1(2) + 0.1, text="يضيع", x=0.5, y=0.13, size=120, bg=R)
    add(type="card", t0=T.w(3, 3), t1=T.l1(3) + 0.1, text="العدسة", anchor="lens", dy=-60, size=100, bg=W_)
    add(type="emoji", t0=T.w(3, 6), t1=T.l1(3) + 0.1, code="1f30a", anchor="beam", dy=-80, size=120)
    add(type="card", t0=T.w(4, 3), t1=T.l1(4) + 0.1, text="تزن الكثير", x=0.5, y=0.13, size=110, bg=Y_)
    add(type="card", t0=T.w(5, 2), t1=T.w(5, 4), text="يمتص الضوء", x=0.5, y=0.13, size=105, bg=W_)
    add(type="card", t0=T.w(5, 4), t1=T.l1(5) + 0.1, text="يتشقق", x=0.5, y=0.13, size=120, bg=R)
    add(type="card", t0=T.w(6, 3), t1=T.l1(6) + 0.1, text="فرينل", anchor="fr", dy=-120, size=110, bg=Y_)
    add(type="card", t0=T.w(7, 3), t1=T.w(7, 5), text="سطح العدسة", x=0.5, y=0.13, size=105, bg=G_)
    add(type="card", t0=T.w(7, 5), t1=T.l1(7) + 0.1, text="لا في داخلها", x=0.5, y=0.13, size=105, bg=W_)
    add(type="card", t0=T.w(8, 3), t1=T.w(8, 5), text="حلقات", x=0.5, y=0.13, size=120, bg=Y_)
    add(type="emoji", t0=T.w(8, 5), t1=T.l1(8) + 0.1, code="274c", anchor="gone", size=120)
    add(type="card", t0=T.w(9, 1), t1=T.l1(9) + 0.1, text="رقيقة", x=0.5, y=0.13, size=120, bg=G_)
    add(type="card", t0=T.w(10, 3), t1=T.l1(10) + 0.1, text="مواشير", anchor="prism", dy=-40, size=105, bg=W_)
    add(type="card", t0=T.w(11, 4), t1=T.l1(11) + 0.1, text="شعاع المنار", x=0.5, y=0.13, size=105, bg=Y_)
    add(type="emoji", t0=T.w(12, 1), t1=T.l1(12) + 0.1, code="1f504", x=0.5, y=0.13, size=130)
    add(type="card", t0=T.w(12, 6), t1=T.l1(12) + 0.1, text="ومضات", anchor="drum", dy=-60, size=110, bg=Y_)
    add(type="emoji", t0=T.w(13, 4), t1=T.l1(13) + 0.1, code="1f440", x=0.5, y=0.13, size=130)
    add(type="card", t0=T.w(14, 5), t1=T.l1(14) + 0.1, text="ثلاثين كيلومترا", x=0.5, y=0.13, size=105, bg=G_)
    add(type="card", t0=T.l0(15), t1=T.w(15, 4), text="تابعنا", x=0.42, y=0.14, size=110, bg=Y_)
    add(type="emoji", t0=T.l0(15) + 0.1, t1=T.w(15, 4), code="1f514", x=0.75, y=0.14, size=140, rot=10)
    add(type="card", t0=T.w(15, 4), t1=T.l1(15) + 0.6, text="غدا: أكبر حظيرة", x=0.5, y=0.14, size=110, bg=W_)
    return O


def sfx(T):
    return [("whoosh", 0.1), ("pop", T.w(0, 5)), ("fizz", T.w(1, 2), -8), ("groan", T.w(2, 0), -10),
            ("ding", T.w(3, 3)), ("thud", T.w(4, 3), -4), ("clang", T.w(5, 4), -6), ("sting", T.w(6, 3), -6),
            ("pop", T.w(7, 3)), ("whoosh", T.w(8, 3), -6), ("whoosh", T.w(8, 5), -8), ("ding", T.w(9, 1)),
            ("pop", T.w(10, 3)), ("ding", T.w(10, 5)), ("riser", T.l0(11), -10), ("whoosh", T.w(12, 1), -8),
            ("tick", T.w(12, 6)), ("tick", T.w(12, 6) + 0.35), ("tick", T.w(12, 6) + 0.7), ("pop", T.w(13, 4)),
            ("ding", T.w(14, 5)), ("ding", T.l0(15)), ("whoosh", T.w(15, 4), -6)]


def music_cues(T):
    return [(0.0, "Life_of_Riley.mp3", None, 0.0)]


def music_moves(T):
    """one track: muffled while the heavy lens cracks; a stop before Fresnel's idea; lift on the beam."""
    return [("muffle", T.l0(4), T.l1(5)), ("cut", T.l1(5), T.l0(6)), ("lift", T.l0(11), T.l1(11))]
