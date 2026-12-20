"""FS-H020 «كيف أغرقوا نفقا في قاع البحر» — the Øresund immersed tunnel (Denmark-Sweden, opened 2000).

The tunnel was not bored: 20 tunnel elements (each about 176 m long, longer than a football pitch) were cast on
land, sealed at both ends with temporary bulkheads so they float, towed out by tugs, ballasted with water tanks
and lowered into a trench dredged in the seabed. Each new element is pulled against the last one; a rubber
(Gina) gasket on its end makes the first seal; then the water trapped between the two bulkheads is pumped out,
and the sea's pressure on the free end presses the element home and squeezes the gasket tight. The bulkheads are
removed and the trench is backfilled with rock. Cars and trains run through it under the ships.
"""
import math

try:
    import kit3d as K
    import props as PR  # noqa: F401
except ImportError:      # post.py imports this file outside Blender
    K = PR = None

HIGHLIGHT = ["يحفر", "أغرق", "أورسوند", "عشرين", "ملعب", "بجدارين", "تطفو", "القوارب", "خندقا", "فنزلت",
             "المطاط", "يفرغون", "فيضغطها", "البحر", "بالصخور", "السيارات", "الأرز"]

P = lambda target, dist, yaw, pitch, lens=30: dict(target=target, dist=dist, yaw=yaw, pitch=pitch, lens=lens)
SKY = {"bg": "grad:7fc8ff:ffe6b8", "clouds": True, "sun": (0.5, -0.6, 0.6)}
ROOM = {"bg": "grad:ffe2a8:f2b6c8", "clouds": False, "vignette": 0.25}
INSIDE = {"bg": "grad:1a2a4a:3a5a8a", "clouds": False, "vignette": 0.3}

EL, EW, EH = 14.0, 6.0, 3.4          # tunnel element (scaled: 1 unit ~ 12.5 m)
ZS = 12.0                            # sea surface above the trench floor (z=0)


def under(y0=-3.8, holes=()):
    """look: blue sea from the cut plane y0 backwards (the camera looks in from the dry front)."""
    return {"bg": "grad:7fc8ff:ffe6b8", "clouds": True, "sun": (0.5, -0.6, 0.6),
            "water": {"box": [-200, 200, y0, 200, -6.0, ZS], "holes": list(holes), "k": 24.0, "kd": 60.0}}


def seabed(S, trench=True):
    K.PAL.update(bed=(0.84, 0.74, 0.52), gravel=(0.62, 0.60, 0.58))
    K.box("bed", (0, 28.2, -3.0), (400, 64, 6.0), "bed")
    if trench:
        K.box("bank", (0, 4.6 + 13.0, 1.6), (400, 26.0, 3.2), "bed")
        K.box("gravel", (0, 0.5, 0.1), (400, 8.0, 0.2), "gravel")


def element(name, loc, bulk=True, gasket=False):
    """one tunnel element, a closed box with red bulkheads (temporary end walls)."""
    K.PAL.update(elem=(0.78, 0.80, 0.84), bulk=(0.92, 0.22, 0.22), rubber=(0.08, 0.08, 0.1))
    root = K.empty(name, loc)
    K.box(name + "_b", (0, 0, EH / 2), (EL, EW, EH), "elem", parent=root)
    parts = {"root": root, "bk": []}
    if bulk:
        for sd in (-1, 1):
            parts["bk"].append(K.box(name + "_bk%d" % (sd > 0), (sd * (EL / 2 + 0.06), 0, EH / 2), (0.12, EW - 0.4, EH - 0.4),
                                     "bulk", parent=root))
    if gasket:
        parts["gk"] = K.box(name + "_gk", (-EL / 2 - 0.2, 0, EH / 2), (0.4, EW + 0.1, EH + 0.1), "rubber", parent=root)
        K.box(name + "_gkh", (-EL / 2 - 0.2, 0, EH / 2), (0.5, EW - 0.5, EH - 0.5), "elem", parent=root)
    return parts


def tug(name, loc, rot=0.0):
    r = K.empty(name, loc, rot=(0, 0, rot))
    K.box(name + "_h", (0, 0, 0.35), (3.2, 1.4, 1.0), "red", parent=r)
    K.box(name + "_c", (-0.4, 0, 1.2), (1.3, 1.1, 0.8), "white", parent=r)
    K.cyl(name + "_f", (-0.4, 0, 1.9), 0.22, 0.6, "dark", parent=r)
    return r


TUBES = {"railA": -2.1, "railB": -0.8, "roadC": 0.95, "roadD": 2.2}


def section(name, loc, length):
    """the finished tunnel seen end-on: two rail tubes, a service gallery, two road tubes (one object)."""
    K.PAL.update(elem=(0.78, 0.80, 0.84))
    h, slab = EH, 0.4
    x0, y0, z0 = loc
    parts = [K.box(name + "_top", (x0, y0, z0 + h - slab / 2), (length, EW, slab), "elem"),
             K.box(name + "_bot", (x0, y0, z0 + slab / 2), (length, EW, slab), "elem")]
    for i, (y, w) in enumerate(((-2.85, 0.3), (-1.45, 0.2), (-0.25, 0.1), (0.25, 0.1), (1.6, 0.2), (2.85, 0.3))):
        parts.append(K.box(name + "_w%d" % i, (x0, y0 + y, z0 + h / 2), (length, w, h), "elem"))
    return K.join(parts, name)


def shots(T):
    L = []
    add = lambda t0, b, a, name, lk: L.append(dict(t0=t0, build=b, anim=a, name=name, look=lk))

    # hook: cut-away of the sea, an element going down into the trench next to the laid ones
    def bh(S):
        seabed(S)
        S.laid = [element("lay%d" % k, (-EL * (k + 1) - 0.3 * k, 0, 0.2), bulk=False) for k in range(2)]
        S.e = element("new", (0.6, 0, 6.0))
        S.pont = K.box("pont", (0.6, 0, ZS + 0.4), (10, 3.0, 0.8), "yellow")
        S.cab = [K.cyl_between("cb%d" % k, (0.6 + 3.5 * s, 0, ZS), (0.6 + 3.5 * s, 0, 6.0 + EH), 0.05, "dark")
                 for k, s in enumerate((-1, 1))]

    def ah(S, u, lt, t):
        z = 6.0 - 5.8 * K.ease(K.seg(t, 0.0, T.l1(0)))
        S.e["root"].location = (0.6, 0, z)
        for k, (c, s) in enumerate(zip(S.cab, (-1, 1))):
            c.scale = (1, 1, max(0.05, (ZS - (z + EH)) / (ZS - 6.0 - EH)))
        K.cam_orbit((-5.0, 2.0, 3.0), 44.0 - 4.0 * u, -34 + 8 * u, 22, 28)
        return under()
    add(0.0, bh, ah, "hook", under())

    # where: Denmark, Sweden, the strait
    def bm(S):
        K.PAL.update(land=(0.55, 0.78, 0.38))
        K.box("strait", (0, 0, -0.4), (300, 300, 0.6), "water")
        K.box("dk", (0, -24.0, 0.0), (80, 16, 1.2), "land")
        K.box("se", (0, 25.0, 0.0), (80, 14, 1.2), "land")
        K.box("isl", (0, -4.0, 0.0), (2.6, 6.0, 0.8), "land")
        S.tun = K.box("tun", (0, -11.5, -0.05), (0.9, 9.0, 0.12), "navy")
        for k in range(8):
            K.cyl("pier%d" % k, (0, -0.4 + 2.4 * k, 0.6), 0.18, 1.6, "white")
        K.box("deck", (0, 8.0, 1.45), (1.0, 20.0, 0.25), "white")
        S.anchors.update(dkA=(-6, -21, 1.0), seA=(-6, 22, 1.0), tun=(0, -11.5, 0.5))

    def am(S, u, lt, t):
        K.hide(S.tun, (t // 0.25) % 2 == 0 and t < T.l1(1))
        K.cam_orbit((0, 0.5, 0), 56.0 - 4.0 * u, 0, 78, 28)
    add(T.l0(1), bm, am, "map", SKY)

    # the casting yard on land: twenty pieces, each longer than a football pitch, sealed and floated
    def by(S):
        K.PAL.update(pitch=(0.35, 0.78, 0.35), lines=(1, 1, 1))
        K.box("yard", (0, 0, -0.3), (200, 200, 0.6), "sand")
        K.box("dock", (0, 4.0, -1.2), (80, 12, 0.2), "conc_d")
        S.es = [element("y%d" % k, (-22.5 + 15.0 * k, 4.0, -1.1)) for k in range(4)]
        S.pitch = K.empty("pitch", (-22.5, -4.0, 0.02))
        K.box("pt", (0, 0, 0), (8.4, 5.4, 0.04), "pitch", parent=S.pitch)
        K.box("pl", (0, 0, 0.03), (0.08, 5.4, 0.02), "lines", parent=S.pitch)
        K.torus("pc", (0, 0, 0.03), 0.8, 0.04, "lines", parent=S.pitch, seg=24, rseg=4)
        S.anchors.update(pitchA=(-22.5, -4.0, 1.0), el0=(-22.5, 4.0, 3.0))

    def ay(S, u, lt, t):
        n_show = 1 + int(3 * K.seg(t, T.w(2, 1), T.w(2, 3)))
        for k, e in enumerate(S.es):
            K.hide(e["root"], k >= n_show)
            for b in e["bk"]:
                K.hide(b, t < T.w(4, 2) + 0.2 * k)
        K.hide(S.pitch, t < T.l0(3))
        lvl = -1.2 + 2.6 * K.ease(K.seg(t, T.l0(5), T.w(5, 4)))           # the dock floods
        fl = 1.4 * K.ease(K.seg(t, T.w(5, 4), T.l1(5)))                  # and the pieces float up
        for k, e in enumerate(S.es):
            e["root"].location = (-22.5 + 15.0 * k, 4.0, -1.1 + fl)
        if t < T.l0(3):
            K.cam_orbit((-10.0, 4.0, 0.0), 50.0, -62 + 8 * K.seg(t, T.l0(2), T.l0(3)), 36, 28)
        elif t < T.l0(5):
            K.cam_orbit((-22.5, 0.5, 0.5), 26.0, -14 + 6 * K.seg(t, T.l0(3), T.l0(5)), 52, 28)
        else:
            K.cam_orbit((-15.0, 4.0, 0.5), 40.0, -58 + 8 * K.seg(t, T.l0(5), T.l1(5)), 24, 28)
        return {"water": {"box": [-40, 40, -2.0, 10.0, -1.2, lvl], "k": 6.0, "kd": 10.0, "amin": 0.35}} if lvl > -1.15 else None
    add(T.l0(2), by, ay, "yard", SKY)

    # towing out to sea
    def bw(S):
        K.box("sea", (0, 0, -0.5), (400, 400, 1.0), "water")
        S.e = element("tw", (0, 0, -1.6))
        S.tugs = [tug("tg%d" % k, (0, 0, 0)) for k in range(3)]
        S.ropes = [K.cyl_between("rp%d" % k, (0, 0, 0), (0, 0, 1), 0.04, "dark") for k in range(3)]

    def aw(S, u, lt, t):
        x = -6.0 + 10.0 * u
        S.e["root"].location = (x, 0, -1.6 + 0.08 * math.sin(2 * t))
        spots = [(EL / 2 + 6.0, -2.5, -0.2), (EL / 2 + 6.0, 2.5, 0.2), (-EL / 2 - 5.0, 0.0, math.pi)]
        for k, (tg, rp, (dx, dy, rot)) in enumerate(zip(S.tugs, S.ropes, spots)):
            p = (x + dx, dy, 0.05 * math.sin(3 * t + k))
            tg.location = p
            tg.rotation_euler = (0, 0, rot)
            a = (x + (EL / 2 if dx > 0 else -EL / 2), 0.0, 0.3)
            b = (p[0] - 1.6 * math.cos(rot), p[1] - 1.6 * math.sin(rot), 0.6)
            d = [b[i] - a[i] for i in range(3)]
            Ln = math.sqrt(sum(c * c for c in d))
            rp.location = a
            rp.rotation_euler = (-math.atan2(d[1], math.hypot(d[0], d[2])), math.atan2(d[0], d[2]), 0)
            rp.scale = (1, 1, Ln)
        K.cam_orbit((x, 0, 0), 48.0, -64 + 10 * u, 28, 28)
    add(T.l0(6), bw, aw, "tow", SKY)

    # the trench, and down it goes (ballast tanks fill)
    def bd(S):
        seabed(S)
        S.laid = [element("ld%d" % k, (-EL * (k + 1) - 0.3 * k, 0, 0.2), bulk=False) for k in range(2)]
        S.e = element("dn", (0.4, 0, ZS - EH + 0.6))
        S.tank = [K.box("tk%d" % (s > 0), (s * 4.5, -EW / 2 - 0.04, 0.4), (3.0, 0.06, 0.1), "water", parent=S.e["root"])
                  for s in (-1, 1)]

    def ad(S, u, lt, t):
        f = K.seg(t, T.w(8, 1), T.w(8, 4))
        for k, tk in enumerate(S.tank):
            tk.location = (tk.location[0], tk.location[1], 0.2 + 1.2 * f)
            tk.scale = (1, 1, 1.0 + 24.0 * f)
        z = (ZS - EH + 0.6) - (ZS - EH + 0.4) * K.ease(K.seg(t, T.w(8, 4), T.l1(8)))
        S.e["root"].location = (0.4, 0, z)
        K.hide(S.e["root"], t < T.l0(8))
        if t < T.l0(8):
            K.cam_orbit((-4.0, 2.0, 2.0), 38.0, -30 + 8 * K.seg(t, T.l0(7), T.l0(8)), 24, 28)
        else:
            K.cam_orbit((-3.0, 2.0, 4.0), 42.0, -24 - 8 * K.seg(t, T.l0(8), T.l1(8)), 20, 28)
        return under()
    add(T.l0(7), bd, ad, "trench", under())

    # the joint: gasket, pump out the water between the bulkheads, the sea presses it home
    def bj(S):
        seabed(S)
        S.old = element("old", (-EL / 2 - 0.9, 0, 0.2))
        S.new = element("nw", (EL / 2 + 3.0, 0, 0.2), gasket=True)
        S.gap = K.box("gap", (0, 0, 0.2 + EH / 2), (1.0, EW - 0.6, EH - 0.6), "water")
        S.arrows = [PR.arrow3d("pa%d" % k, (EL + 9.0, -EW / 2 - 0.3, 0.8 + 0.9 * k), (EL + 5.0, -EW / 2 - 0.3, 0.8 + 0.9 * k),
                               "yellow", r=0.16, head=0.6) for k in range(3)]
        S.pull = PR.arrow3d("pull", (EL / 2 + 1.5, -EW / 2 - 0.3, EH + 0.9), (EL / 2 - 1.5, -EW / 2 - 0.3, EH + 0.9), "white", r=0.12)
        S.anchors.update(gk=(0.2, -EW / 2, EH + 0.6), gapA=(0.2, -EW / 2, EH / 2 + 0.2), sea=(EL + 7.0, -EW / 2, 3.6))

    def aj(S, u, lt, t):
        push = K.ease(K.seg(t, T.w(10, 0), T.w(10, 2)))                     # pulled until the gasket touches
        squeeze = K.ease(K.seg(t, T.w(12, 0), T.w(12, 3)))                  # the sea presses it home
        x = EL / 2 + 3.0 - 2.4 * push - 0.35 * squeeze
        S.new["root"].location = (x, 0, 0.2)
        S.new["gk"].scale = (1.0 - 0.6 * squeeze, 1, 1)
        S.new["gk"].location = (-EL / 2 - 0.2 + 0.12 * squeeze, 0, EH / 2)
        gl = (x - EL / 2 - 0.4) - (-0.9)                                    # free length between the bulkheads
        drain = K.seg(t, T.w(11, 1), T.w(11, 4))
        S.gap.location = (-0.9 + gl / 2, 0, 0.2 + EH / 2 - (EH - 0.6) * drain / 2)
        S.gap.scale = (max(0.05, gl), 1, max(0.02, 1.0 - drain))
        K.hide(S.gap, t < T.w(10, 2) or drain >= 0.99)
        for k, a in enumerate(S.arrows):
            K.hide(a, not (T.w(12, 0) <= t < T.l1(13) + 0.2))
            a.location = (-0.6 * squeeze * math.sin(math.pi * K.seg(t, T.w(12, 0), T.w(12, 0) + 0.6)), 0, 0)
        K.hide(S.pull, not (T.w(10, 0) <= t < T.w(10, 3)))
        if t < T.l0(13):
            K.cam_orbit((1.5, 0, 1.8), 21.0, -16 + 10 * K.seg(t, T.l0(9), T.l0(13)), 10, 28)
        else:
            K.cam_orbit((5.0, 0, 1.8), 30.0, -10 - 6 * K.seg(t, T.l0(13), T.l1(13)), 10, 28)
        return under(holes=[["b", -EL - 1.0, EL + 4.0, -EW / 2, EW / 2, 0.2, 0.2 + EH]])
    add(T.l0(9), bj, aj, "joint", under())

    # bulkheads out, rock on top
    def bk(S):
        seabed(S)
        S.es = [element("bk%d" % k, (-EL * k - 0.2 * k + EL / 2, 0, 0.2)) for k in range(3)]
        S.rocks = [K.rock("rk%d" % k, ((k * 7.3) % 40 - 26.0, -2.0 + (k * 3.1) % 4.0, 0), 0.5 + 0.2 * (k % 3), seed=k)
                   for k in range(46)]

    def ak(S, u, lt, t):
        for e in S.es:
            for b in e["bk"]:
                K.hide(b, t >= T.w(14, 1))
        for k, r in enumerate(S.rocks):
            g = K.seg(t, T.w(14, 3) + 0.03 * k, T.w(14, 3) + 0.03 * k + 0.6)
            K.hide(r, g <= 0.0)
            x, y = r.location[0], r.location[1]
            r.location = (x, y, EH + 0.6 + 0.35 * (k % 3) + 9.0 * (1 - K.ease_in(g) if g < 1 else 0.0) * (1 - g))
        K.cam_orbit((-6.0, 2.0, 2.5), 40.0, -34 + 8 * u, 24, 28)
        return under(holes=[["b", -60, 60, -EW / 2, EW / 2, 0.2, 0.2 + EH]])
    add(T.l0(14), bk, ak, "cover", under())

    # today: traffic inside, ships above
    def bu(S):
        seabed(S, trench=False)
        K.PAL.update(car1=(0.95, 0.25, 0.25), car2=(0.25, 0.55, 0.95), car3=(1.0, 0.8, 0.15))
        section("sec", (0, 0, 0.2), 60.0)
        S.cars = [K.box("car%d" % k, (0, 0, 0), (1.0, 0.7, 0.55), ("car1", "car2", "car3")[k % 3]) for k in range(10)]
        S.trains = [K.box("train%d" % k, (0, 0, 0), (9.0, 0.8, 1.1), ("white", "yellow")[k]) for k in range(2)]
        S.ship = K.empty("ship", (0, 0, ZS))
        K.box("sh_h", (0, 0, 0.3), (14, 3.6, 1.6), "navy", parent=S.ship)
        K.box("sh_c", (-4, 0, 1.9), (3, 3, 1.8), "white", parent=S.ship)
        for k in range(3):
            K.box("sh_k%d" % k, (1.0 + 3.0 * k, 0, 1.7), (2.6, 3.0, 1.4), ("red", "yellow", "teal")[k], parent=S.ship)

    def au(S, u, lt, t):
        for k, c in enumerate(S.cars):
            lane = "roadC" if k % 2 == 0 else "roadD"
            d = -1 if k % 2 == 0 else 1
            c.location = ((k * 6.0 + d * 9.0 * t) % 60.0 - 28.0, TUBES[lane], 0.9)
        for k, tr in enumerate(S.trains):
            tr.location = (((-1) ** k * 14.0 * t + 25.0 * k) % 70.0 - 30.0, TUBES["railA" if k == 0 else "railB"], 1.15)
        S.ship.location = (8.0 + 6.0 * u, 2.0, ZS)
        K.cam_look((-50.0, -8.0, 5.0), (-29.0, 0.0, 1.6), lens=28)
        return {"bg": "grad:7fc8ff:ffe6b8", "clouds": True, "sun": (0.5, -0.6, 0.6),
                "water": {"box": [-30.2, 200, -200, 200, -6.0, ZS], "k": 24.0, "kd": 60.0,
                          "holes": [["b", -31, 31, -EW / 2 + 0.3, EW / 2 - 0.3, 0.6, 0.2 + EH - 0.4]]}}
    add(T.l0(15), bu, au, "today", under())

    # teaser: rice on a chessboard
    def bt(S):
        K.PAL.update(sq_w=(0.96, 0.9, 0.78), sq_b=(0.45, 0.28, 0.16), rice=(1, 1, 0.97))
        K.box("tbl", (0, 0, -0.4), (40, 40, 0.6), "wood_d")
        for i in range(8):
            for j in range(8):
                K.box("sq%d_%d" % (i, j), (-3.5 + i, -3.5 + j, 0.0), (1.0, 1.0, 0.12), "sq_w" if (i + j) % 2 == 0 else "sq_b")
        S.grains = []
        for n in range(4):
            cnt = 2 ** n
            for g in range(cnt):
                a = 2.4 * g
                S.grains.append((n, K.sphere("gr%d_%d" % (n, g), (-3.5 + n + 0.22 * math.cos(a) * (g > 0), -3.5 + 0.22 * math.sin(a) * (g > 0), 0.12),
                                             0.08, "rice", scale=(1.6, 0.8, 0.7), seg=10, rings=6)))

    def at(S, u, lt, t):
        for n, gr in S.grains:
            K.hide(gr, t < T.w(16, 5) + 0.3 * n)
        K.cam_orbit((-2.0, -2.0, 0.0), 9.0 - u, -30 + 10 * u, 48, 28)
    add(T.w(16, 4), bt, at, "teaser", ROOM)
    return L


# ============================ graphics ============================
def overlays(T):
    O = []
    def add(**k):
        O.append(k)
    Y_, W_, G_, R, B = (255, 221, 51), (255, 255, 255), (120, 230, 120), (255, 110, 90), (120, 200, 255)
    add(type="text", t0=0.0, t1=T.w(0, 4), text="لم يحفر!", x=0.5, y=0.12, size=125, fill=Y_)
    add(type="card", t0=T.w(0, 7), t1=T.l1(0) + 0.1, text="أغرق فيه", x=0.5, y=0.13, size=110, bg=B)
    add(type="card", t0=T.w(1, 2), t1=T.l1(1) + 0.1, text="أورسوند", anchor="tun", dy=-90, size=100, bg=Y_)
    add(type="card", t0=T.w(1, 4), t1=T.l1(1) + 0.1, text="الدنمارك", anchor="dkA", size=85, bg=W_)
    add(type="card", t0=T.w(1, 5), t1=T.l1(1) + 0.1, text="السويد", anchor="seA", size=85, bg=W_)
    add(type="card", t0=T.w(2, 2), t1=T.l1(2) + 0.1, text="20", x=0.5, y=0.13, size=130, bg=W_)
    add(type="card", t0=T.w(3, 4), t1=T.l1(3) + 0.1, text="ملعب كرة القدم", anchor="pitchA", dy=-40, size=85, bg=G_)
    add(type="emoji", t0=T.w(3, 4), t1=T.l1(3) + 0.1, code="26bd", x=0.5, y=0.13, size=130)
    add(type="card", t0=T.w(4, 2), t1=T.l1(4) + 0.1, text="جداران", x=0.5, y=0.13, size=110, bg=R)
    add(type="card", t0=T.w(5, 5), t1=T.l1(5) + 0.1, text="تطفو", x=0.5, y=0.13, size=115, bg=B)
    add(type="emoji", t0=T.w(6, 2), t1=T.l1(6) + 0.1, code="1f6a2", x=0.5, y=0.13, size=140)
    add(type="card", t0=T.w(7, 6), t1=T.l1(7) + 0.1, text="الخندق", x=0.5, y=0.13, size=110, bg=Y_)
    add(type="emoji", t0=T.w(8, 3), t1=T.l1(8) + 0.1, code="2b07_fe0f", x=0.5, y=0.13, size=130)
    add(type="emoji", t0=T.w(9, 0), t1=T.l1(9) + 0.1, code="1f914", x=0.5, y=0.13, size=140)
    add(type="card", t0=T.w(10, 6), t1=T.l1(10) + 0.1, text="حلقة المطاط", anchor="gk", dy=-60, size=90, bg=W_)
    add(type="card", t0=T.w(11, 1), t1=T.l1(11) + 0.1, text="يفرغون الماء", x=0.5, y=0.13, size=100, bg=B)
    add(type="card", t0=T.w(12, 1), t1=T.l1(12) + 0.1, text="ضغط البحر", anchor="sea", dy=-80, size=95, bg=Y_)
    add(type="emoji", t0=T.w(13, 4), t1=T.l1(13) + 0.1, code="1f4aa", x=0.5, y=0.13, size=140)
    add(type="card", t0=T.w(14, 5), t1=T.l1(14) + 0.1, text="الصخور", x=0.5, y=0.13, size=110, bg=W_)
    add(type="emoji", t0=T.w(15, 3), t1=T.l1(15) + 0.1, code="1f697", x=0.36, y=0.13, size=130)
    add(type="emoji", t0=T.w(15, 4), t1=T.l1(15) + 0.1, code="1f686", x=0.64, y=0.13, size=130)
    add(type="card", t0=T.l0(16), t1=T.w(16, 4), text="تابعنا", x=0.42, y=0.14, size=110, bg=Y_)
    add(type="emoji", t0=T.l0(16) + 0.1, t1=T.w(16, 4), code="1f514", x=0.75, y=0.14, size=140, rot=10)
    add(type="card", t0=T.w(16, 4), t1=T.l1(16) + 0.6, text="غدا: الأرز والشطرنج", x=0.5, y=0.14, size=95, bg=W_)
    return O


def sfx(T):
    return [("whoosh", 0.1), ("bubble", 0.4, -8), ("thud", T.l1(0) - 0.2, -6), ("pop", T.w(1, 2)),
            ("pop", T.w(2, 2)), ("ding", T.w(3, 4)), ("clang", T.w(4, 2), -6), ("splash", T.w(5, 4), -8),
            ("whoosh", T.l0(6), -8), ("dig", T.w(7, 5), -8), ("pour", T.w(8, 1), -8), ("bubble", T.w(8, 3), -6),
            ("tick", T.w(9, 0)), ("thud", T.w(10, 2), -6), ("pump", T.w(11, 1), -8), ("boom", T.w(12, 1), -10),
            ("ding", T.w(13, 4)), ("thud", T.w(14, 3), -8), ("thud", T.w(14, 3) + 0.5, -10), ("whoosh", T.w(15, 3), -8),
            ("ding", T.l0(16)), ("pop", T.w(16, 5)), ("pop", T.w(16, 5) + 0.3), ("pop", T.w(16, 5) + 0.6)]


def music_cues(T):
    return [(0.0, "Life_of_Riley.mp3", None, 0.0)]


def music_moves(T):
    """one track: muffled under the sea; a stop before the question of the joint; lifted at 'the sea itself'."""
    return [("muffle", T.l0(7), T.l1(8)), ("cut", T.l1(8), T.l0(9)), ("lift", T.l0(13), T.l1(13))]
