"""FS-H011 «كيف يصنعون قلم الرصاص» — how a pencil is made.

Facts (Encyclopaedia Britannica "pencil"; Staedtler / Faber-Castell factory notes): a "lead" pencil holds no lead; its
core is graphite, a form of carbon; graphite found in Borrowdale (England, 16th century) was taken for a kind of lead
(plumbago, "black lead") and the name stuck; pure graphite is soft and crumbles, so it is ground and mixed with clay and
water (Conté's process, 1795); more clay gives a harder pencil and a lighter line, more graphite a softer, darker one;
the mix is pressed into thin rods and fired in a kiln; two slats of cedar are used: grooves are cut in one, the rods
are laid in, and a second slat is glued on top (the "sandwich"); a machine cuts the sandwich into separate pencils,
which are painted and sharpened.
"""
import math

try:
    import kit3d as K
    import props as PR  # noqa: F401
except ImportError:      # post.py imports this file outside Blender
    K = PR = None

HIGHLIGHT = ["رصاص", "أبدا", "الغرافيت", "الكربون", "ظنوه", "رصاصا", "يتفتت", "بالطين", "والماء", "أصلب", "أفتح",
             "ألين", "وأغمق", "القضبان", "الفرن", "الأرز", "القنوات", "الشطيرة", "الآلة", "منفصلة", "بالألوان",
             "زنبق", "يتضاعف"]

P = lambda target, dist, yaw, pitch, lens=30: dict(target=target, dist=dist, yaw=yaw, pitch=pitch, lens=lens)
DESK = {"bg": "grad:ffe9b0:ffb98a", "clouds": False, "vignette": 0.2}
SHOP = {"bg": "grad:2a2440:6a4a7a", "clouds": False, "vignette": 0.25}
DAY = {"bg": "grad:9fd8ff:ffe6b8", "clouds": True, "sun": (0.5, -0.6, 0.6)}
DARK = {"bg": "grad:120a24:2e1850", "clouds": False, "vignette": 0.4}

if K is not None:
    K.PAL.update({"cedar": (0.93, 0.62, 0.42), "graphite": (0.16, 0.16, 0.20), "mixg": (0.36, 0.33, 0.33),
                  "pad": (0.20, 0.70, 0.30), "petal": (1.0, 0.62, 0.80)})

N = 6                      # pencils per sandwich
PITCH = 0.72               # pencil width
HW = N * PITCH / 2         # half width of a slat
SL = 7.0                   # slat length (along y)
HT = 0.36                  # slat thickness
GR, GD = 0.13, 0.13        # groove half width / depth
RR = 0.11                  # graphite rod radius (drawn a bit thick)
CX = [-HW + PITCH * (k + 0.5) for k in range(N)]
PAINT = ["yellow", "red", "blue", "green", "orange", "purple"]


def hexpts(r):
    return [(r * math.cos(math.pi / 3 * k + math.pi / 6), r * math.sin(math.pi / 3 * k + math.pi / 6)) for k in range(6)]


def slat_profile(top):
    """(x,z) outline of a slat 0..HT high with grooves on its top face (top=True) or its bottom face."""
    if top:
        pts = [(-HW, 0.0), (HW, 0.0), (HW, HT)]
        for cx in reversed(CX):
            pts += [(cx + GR, HT), (cx + GR, HT - GD), (cx - GR, HT - GD), (cx - GR, HT)]
        pts.append((-HW, HT))
    else:
        pts = [(-HW, 0.0)]
        for cx in CX:
            pts += [(cx - GR, 0.0), (cx - GR, GD), (cx + GR, GD), (cx + GR, 0.0)]
        pts += [(HW, 0.0), (HW, HT), (-HW, HT)]
    return pts


def pencil(name, loc, m="yellow", tip=True, length=8.0, r=0.5, parent=None, rot=(0, 0, 0)):
    """A finished pencil along y: painted hex body, wood cone and graphite point at -y, pink eraser at +y."""
    h = K.empty(name, loc, parent=parent, rot=rot)
    K.poly_prism(name + "_b", hexpts(r), length, m, parent=h)
    if tip:
        K.cyl(name + "_t", (0, -length / 2 - 0.6 * r * 2, 0), r * 0.98, 2.4 * r, "cedar", parent=h,
              rot=(math.pi / 2, 0, 0), r2=r * 0.22)
        K.cyl(name + "_c", (0, -length / 2 - 2.62 * r, 0), r * 0.22, 0.5 * r, "graphite", parent=h,
              rot=(math.pi / 2, 0, 0), r2=0.02)
    K.cyl(name + "_e", (0, length / 2 + 0.5 * r, 0), r * 0.98, r, "pink", parent=h, rot=(math.pi / 2, 0, 0))
    return h


def factory(S):
    """slats, rods, sandwich, cut pencils: the factory table (pencils along y, side by side in x)."""
    K.box("table", (0, 0, -0.4), (40, 40, 0.8), "dark")
    S.plain = K.poly_prism("plain", [(-HW, 0), (HW, 0), (HW, HT), (-HW, HT)], SL, "cedar", loc=(0, 0, 0))
    S.grooved = K.poly_prism("grooved", slat_profile(True), SL, "cedar")
    S.lidh = K.empty("lidh", (0, 0, HT))
    S.lid = K.poly_prism("lid", slat_profile(False), SL, "cedar", parent=S.lidh)
    S.rods = []
    for k, cx in enumerate(CX):
        h = K.empty("rodh%d" % k, (cx, 0, HT))
        K.cyl("rod%d" % k, (0, 0, 0), RR, SL - 0.02, "graphite", parent=h, rot=(math.pi / 2, 0, 0), verts=12)
        S.rods.append(h)
    S.cutter = K.empty("cutter", (0, -6, 0.4))
    K.cyl("blade", (0, 0, 0), 0.9, 0.06, "grey", parent=S.cutter, rot=(0, math.pi / 2, 0), verts=28)
    K.cyl("axle", (0, 0, 0), 0.12, 6.0, "dark", parent=S.cutter, rot=(0, math.pi / 2, 0))
    # the separate pencils (raw wood, then painted, then sharpened)
    S.raw, S.paint, S.tips = [], [], []
    for k, cx in enumerate(CX):
        h = K.empty("rawh%d" % k, (cx, 0, HT))
        K.poly_prism("raw%d" % k, hexpts(PITCH / 2 / math.cos(math.pi / 6) * 0.97), SL, "cedar", parent=h,
                     rot=(0, math.pi / 6, 0))
        K.cyl("core%d" % k, (0, 0, 0), RR, SL + 0.04, "graphite", parent=h, rot=(math.pi / 2, 0, 0), verts=12)
        p = K.poly_prism("paint%d" % k, hexpts(PITCH / 2 / math.cos(math.pi / 6) * 1.01), SL - 0.3, PAINT[k],
                         parent=h, rot=(0, math.pi / 6, 0))
        tp = K.empty("tiph%d" % k, (0, -SL / 2, 0), parent=h)
        rr = PITCH / 2
        K.cyl("tipw%d" % k, (0, -0.42, 0), rr * 0.98, 0.84, "cedar", parent=tp, rot=(math.pi / 2, 0, 0), r2=0.1)
        K.cyl("tipc%d" % k, (0, -0.92, 0), 0.1, 0.18, "graphite", parent=tp, rot=(math.pi / 2, 0, 0), r2=0.02)
        S.raw.append(h)
        S.paint.append(p)
        S.tips.append(tp)
    S.anchors.update(grooves=(0, -SL / 2, HT + 0.6), lid=(0, 0, 2.2), table=(0, -SL / 2, 1.6), cut=(0, -2, 1.4))


def factory_state(S, T, t):
    """the whole slat-to-pencil story driven by the voice timeline."""
    lay, glue = T.w(10, 0), T.w(10, 4)
    show_plain = t < T.w(9, 3)
    K.hide(S.plain, not show_plain)
    K.hide(S.grooved, show_plain or t >= T.w(12, 1) + 0.6)
    # the second slat waits up high, then comes down on the glue
    u = K.ease(K.seg(t, glue, glue + 0.9))
    S.lidh.location = (0, 0, HT + 3.0 * (1 - u)) if t < T.l0(12) else (0, 0, HT)
    K.hide(S.lidh, t >= T.w(12, 1) + 0.6 or (T.l0(9) <= t < glue - 0.5))
    if t < T.l0(9):            # line 8: the two plain slats side by side (the lid's grooves face down)
        S.lidh.location = (HW + 0.6, 0, 0)
        S.plain.location = (-HW - 0.6, 0, 0)
    else:
        S.plain.location = (0, 0, 0)
    for k, h in enumerate(S.rods):
        ur = K.ease_out(K.seg(t, lay + 0.12 * k, lay + 0.12 * k + 0.5))
        h.location = (CX[k], 0, HT + 2.4 * (1 - ur))
        K.hide(h, t < lay or t >= T.w(12, 1) + 0.6)
    # the cutter runs along the sandwich, then the pencils come apart
    uc = K.seg(t, T.w(12, 1), T.w(12, 1) + 0.6)
    S.cutter.location = (0, -6 + 12 * uc, HT + 0.3)
    K.hide(S.cutter, not (T.w(12, 0) <= t < T.w(12, 3)))
    sp = K.ease(K.seg(t, T.w(12, 3), T.w(12, 6)))
    for k, h in enumerate(S.raw):
        on = t >= T.w(12, 1) + 0.6
        K.hide(h, not on)
        h.location = (CX[k] * (1 + 0.9 * sp), 0, HT)
        up = K.seg(t, T.w(13, 1) + 0.18 * k, T.w(13, 1) + 0.18 * k + 0.4)
        K.hide(S.paint[k], up <= 0)
        S.paint[k].scale = (1, max(0.02, up), 1)
        ut = K.seg(t, T.w(13, 3) + 0.12 * k, T.w(13, 3) + 0.12 * k + 0.35)
        K.hide(S.tips[k], ut <= 0)
        S.tips[k].scale = (1, max(0.02, K.back_out(ut)), 1)


def shots(T):
    L = []
    add = lambda t0, b, a, name, lk: L.append(dict(t0=t0, build=b, anim=a, name=name, look=lk))

    # 0 hook: a pencil next to a real lead ingot
    def b0(S):
        K.box("desk", (0, 0, -0.3), (30, 30, 0.6), "wood")
        K.box("paper", (0.4, 0.6, 0.01), (5.2, 7.0, 0.02), "white")
        S.pen = pencil("pen", (0.6, 0.2, 0.52), "yellow", rot=(0, 0, 0.25))
        S.ingot = K.box("ingot", (-1.9, -1.8, 0.45), (1.7, 0.9, 0.9), "grey", bevel=0.12)
        S.anchors.update(pen=(0.6, 0.2, 1.6), ingot=(-1.9, -1.8, 1.4))
    def a0(S, u, lt, t):
        K.cam_path(u, P((-0.4, -0.4, 0.6), 15, -22, 36, 28), P((-0.6, -0.6, 0.6), 13, -8, 30, 28))
        S.pen.rotation_euler = (0, 0, 0.25 + 0.06 * math.sin(t * 2))
    add(0.0, b0, a0, "hook", DESK)

    # 1 the pencil split open: a graphite core between two halves of wood
    def b1(S):
        K.box("desk", (0, 0, -0.3), (30, 30, 0.6), "wood")
        r = 0.9
        S.half = K.poly_prism("half", [(-r, 0.0), (r, 0.0), (r, 0.5), (0.24, 0.5), (0.24, 0.3), (-0.24, 0.3),
                                       (-0.24, 0.5), (-r, 0.5)], 10.0, "cedar")
        S.toph = K.empty("toph", (0, 0, 0.5))
        K.poly_prism("tophalf", [(-r, 0.0), (-0.24, 0.0), (-0.24, 0.2), (0.24, 0.2), (0.24, 0.0), (r, 0.0),
                                 (r, 0.5), (-r, 0.5)], 10.0, "yellow", parent=S.toph)
        S.core = K.cyl("core", (0, 0, 0.5), 0.2, 10.02, "graphite", rot=(math.pi / 2, 0, 0), verts=16)
        S.coal = K.empty("coal", (2.6, -2.6, 0.6))
        for k in range(5):
            K.sphere("cc%d" % k, (0.5 * math.cos(k * 1.3), 0.5 * math.sin(k * 1.3), 0.4 * (k % 2)), 0.42, "graphite",
                     parent=S.coal, seg=12, rings=8)
        S.anchors.update(core=(0, -2.0, 0.9), coal=(2.6, -2.6, 1.6))
    def a1(S, u, lt, t):
        K.cam_path(u, P((0.8, -1.2, 0.6), 15, -28, 34, 28), P((0.9, -1.4, 0.6), 13.5, -16, 28, 28))
        up = K.ease(K.seg(t, T.l0(1), T.l0(1) + 0.8))
        S.toph.location = (0, 0, 0.5 + 1.6 * up)
        S.toph.rotation_euler = (0, -0.5 * up, 0)
        K.hide(S.coal, t < T.w(1, 4))
        S.coal.scale = [max(0.02, K.back_out(K.seg(t, T.w(1, 4), T.w(1, 4) + 0.4)))] * 3
    add(T.l0(1), b1, a1, "core", SHOP)

    # 2 the first finders: a man with a black lump he takes for lead
    def b2(S):
        K.box("ground", (0, 0, -0.3), (60, 60, 0.6), "grass")
        for k in range(7):
            K.rock("hill%d" % k, (-6 + 2.2 * k, 7 + (k % 2) * 1.5, 0.4), 1.8 + 0.3 * (k % 3), "rock", seed=k)
        S.man = K.Bean("man", (0.6, 0, 0), body="red", h=1.2, hat="helmet", beard=True)
        S.lump = K.rock("lump", (0.6, -1.0, 0.95), 0.36, "graphite", seed=11)
        S.anchors.update(man=S.man.head, lump=(0.6, -1.0, 1.3))
    def a2(S, u, lt, t):
        K.cam_path(u, P((0, 0, 1.4), 8.5, -12, 10, 28), P((0, 0, 1.6), 7.0, 8, 8, 28))
        S.man.pose(t, arms=(0.25, 1.1), arms_fwd=(0.0, 0.8), brow=0.5 if t > T.w(2, 9) else 0.0,
                   mouth=0.6 if t > T.w(2, 9) else 0.2, look=(-0.4, 0))
        S.lump.location = (0.6, -1.0, 0.95 + 0.06 * math.sin(t * 4))
    add(T.l0(2), b2, a2, "finders", DAY)

    # 3 pure graphite crumbles
    def b3(S):
        K.box("desk", (0, 0, -0.3), (30, 30, 0.6), "wood")
        K.box("sheet", (0, 0, 0.02), (5.5, 4.2, 0.04), "white")
        S.big = K.rock("big", (0, 0, 1.8), 0.9, "graphite", seed=3)
        S.crumbs = []
        for k in range(14):
            a = k * 2.4
            S.crumbs.append((K.rock("cr%d" % k, (0, 0, 1.8), 0.22 + 0.05 * (k % 3), "graphite", seed=20 + k),
                             (0.9 * math.cos(a) * (0.5 + 0.1 * (k % 4)), 0.9 * math.sin(a) * (0.5 + 0.1 * (k % 4)))))
        S.anchors.update(big=(0, 0, 3.2))
    def a3(S, u, lt, t):
        K.cam_path(u, P((0, 0, 0.8), 7, -20, 26, 28), P((0, 0, 0.8), 6, -5, 22, 28))
        tb = T.w(3, 2)
        g = K.seg(t, tb, tb + 0.7)
        K.hide(S.big, t >= tb)
        for k, (o, (dx, dy)) in enumerate(S.crumbs):
            K.hide(o, t < tb)
            fall = max(0.0, 1.8 - 0.22 - 4.0 * g * g)
            o.location = (dx * (0.6 + 1.2 * g), dy * (0.6 + 1.2 * g), 0.22 + fall if g < 1 else 0.22)
    add(T.l0(3), b3, a3, "crumble", SHOP)

    # 4 ground and mixed with clay and water
    def b4(S):
        K.box("desk", (0, 0, -0.3), (30, 30, 0.6), "dark")
        K.shell("bowl", 1.4, 2.0, 1.4, 0.12, "white", cap="bottom")
        S.pg = K.cyl("pg", (-0.5, 0, 0.5), 0.8, 0.3, "graphite")
        S.pc = K.cyl("pc", (0.55, 0.2, 0.48), 0.75, 0.3, "clay")
        S.mixd = K.cyl("mixd", (0, 0, 0.55), 1.55, 0.36, "mixg")
        S.jug = K.empty("jug", (2.2, 0, 3.0))
        K.cyl("jugb", (0, 0, 0), 0.5, 1.0, "glassb", parent=S.jug)
        S.stream = K.cyl("stream", (1.6, 0, 1.6), 0.09, 2.2, "water", verts=10)
        S.spoon = K.empty("spoon", (0, 0, 0.6))
        K.cyl_between("sp", (0.6, 0, 0.2), (1.4, 0, 3.4), 0.1, "wood", parent=S.spoon)
        S.anchors.update(pg=(-0.5, 0, 1.6), pc=(0.6, 0.2, 1.6), jug=(2.2, 0, 4.0), bowl=(0, 0, 2.6))
    def a4(S, u, lt, t):
        K.cam_path(u, P((0.4, 0, 0.9), 9.5, -15, 40, 28), P((0.4, 0, 0.9), 8.5, 5, 34, 28))
        tw = T.w(4, 3)
        K.hide(S.stream, not (tw <= t < tw + 0.9))
        S.jug.rotation_euler = (0, -0.9 * K.ease(K.seg(t, tw - 0.3, tw)), 0)
        mix = K.seg(t, tw + 0.5, T.l1(4))
        K.hide(S.mixd, mix <= 0)
        K.hide(S.pg, mix > 0.6)
        K.hide(S.pc, mix > 0.6)
        S.mixd.scale = (max(0.02, mix), max(0.02, mix), 1)
        S.spoon.rotation_euler = (0, 0, 6.0 * t if t > T.w(4, 1) else 0.0)
        K.hide(S.spoon, t < T.w(4, 1))
    add(T.l0(4), b4, a4, "mix", SHOP)

    # 5-6 more clay: hard and light; more graphite: soft and dark
    def b5(S):
        K.box("desk", (0, 0, -0.3), (30, 30, 0.6), "wood")
        K.box("paper", (0, 0.5, 0.01), (6.0, 7.5, 0.02), "white")
        S.pa = pencil("pa", (-1.3, 2.53, 2.26), "yellow", length=4.0, r=0.3, rot=(0.9, 0, 0))
        S.pb = pencil("pb", (1.3, 2.53, 2.26), "yellow", length=4.0, r=0.3, rot=(0.9, 0, 0))
        S.la = K.empty("la", (-1.3, 0.75, 0.03))
        K.box("lab", (0, -2.0, 0), (0.12, 4.0, 0.02), "grey", parent=S.la)
        S.lb = K.empty("lb", (1.3, 0.75, 0.03))
        K.box("lbb", (0, -2.0, 0), (0.3, 4.0, 0.02), "ink", parent=S.lb)
        S.anchors.update(la=(-1.3, -1.6, 0.5), lb=(1.3, -1.6, 0.5))
    def a5(S, u, lt, t):
        K.cam_path(u, P((0, -0.4, 1.0), 13, 0, 38, 28), P((0, -0.4, 1.0), 12, 0, 34, 28))
        ga = K.ease(K.seg(t, T.w(5, 3), T.w(5, 7)))
        gb = K.ease(K.seg(t, T.w(6, 3), T.w(6, 5)))
        K.hide(S.la, ga <= 0)
        K.hide(S.lb, gb <= 0)
        S.la.scale = (1, max(0.02, ga), 1)
        S.lb.scale = (1, max(0.02, gb), 1)
        S.pa.location = (-1.3, 2.53 - 4.0 * ga, 2.26)
        S.pb.location = (1.3, 2.53 - 4.0 * gb, 2.26)
    add(T.l0(5), b5, a5, "hard_soft", DESK)

    # 7 pressed into thin rods, into the kiln
    def b7(S):
        K.box("floor", (0, 0, -0.3), (40, 40, 0.6), "dark")
        K.box("press", (-3.6, 0, 1.4), (2.0, 2.0, 2.8), "steel", bevel=0.08)
        K.box("kiln", (3.6, 0, 1.6), (3.0, 2.6, 3.2), "brick", bevel=0.08)
        S.mouth = K.box("mouth", (3.6, -1.32, 1.4), (1.8, 0.04, 1.4), "orange")
        S.rods7 = []
        for k in range(4):
            h = K.empty("r7h%d" % k, (-2.6, 0, 0.9 + 0.32 * k))
            K.cyl("r7%d" % k, (2.0, 0, 0), 0.1, 4.0, "mixg", parent=h, rot=(0, math.pi / 2, 0), verts=10)
            S.rods7.append(h)
        S.anchors.update(kiln=(3.6, 0, 3.8), rods=(-0.6, 0, 2.6))
    def a7(S, u, lt, t):
        K.cam_path(u, P((0, 0, 1.6), 19, -10, 14, 28), P((0.4, 0, 1.6), 18, 6, 12, 28))
        g = K.ease(K.seg(t, T.w(7, 1), T.w(7, 4)))
        m = K.ease(K.seg(t, T.w(7, 5), T.w(7, 6) + 0.3))
        for k, h in enumerate(S.rods7):
            h.scale = (max(0.02, g), 1, 1)
            h.location = (-2.6 + 4.4 * m, 0, 0.9 + 0.32 * k)
            K.hide(h, g <= 0 or m >= 0.99)
        S.mouth.scale = (1, 1, 1.0 + 0.1 * math.sin(t * 10))
    add(T.l0(7), b7, a7, "kiln", SHOP)

    # 8-13 the factory: slats, grooves, rods, sandwich, cut, paint
    def b8(S):
        factory(S)
    def a8(S, u, lt, t):
        if t < T.l0(9):
            K.cam_path(K.seg(t, T.l0(8), T.l0(9)), P((0, 0, 0.3), 15, -18, 40, 28), P((0, 0, 0.3), 13.5, -5, 36, 28))
        elif t < T.l0(11):
            K.cam_path(K.seg(t, T.l0(9), T.l0(11)), P((0, -1.0, 0.4), 12, -15, 42, 28), P((0, -1.0, 0.4), 11, 8, 32, 28))
        else:
            K.cam_path(K.seg(t, T.l0(11), T.l0(12)), P((0, -SL / 2, 0.4), 10.5, -10, 16, 28), P((0, -SL / 2, 0.4), 9.5, 6, 12, 28))
        factory_state(S, T, t)
    add(T.l0(8), b8, a8, "slats", SHOP)

    def a12(S, u, lt, t):
        if t < T.l0(13):
            K.cam_path(K.seg(t, T.l0(12), T.l0(13)), P((0, -0.5, 0.4), 13, -20, 40, 28), P((0, -0.5, 0.4), 13.5, -8, 44, 28))
        else:
            K.cam_path(K.seg(t, T.l0(13), T.l1(13)), P((0, -2.0, 0.4), 13, -28, 30, 28), P((0, -2.0, 0.4), 11.5, -12, 24, 28))
        factory_state(S, T, t)
    add(T.l0(12), b8, a12, "cut", DESK)

    # 14 tomorrow: a lily pad on a pond
    def b14(S):
        K.box("pond", (0, 0, -0.3), (40, 40, 0.6), "water")
        S.pad = K.empty("pad", (0, 0, 0.05))
        K.poly_prism("padb", [(1.6 * math.cos(a), 1.6 * math.sin(a)) for a in
                              [0.25 + (2 * math.pi - 0.5) * k / 23 for k in range(24)]] + [(0.0, 0.0)],
                     0.08, "pad", parent=S.pad, rot=(math.pi / 2, 0, 0))
        S.flower = K.empty("flower", (0.3, 0.2, 0.25), parent=S.pad)
        for k in range(6):
            a = k * math.pi / 3
            K.sphere("pt%d" % k, (0.3 * math.cos(a), 0.3 * math.sin(a), 0.15), 0.28, "petal", parent=S.flower,
                     scale=(1.4, 0.7, 0.6), rot=(0, 0, a), seg=12, rings=8)
        K.sphere("pc", (0, 0, 0.3), 0.18, "yellow", parent=S.flower, seg=12, rings=8)
        S.anchors.update(pad=(0, 0, 1.4))
    def a14(S, u, lt, t):
        K.cam_path(u, P((0, 0, 0.2), 9, -15, 50, 28), P((0, 0, 0.2), 7.5, 10, 44, 28))
        S.pad.rotation_euler = (0, 0, 0.2 * t)
        S.pad.location = (0, 0, 0.05 + 0.04 * math.sin(t * 2))
    add(T.w(14, 4), b14, a14, "teaser", DAY)
    return L


# ============================ graphics ============================
def overlays(T):
    O = []
    def add(**k):
        O.append(k)
    Y, W_, G, R, B = (255, 221, 51), (255, 255, 255), (120, 230, 120), (255, 110, 90), (120, 200, 255)
    GR_, CL = (90, 90, 100), (200, 130, 80)
    add(type="text", t0=0.0, t1=T.w(0, 2), text="قلم الرصاص", x=0.5, y=0.12, size=120, fill=Y)
    add(type="card", t0=T.w(0, 2), t1=T.l1(0) + 0.1, text="لا رصاص فيه!", x=0.5, y=0.13, size=110, bg=R)
    add(type="emoji", t0=T.w(0, 3), t1=T.l1(0) + 0.1, code="274c", anchor="ingot", size=150)
    add(type="card", t0=T.w(1, 2), t1=T.l1(1) + 0.1, text="الغرافيت", anchor="core", dy=-80, size=100, bg=W_)
    add(type="card", t0=T.w(1, 6), t1=T.l1(1) + 0.1, text="الكربون", x=0.5, y=0.13, size=105, bg=Y)
    add(type="emoji", t0=T.w(2, 5), t1=T.w(2, 9), code="26cf_fe0f", x=0.5, y=0.13, size=140)
    add(type="card", t0=T.w(2, 9), t1=T.l1(2) + 0.1, text="رصاص؟", anchor="lump", dy=-70, size=110, bg=Y)
    add(type="emoji", t0=T.w(2, 9), t1=T.l1(2) + 0.1, code="2753", anchor="man", dy=-110, dx=90, size=110)
    add(type="card", t0=T.w(3, 2), t1=T.l1(3) + 0.1, text="يتفتت", x=0.5, y=0.13, size=110, bg=R)
    add(type="card", t0=T.w(4, 2), t1=T.l1(4) + 0.1, text="الطين", anchor="pc", dy=-60, size=90, bg=(230, 160, 110))
    add(type="card", t0=T.w(4, 3), t1=T.l1(4) + 0.1, text="الماء", anchor="jug", dy=-60, size=90, bg=B)
    add(type="card", t0=T.w(4, 0), t1=T.l1(4) + 0.1, text="الغرافيت", anchor="pg", dy=-60, size=90, bg=W_)
    add(type="pie", t0=T.w(5, 1), t1=T.l1(5) + 0.1, x=0.27, y=0.16, r=120,
        parts=[(0.7, CL, T.w(5, 2)), (0.3, GR_, T.w(5, 2) + 0.2)])
    add(type="card", t0=T.w(5, 5), t1=T.l1(6) + 0.1, text="أصلب", anchor="la", dy=90, size=90, bg=W_)
    add(type="card", t0=T.w(5, 7), t1=T.l1(6) + 0.1, text="أفتح", anchor="la", dy=240, size=90, bg=W_)
    add(type="pie", t0=T.w(6, 1), t1=T.l1(6) + 0.1, x=0.73, y=0.16, r=120,
        parts=[(0.3, CL, T.w(6, 2)), (0.7, GR_, T.w(6, 2) + 0.2)])
    add(type="card", t0=T.w(6, 4), t1=T.l1(6) + 0.1, text="ألين", anchor="lb", dy=90, size=90, bg=Y)
    add(type="card", t0=T.w(6, 5), t1=T.l1(6) + 0.1, text="أغمق", anchor="lb", dy=240, size=90, bg=Y)
    add(type="card", t0=T.w(7, 3), t1=T.w(7, 5), text="القضبان", anchor="rods", dy=-60, size=95, bg=W_)
    add(type="emoji", t0=T.w(7, 6), t1=T.l1(7) + 0.1, code="1f525", anchor="kiln", dy=-40, size=140)
    add(type="card", t0=T.w(8, 3), t1=T.l1(8) + 0.1, text="خشب الأرز", x=0.5, y=0.13, size=105, bg=Y)
    add(type="emoji", t0=T.w(8, 3), t1=T.l1(8) + 0.1, code="1f333", x=0.18, y=0.13, size=120)
    add(type="card", t0=T.w(9, 4), t1=T.l1(9) + 0.1, text="القنوات", anchor="grooves", dy=-50, size=100, bg=W_)
    add(type="card", t0=T.w(10, 4), t1=T.l1(10) + 0.1, text="اللوح الثاني", anchor="lid", dy=-40, size=95, bg=W_)
    add(type="emoji", t0=T.w(11, 2), t1=T.l1(11) + 0.1, code="1f96a", x=0.5, y=0.14, size=170)
    add(type="card", t0=T.w(12, 3), t1=T.l1(12) + 0.1, text="منفصلة", x=0.5, y=0.13, size=105, bg=Y)
    add(type="emoji", t0=T.w(13, 2), t1=T.l1(13) + 0.1, code="1f3a8", x=0.3, y=0.13, size=130)
    add(type="emoji", t0=T.w(13, 3), t1=T.l1(13) + 0.1, code="270f", x=0.7, y=0.13, size=130)
    add(type="card", t0=T.l0(14), t1=T.w(14, 4), text="تابعنا", x=0.42, y=0.14, size=110, bg=Y)
    add(type="emoji", t0=T.l0(14) + 0.1, t1=T.w(14, 4), code="1f514", x=0.75, y=0.14, size=140, rot=10)
    add(type="card", t0=T.w(14, 4), t1=T.l1(14) + 0.6, text="اللغز القادم", x=0.5, y=0.14, size=110, bg=W_)
    add(type="card", t0=T.w(14, 8), t1=T.l1(14) + 0.6, text="يتضاعف", anchor="pad", dy=-60, size=110, bg=Y)
    return O


def sfx(T):
    return [("whoosh", 0.1), ("thud", T.w(0, 3)), ("boing", T.w(0, 5)), ("whoosh", T.l0(1)), ("pop", T.w(1, 2)),
            ("ding", T.w(1, 6)), ("dig", T.w(2, 5), -6), ("boing", T.w(2, 9)), ("groan", T.w(3, 2), -8),
            ("thud", T.w(3, 2) + 0.5), ("dig", T.l0(4), -6), ("pour", T.w(4, 3), -4), ("pop", T.w(5, 5)),
            ("pop", T.w(6, 4)), ("pump", T.w(7, 1), -6), ("rumble", T.w(7, 6), -8), ("thud", T.w(8, 1)),
            ("dig", T.w(9, 3), -6), ("tick", T.w(10, 0)), ("tick", T.w(10, 0) + 0.25), ("thud", T.w(10, 4) + 0.9),
            ("ding", T.w(11, 2)), ("whoosh", T.w(12, 1)), ("clang", T.w(12, 1) + 0.3, -6), ("pop", T.w(13, 1)),
            ("ding", T.w(13, 3)), ("ding", T.l0(14)), ("bubble", T.w(14, 6), -6)]


def music_cues(T):
    return [(0.0, "Life_of_Riley.mp3", None, 0.0)]


def music_moves(T):
    """one track: a stop on the surprise 'no lead at all'; muffled while the graphite crumbles; lifted on the paint."""
    return [("cut", T.w(0, 2) - 0.2, T.w(0, 2) + 0.15), ("muffle", T.l0(3), T.l1(3)), ("lift", T.l0(13), T.l1(13))]
