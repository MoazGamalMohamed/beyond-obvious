"""FS-H017 «كيف يتحول الرمل إلى رقاقة حاسوب» — from sand to a chip.

Silica sand is reduced in furnaces to silicon and purified; molten silicon is drawn into a single-crystal ingot
(Czochralski process); the ingot is sliced into wafers; each wafer is coated with photoresist, exposed to light
through a mask (photolithography), etched, and the steps repeated layer after layer (hundreds of process steps).
A modern chip holds billions of transistors, each a tiny electric switch, with features smaller than most
viruses; dust is kept out in clean rooms, since one particle can ruin a chip.
"""
import math

try:
    import kit3d as K
    import props as PR  # noqa: F401
except ImportError:      # post.py imports this file outside Blender
    K = PR = None

HIGHLIGHT = ["الرمل", "هاتفك", "السيليكون", "الأفران", "صافيا", "البلور", "أقراص", "المرايا", "الضوء", "قناع",
             "الدوائر", "الصورة", "يحفرون", "مئات", "مليارات", "الترانزستورات", "مفتاح", "الفيروسات",
             "النظيفة", "غبار", "تفسد", "الحلزون"]

P = lambda target, dist, yaw, pitch, lens=30: dict(target=target, dist=dist, yaw=yaw, pitch=pitch, lens=lens)
DESERT = {"bg": "grad:ffd59a:ff9a6a", "clouds": False, "sun": (0.3, -0.6, 0.7)}
FURN = {"bg": "grad:3a2030:a04a2a", "clouds": False, "vignette": 0.35}
LAB = {"bg": "grad:1a2a50:5a4a9a", "clouds": False, "vignette": 0.3}
LITHO = {"bg": "grad:2a1a40:ffb04a", "clouds": False, "vignette": 0.3}
CLEAN = {"bg": "grad:e8f4ff:c8e0ff", "clouds": False, "vignette": 0.2}
GARDEN = {"bg": "grad:9fd8ff:ffe6b8", "clouds": True, "sun": (0.5, -0.6, 0.6)}


def mats():
    K.PAL.update(si=(0.55, 0.60, 0.72), si_d=(0.38, 0.42, 0.55), melt=(1.0, 0.55, 0.12), resist=(0.85, 0.35, 0.65),
                 beam=(1.0, 0.95, 0.55), cu=(0.95, 0.6, 0.3), suit=(0.95, 0.97, 1.0))


# ---------------- sand, phone, furnace ----------------
def desert(S):
    mats()
    K.box("ground", (0, 0, -0.3), (120, 120, 0.6), "sand")
    K.cyl("dune", (-1.8, 1.4, 0.9), 3.0, 1.8, "sand_d", r2=0.3, verts=32)
    S.phone = K.empty("phone", (1.0, -0.6, 0.0), rot=(0, 0, -0.35))
    K.box("ph_b", (0, 0, 1.9), (1.9, 0.22, 3.8), "black", parent=S.phone, bevel=0.12)
    K.box("ph_s", (0, -0.12, 1.95), (1.65, 0.02, 3.35), "teal", parent=S.phone)
    for k in range(4):
        for j in range(5):
            K.box("app%d_%d" % (k, j), (-0.6 + 0.4 * k, -0.14, 3.2 - 0.5 * j), (0.28, 0.02, 0.28),
                  ("red", "yellow", "lime", "purple", "orange")[(k + j) % 5], parent=S.phone)
    S.grains = [K.sphere("gr%d" % k, (-1.8 + 0.5 * math.cos(k), 1.0 + 0.4 * math.sin(2 * k), 2.0), 0.08, "sand_d")
                for k in range(12)]
    S.anchors.update(phone=(1.0, -0.6, 4.0), sand=(-1.8, 1.4, 2.2))


def furnace(S):
    mats()
    K.box("floor", (0, 0, -0.3), (40, 40, 0.6), "dark")
    K.box("furn", (0, 1.0, 1.6), (3.4, 2.4, 3.2), "brick", bevel=0.06)
    K.box("mouth", (0, -0.21, 1.2), (1.6, 0.05, 1.2), "melt")
    K.cyl("chimney", (0.9, 1.4, 4.0), 0.35, 1.8, "stone_d")
    K.cyl("pile", (-3.2, -0.2, 0.4), 1.2, 0.8, "sand", r2=0.15, verts=24)
    S.ingot_s = K.cyl("si_bar", (3.0, -0.4, 0.35), 0.35, 1.8, "si", rot=(0, math.pi / 2, 0), verts=20)
    S.flow = [K.sphere("fl%d" % k, (0, 0, 0), 0.12, "sand_d") for k in range(8)]
    S.anchors.update(furn=(0, 1.0, 3.6), pile=(-3.2, -0.2, 1.2), si=(3.0, -0.4, 0.9))


def furnace_anim(S, T, t):
    for k, f in enumerate(S.flow):
        u = ((t * 0.6 + k / 8.0) % 1.0)
        f.location = (-3.0 + 3.0 * u, -0.6, 0.9 + 0.6 * math.sin(math.pi * u))
        K.hide(f, t < T.w(2, 1))
    g = K.back_out(K.seg(t, T.w(2, 5), T.w(2, 5) + 0.4))
    S.ingot_s.scale = (max(0.02, g),) * 3


# ---------------- crystal pulling and slicing ----------------
def puller(S):
    mats()
    K.box("floor", (0, 0, -0.3), (40, 40, 0.6), "dark")
    K.shell("crucible", 1.4, 1.5, 1.0, 0.12, "grey", loc=(0, 0, 0.1), cap="bottom")
    K.cyl("meltpool", (0, 0, 0.85), 1.3, 0.1, "melt", verts=28)
    K.box("frame", (0, 1.6, 3.0), (3.4, 0.2, 6.0), "metal")
    K.box("arm", (0, 0.8, 6.0), (0.4, 1.8, 0.3), "metal")
    S.rod = K.cyl("rod", (0, 0, 0), 0.06, 1.0, "metal", verts=10)
    S.ingot = K.empty("ingot", (0, 0, 1.0))
    K.cyl("ing", (0, 0, 1.4), 0.75, 2.6, "si", parent=S.ingot, verts=28)
    K.sphere("ing_tip", (0, 0, 0.1), 0.75, "si", parent=S.ingot, scale=(1, 1, 0.5))
    K.cyl("ing_neck", (0, 0, 2.9), 0.25, 0.5, "si", parent=S.ingot, verts=14)
    S.anchors.update(melt=(0, 0, 1.2), ingot=(0, 0, 3.2))


def puller_anim(S, T, t):
    u = K.ease(K.seg(t, T.w(3, 2), T.l1(3)))
    S.ingot.location = (0, 0, 0.85 + 2.4 * u)
    S.ingot.rotation_euler = (0, 0, 2.0 * t)
    S.ingot.scale = (1, 1, max(0.05, 0.3 + 0.7 * u))
    S.rod.location = (0, 0, 0.85 + 2.4 * u + 3.0 * (0.3 + 0.7 * u) + 0.4)
    S.rod.scale = (1, 1, 1.0)


def slicer(S):
    mats()
    K.box("floor", (0, 0, -0.3), (40, 40, 0.6), "dark")
    K.box("table", (0, 0, 0.4), (8, 3, 0.8), "metal")
    S.bar = K.cyl("bar", (-1.4, 0, 1.55), 0.75, 3.0, "si", rot=(0, math.pi / 2, 0), verts=28)
    S.saw = K.box("saw", (0.15, 0, 1.6), (0.04, 2.2, 2.2), "white")
    S.wafers = [K.cyl("wf%d" % k, (0.3 + 0.25 * k, 0, 1.55), 0.75, 0.06, "si", rot=(0, math.pi / 2, 0), verts=28)
                for k in range(7)]
    S.anchors.update(wafers=(1.8, 0, 2.6), saw=(0.15, 0, 2.9))


def slicer_anim(S, T, t):
    for k, w in enumerate(S.wafers):
        t0 = T.w(4, 1) + 0.25 * k
        u = K.ease(K.seg(t, t0, t0 + 0.35))
        w.location = (0.3 + 0.35 * k * u + 0.15, 0, 1.55)
        w.rotation_euler = (0, math.pi / 2 - 0.5 * u * (k % 2 * 2 - 1) * 0.3, 0.2 * u)
        K.hide(w, t < t0)
    S.saw.location = (0.15, 0, 1.6 + 0.25 * math.sin(14 * t))


# ---------------- light, mask, etch, layers ----------------
NG = 5


def litho(S):
    mats()
    K.box("floor", (0, 0, -0.3), (40, 40, 0.6), "dark")
    K.cyl("stage", (0, 0, 0.3), 2.6, 0.6, "metal", verts=32)
    S.wafer = K.cyl("wafer", (0, 0, 0.66), 2.2, 0.1, "si", verts=40)
    S.resist = K.cyl("resist", (0, 0, 0.74), 2.15, 0.06, "resist", verts=40)
    S.mask = K.box("mask", (0, 0, 3.6), (3.6, 3.6, 0.08), "black")
    S.holes, S.cells, S.layers = [], [], []
    for i in range(NG):
        for j in range(NG):
            x, y = -1.2 + 0.6 * i, -1.2 + 0.6 * j
            if (i + j) % 2 == 0:
                S.holes.append(K.box("hole%d_%d" % (i, j), (x, y, 3.65), (0.36, 0.36, 0.02), "beam"))
                S.cells.append(K.box("cell%d_%d" % (i, j), (x, y, 0.78), (0.36, 0.36, 0.04), "cu"))
    S.beam = K.cyl("beam", (0, 0, 5.4), 1.5, 3.2, "beam", r2=0.4, verts=28)
    S.rays = [K.box("ray%d" % k, (c.location[0], c.location[1], 2.2), (0.12, 0.12, 2.8), "beam") for k, c in enumerate(S.cells)]
    for k in range(4):
        S.layers.append(K.cyl("lay%d" % k, (0, 0, 0.82 + 0.08 * k), 2.1 - 0.1 * k, 0.06,
                              ("cu", "si_d", "purple", "lime")[k], verts=40))
    S.anchors.update(wafer=(1.6, -1.2, 1.0), mask=(1.8, -1.8, 3.7), beam=(0, 0, 6.4), cells=(0, -1.6, 1.0))


def litho_state(S, T, t):
    K.hide(S.resist, not (T.w(5, 3) <= t < T.w(8, 1)))
    g = K.ease(K.seg(t, T.w(5, 3), T.w(5, 3) + 0.4))
    S.resist.scale = (max(0.02, g), max(0.02, g), 1)
    on_mask = T.l0(6) <= t < T.l1(7)
    K.hide(S.mask, not on_mask)
    for h in S.holes:
        K.hide(h, not on_mask)
    lit = T.w(6, 0) <= t < T.l1(7)
    K.hide(S.beam, not lit)
    through = T.w(6, 5) <= t < T.l1(7)
    for r in S.rays:
        K.hide(r, not through)
    for k, c in enumerate(S.cells):
        tk = T.w(7, 0) + 0.04 * k
        K.hide(c, t < tk)
        dz = -0.06 * K.ease(K.seg(t, T.w(8, 1), T.w(8, 1) + 0.6))
        c.location = (c.location[0], c.location[1], 0.78 + dz)
    for k, L in enumerate(S.layers):
        tk = T.w(9, 1) + 0.35 * k
        K.hide(L, t < tk)
        g = K.back_out(K.seg(t, tk, tk + 0.3))
        L.scale = (max(0.02, g), max(0.02, g), 1)


# ---------------- the chip and its switches ----------------
def chip(S):
    mats()
    K.box("board", (0, 0, -0.1), (30, 30, 0.2), "green")
    S.pkg = K.box("pkg", (0, 0, 0.3), (3.2, 3.2, 0.5), "black", bevel=0.06)
    K.box("die", (0, 0, 0.58), (2.0, 2.0, 0.06), "si")
    for k in range(8):
        for sx in (-1, 1):
            K.box("pa%d_%d" % (k, sx), (sx * 1.75, -1.4 + 0.4 * k, 0.12), (0.4, 0.12, 0.08), "gold")
            K.box("pb%d_%d" % (k, sx), (-1.4 + 0.4 * k, sx * 1.75, 0.12), (0.12, 0.4, 0.08), "gold")
    S.tr = []
    for i in range(12):
        for j in range(12):
            S.tr.append(K.box("tr%d_%d" % (i, j), (-0.88 + 0.16 * i, -0.88 + 0.16 * j, 0.63), (0.1, 0.1, 0.04),
                              "cu" if (i * 7 + j * 3) % 5 else "lime"))
    # one transistor drawn as a switch, big, beside the chip
    S.sw = K.empty("sw", (3.4, -0.6, 0.3))
    K.box("sw_base", (0, 0, 0.1), (1.4, 0.8, 0.2), "white", parent=S.sw)
    K.cyl("sw_pin", (-0.45, 0, 0.3), 0.1, 0.2, "metal", parent=S.sw)
    S.lever = K.empty("lever", (-0.45, 0, 0.35), parent=S.sw)
    K.box("lev", (0.45, 0, 0.0), (0.9, 0.12, 0.08), "metal", parent=S.lever)
    K.cyl("sw_c", (0.45, 0, 0.3), 0.12, 0.2, "metal", parent=S.sw)
    S.bulb = K.sphere("bulb", (3.4, -0.6, 1.6), 0.3, "yellow")
    S.anchors.update(chip=(0, 0, 1.2), die=(0, -0.8, 0.7), sw=(3.4, -0.6, 1.0), bulb=(3.4, -0.6, 2.0))


def chip_state(S, T, t):
    for k, b in enumerate(S.tr):
        tk = T.w(10, 3) + 0.006 * k
        g = K.back_out(K.seg(t, tk, tk + 0.2))
        b.scale = (max(0.02, g),) * 3
    on = T.w(11, 3) <= t and int((t - T.w(11, 3)) * 2.5) % 2 == 0
    S.lever.rotation_euler = (0, 0 if on else -0.5, 0)
    K.hide(S.bulb, not on)


# ---------------- the clean room ----------------
def cleanroom(S):
    mats()
    K.box("floor", (0, 0, -0.3), (40, 40, 0.6), "white")
    K.box("wall", (0, 4.0, 3.0), (18, 0.3, 6), "suit")
    for k in range(5):
        K.box("lamp%d" % k, (-6 + 3 * k, 2.5, 5.6), (1.6, 1.6, 0.1), "yellow")
    K.box("bench", (0, 1.4, 0.55), (6.0, 1.4, 1.1), "metal")
    S.wf = K.cyl("cr_wafer", (0, 1.0, 1.16), 0.9, 0.06, "si", verts=32)
    for k in range(10):
        K.box("crcell%d" % k, (-0.5 + 0.25 * (k % 5), 0.9 + 0.25 * (k // 5), 1.2), (0.16, 0.16, 0.02), "cu")
    S.ppl = [K.Bean("p%d" % k, (x, -0.2, 0), body="suit", h=1.0, hat="bonnet") for k, x in enumerate((-2.2, 2.2))]
    S.dust = K.sphere("dust", (0.3, 0.9, 3.4), 0.12, "grey")
    S.anchors.update(wafer=(0, 1.0, 1.6), dust=(0.3, 0.9, 3.6))


def clean_anim(S, T, t):
    for k, b in enumerate(S.ppl):
        b.pose(t + k, look=((1 if k == 0 else -1) * 0.5, 0.4), brow=-0.6 if t >= T.w(14, 3) else 0.1,
               mouth=0.7 if t >= T.w(14, 3) else 0.1, arms=(1.0, 1.0) if t >= T.w(14, 3) else (0.25, 0.25))
    u = K.ease(K.seg(t, T.l0(14), T.w(14, 3)))
    S.dust.location = (0.3, 0.9, 3.4 - 2.2 * u + 0.05 * math.sin(5 * t))
    K.hide(S.dust, t < T.l0(14))


def shots(T):
    L = []
    add = lambda t0, b, a, name, lk: L.append(dict(t0=t0, build=b, anim=a, name=name, look=lk))

    def bd(S):
        desert(S)

    def ad(S, u, lt, t):
        K.cam_path(u, P((-0.2, 0, 2.2), 12.5, -24, 10, 28), P((-0.2, 0, 2.2), 11.0, -8, 12, 28))
        S.phone.rotation_euler = (0, 0, -0.35 + 0.15 * math.sin(1.2 * t))
        for k, g in enumerate(S.grains):
            g.location = (g.location[0], g.location[1], 1.9 + 0.5 * abs(math.sin(2.0 * t + k)))
    add(0.0, bd, ad, "hook", DESERT)

    def bf(S):
        furnace(S)

    def af(S, u, lt, t):
        K.cam_path(u, P((0, 0, 1.6), 13, -18, 12, 28), P((0, 0, 1.6), 11.5, -4, 14, 28))
        furnace_anim(S, T, t)
    add(T.l0(1), bf, af, "furnace", FURN)

    def bp(S):
        puller(S)

    def ap(S, u, lt, t):
        K.cam_path(u, P((0, 0, 2.6), 11, -16, 14, 28), P((0, 0, 3.0), 10, -4, 10, 28))
        puller_anim(S, T, t)
    add(T.l0(3), bp, ap, "crystal", LAB)

    def bs(S):
        slicer(S)

    def as_(S, u, lt, t):
        K.cam_path(u, P((0.4, 0, 1.6), 8.5, -30, 16, 28), P((0.8, 0, 1.6), 7.5, -16, 18, 28))
        slicer_anim(S, T, t)
    add(T.l0(4), bs, as_, "slice", LAB)

    def bl(S):
        litho(S)

    def al(S, u, lt, t):
        if t < T.l0(8):
            K.cam_path(K.seg(t, T.l0(5), T.l0(8)), P((0, 0, 2.4), 13, -14, 34, 28), P((0, 0, 2.4), 12, 4, 30, 28))
        else:
            K.cam_path(K.seg(t, T.l0(8), T.l0(10)), P((0, 0, 0.9), 8, -10, 46, 28), P((0, 0, 0.9), 7, 8, 40, 28))
        litho_state(S, T, t)
    add(T.l0(5), bl, al, "litho", LITHO)

    def bc(S):
        chip(S)

    def ac(S, u, lt, t):
        if t < T.l0(11):
            K.cam_path(K.seg(t, T.l0(10), T.l0(11)), P((0, 0, 0.6), 7.5, -16, 50, 28), P((0, 0, 0.6), 6.5, -4, 56, 28))
        else:
            K.cam_path(K.seg(t, T.l0(11), T.l0(13)), P((1.8, -0.4, 0.8), 8.5, -10, 28, 28), P((1.8, -0.4, 0.8), 8, 4, 26, 28))
        chip_state(S, T, t)
    add(T.l0(10), bc, ac, "chip", LAB)

    def br(S):
        cleanroom(S)

    def ar(S, u, lt, t):
        if t < T.l0(14):
            K.cam_path(K.seg(t, T.l0(13), T.l0(14)), P((0, 0.6, 1.8), 13, -14, 12, 28), P((0, 0.6, 1.8), 11.5, 4, 12, 28))
        else:
            K.cam_path(K.seg(t, T.l0(14), T.l0(15)), P((0.2, 1.0, 1.6), 5.5, -10, 22, 28), P((0.2, 1.0, 1.5), 4.5, 0, 26, 28))
        clean_anim(S, T, t)
    add(T.l0(13), br, ar, "clean", CLEAN)

    def bt(S):
        K.box("ground", (0, 0, -0.3), (80, 80, 0.6), "grass")
        K.box("wall", (0, 1.0, 3.0), (6.0, 1.0, 6.0), "brick")
        K.box("cap", (0, 1.0, 6.1), (6.2, 1.2, 0.2), "stone")
        S.snail = K.empty("snail", (0.6, 0.3, 1.2), scale=2.0)
        K.sphere("sn_body", (0, 0, 0), 0.25, "skin2", parent=S.snail, scale=(0.8, 0.5, 2.2))
        for sd in (-1, 1):
            K.cyl("sn_horn%d" % (sd > 0), (0.1 * sd, -0.05, 0.62), 0.03, 0.25, "skin2", parent=S.snail, rot=(0, 0.3 * sd, 0))
        K.torus("sn_shell", (0, -0.3, 0.05), 0.3, 0.15, "orange", parent=S.snail, rot=(math.pi / 2, 0, 0))
        K.sphere("sn_sh2", (0, -0.4, 0.05), 0.22, "brick", parent=S.snail, scale=(1, 0.6, 1))
        K.sphere("sn_sh3", (0, -0.5, 0.05), 0.09, "orange", parent=S.snail)
        S.anchors.update(snail=(0.6, 0.3, 2.4), top=(0, 0.5, 6.4))

    def at(S, u, lt, t):
        K.cam_path(u, P((0, 0, 3.2), 19, -14, 8, 28), P((0, 0, 3.2), 17.5, -2, 8, 28))
        S.snail.location = (0.6, 0.3, 1.2 + 0.8 * u)
    add(T.w(15, 4), bt, at, "teaser", GARDEN)
    return L


# ============================ graphics ============================
def overlays(T):
    O = []
    def add(**k):
        O.append(k)
    Y_, W_, G_, R, B = (255, 221, 51), (255, 255, 255), (120, 230, 120), (255, 110, 90), (120, 200, 255)
    add(type="text", t0=0.0, t1=T.w(0, 3), text="من الرمل؟", x=0.5, y=0.12, size=125, fill=Y_)
    add(type="emoji", t0=T.w(0, 3), t1=T.l1(0) + 0.1, code="1f9e0", anchor="phone", dy=-60, size=130)
    add(type="card", t0=T.w(1, 3), t1=T.l1(2) + 0.1, text="السيليكون", anchor="pile", dy=-80, size=95, bg=W_)
    add(type="emoji", t0=T.w(2, 3), t1=T.l1(2) + 0.1, code="1f525", anchor="furn", dy=-30, size=130)
    add(type="card", t0=T.w(2, 8), t1=T.l1(2) + 0.1, text="صافيا", anchor="si", dy=-70, size=90, bg=G_)
    add(type="card", t0=T.w(3, 4), t1=T.l1(3) + 0.1, text="عمود البلور", anchor="ingot", dx=-260, size=90, bg=B)
    add(type="card", t0=T.w(4, 3), t1=T.l1(4) + 0.1, text="أقراص", anchor="wafers", dy=-60, size=100, bg=W_)
    add(type="emoji", t0=T.w(4, 5), t1=T.l1(4) + 0.1, code="1fa9e", x=0.5, y=0.13, size=130)
    add(type="card", t0=T.w(5, 3), t1=T.l1(5) + 0.1, text="طبقة", anchor="wafer", dy=-40, size=95, bg=(230, 120, 190))
    add(type="card", t0=T.w(6, 4), t1=T.l1(6) + 0.1, text="قناع", anchor="mask", dy=-40, size=95, bg=W_)
    add(type="emoji", t0=T.w(6, 0), t1=T.l1(6) + 0.1, code="1f4a1", x=0.5, y=0.13, size=130)
    add(type="emoji", t0=T.w(7, 5), t1=T.l1(7) + 0.1, code="1f4f7", x=0.5, y=0.13, size=130)
    add(type="card", t0=T.w(8, 4), t1=T.l1(8) + 0.1, text="الغازات والأحماض", x=0.5, y=0.13, size=95, bg=R)
    add(type="card", t0=T.w(9, 2), t1=T.l1(9) + 0.1, text="مئات المرات", x=0.5, y=0.13, size=105, bg=Y_)
    add(type="card", t0=T.w(10, 3), t1=T.l1(10) + 0.1, text="مليارات", x=0.5, y=0.13, size=120, bg=Y_)
    add(type="card", t0=T.w(11, 3), t1=T.l1(11) + 0.1, text="مفتاح", anchor="bulb", dy=-90, size=100, bg=W_)
    add(type="emoji", t0=T.w(12, 4), t1=T.l1(12) + 0.1, code="1f9a0", x=0.5, y=0.13, size=140)
    add(type="card", t0=T.w(12, 1), t1=T.l1(12) + 0.1, text="أصغر", x=0.5, y=0.24, size=105, bg=G_)
    add(type="card", t0=T.w(13, 4), t1=T.l1(13) + 0.1, text="الغرف النظيفة", x=0.5, y=0.13, size=100, bg=B)
    add(type="card", t0=T.w(14, 1), t1=T.l1(14) + 0.1, text="غبار", anchor="dust", dx=160, size=90, bg=W_)
    add(type="emoji", t0=T.w(14, 3), t1=T.l1(14) + 0.1, code="274c", x=0.5, y=0.13, size=140)
    add(type="card", t0=T.l0(15), t1=T.w(15, 4), text="تابعنا", x=0.42, y=0.14, size=110, bg=Y_)
    add(type="emoji", t0=T.l0(15) + 0.1, t1=T.w(15, 4), code="1f514", x=0.75, y=0.14, size=140, rot=10)
    add(type="card", t0=T.w(15, 4), t1=T.l1(15) + 0.6, text="اللغز القادم", x=0.5, y=0.14, size=110, bg=W_)
    add(type="emoji", t0=T.w(15, 6), t1=T.l1(15) + 0.6, code="1f40c", anchor="snail", dx=140, size=110)
    return O


def sfx(T):
    return [("whoosh", 0.1), ("pop", T.w(0, 3)), ("whoosh", T.l0(1), -6), ("fizz", T.w(2, 1), -8),
            ("ding", T.w(2, 8)), ("riser", T.w(3, 2), -10), ("tick", T.w(4, 1)), ("tick", T.w(4, 1) + 0.5),
            ("pop", T.w(5, 3)), ("riser", T.w(6, 0), -10), ("stamp", T.w(7, 0)), ("fizz", T.w(8, 1), -6),
            ("pop", T.w(9, 1)), ("pop", T.w(9, 1) + 0.35), ("pop", T.w(9, 1) + 0.7), ("riser", T.w(10, 3), -8),
            ("tick", T.w(11, 3)), ("boing", T.w(12, 4)), ("ding", T.w(13, 5)), ("groan", T.w(14, 3), -8),
            ("ding", T.l0(15)), ("whoosh", T.w(15, 4), -6)]


def music_cues(T):
    return [(0.0, "Life_of_Riley.mp3", None, 0.0)]


def music_moves(T):
    """one track: muffled under the light (the turn), a stop before the chip, lifted on the billions."""
    return [("muffle", T.l0(6), T.l1(6)), ("cut", T.l1(9), T.l0(10)), ("lift", T.w(10, 3), T.l1(10))]
