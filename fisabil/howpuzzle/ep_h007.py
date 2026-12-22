"""FS-H007 «السد العالي» — how the Aswan High Dam holds back the Nile with rock, sand and clay.

Facts (checked: Encyclopaedia Britannica "Aswan High Dam"; USBR/ICOLD summaries): built 1960-1970; a rock-fill
embankment dam with a clay core, about 111 m high, 3.8 km long, ~980 m wide at the base; about 43 million cubic metres
of material, ~17 times the Great Pyramid (2.6 million); the Nile was diverted through a channel cut in the east bank
granite (1964); a grout curtain (injected cement/clay) under the core seals the riverbed sediments; Lake Nasser behind
it is one of the largest man-made lakes; it ended the yearly flood and stores water through drought years.
The cross-section is drawn with its height doubled so the layers can be seen (the real dam is about 9x wider than tall).
"""
import math
import random

try:
    import kit3d as K
    import props as PR
except ImportError:      # post.py imports this file outside Blender
    K = PR = None

HIGHLIGHT = ["توقف", "النيل", "الصخر", "والطين", "أسوان", "العالي", "يغرق", "ويقل", "الخرسانة", "التحويل", "كوموا",
             "كالجبل", "ألف", "مئة", "سبعة", "عشر", "هرما", "يصمد", "وزنه", "الضخم", "ينفذ", "الطين", "الكثيفة",
             "حقنوا", "ناصر", "الفيضان", "والجفاف", "أبواب", "سيارة"]

P = lambda target, dist, yaw, pitch, lens=30: dict(target=target, dist=dist, yaw=yaw, pitch=pitch, lens=lens)
DAY = {"bg": "desert", "sun": (0.5, -0.6, 0.5)}
SIDE = {"bg": "grad:bfe6ff:5aa8e8", "clouds": False}
MAP = {"bg": "grad:7fd3ff:2f8fe8", "clouds": False}
HB, HT, H = 12.0, 1.2, 5.6          # half base, half top, height (section units; height drawn x2)
LEN = 24.0                          # dam length across the river (extrusion along y)


# ============================ helpers ============================
def valley(S, river=True):
    """ground with the river along x and high banks at |y| > LEN/2; the river bed is the strip between them."""
    K.box("bed", (0, -88, -4), (200, 200.4, 8), "sand_d")
    K.box("bank", (0, LEN / 2 + 30.2, 0), (200, 60, 16), "stone_d")
    S.river = K.box("river", (0, 0, 0.3), (200, LEN - 0.2, 0.6), "water")
    K.hide(S.river, not river)


def dam_parts(S, core=True, curtain=True):
    S.shell = K.poly_prism("shell", [(-HB, 0), (HB, 0), (HT, H), (-HT, H)], LEN, "rockbed")
    S.core = K.poly_prism("core", [(-3.2, 0.01), (3.2, 0.01), (0.7, H - 0.3), (-0.7, H - 0.3)], LEN + 0.3, "mud")
    S.curtain = K.box("curtain", (0, 0, -3.0), (0.9, LEN + 0.3, 5.9), "stone")
    K.hide(S.core, not core)
    K.hide(S.curtain, not curtain)
    S.anchors.update(top=(0, -LEN / 2, H + 1), base=(0, -LEN / 2, -0.5), core=(0, -LEN / 2, H * 0.5),
                     low=(0, -LEN / 2, -3), lake=(-16, -LEN / 2, 3), down=(14, -LEN / 2, 1))


def lake(S, level=4.6):
    S.lake = K.box("lake", (-HB - 30, 0, level / 2), (60 + 2 * HB * 0.5, LEN - 0.2, level), "water")
    S.lake_level = level


def set_lake(S, level):
    S.lake.scale.z = level / S.lake_level
    S.lake.location.z = level / 2


def section_cam(u, close=False):
    if close:
        K.cam_path(u, P((0, -LEN / 2, 2.5), 34, 0, 6), P((0, -LEN / 2, 2.5), 30, 0, 6))
    else:
        K.cam_path(u, P((0, -LEN / 2, 2), 60, 0, 6), P((0, -LEN / 2, 2), 54, 0, 6))


# ============================ shots ============================
def shots(T):
    L = []
    add = lambda t0, b, a, name, lk: L.append(dict(t0=t0, build=b, anim=a, name=name, look=lk))

    # 0 hook: the Nile, and a wall of rock rising across it
    def b(S):
        valley(S)
        dam_parts(S, core=False, curtain=False)
    def a(S, u, lt, t):
        K.cam_path(u, P((0, 0, 2), 70, -55, 22), P((0, 0, 3), 55, -40, 18))
        S.shell.scale.z = max(0.02, K.ease(K.seg(t, T.w(0, 4), T.l1(0))))
    add(0.0, b, a, "hook", DAY)

    # 1 the High Dam at Aswan, built in the sixties
    def b(S):
        valley(S)
        dam_parts(S, core=False, curtain=False)
        lake(S)
    def a(S, u, lt, t):
        K.cam_path(u, P((0, 0, 2), 60, 30, 26), P((0, 0, 2), 52, 55, 22))
    add(T.l0(1), b, a, "dam", DAY)

    # 2 before it: floods in some years, a thin river in others
    def b(S):
        valley(S)
        S.fields = [K.box("f%d_%d" % (k, r), (-20 + 10 * k, -(LEN / 2 + 3.5 + 6 * r), 0.05), (8, 5, 0.1), "grass")
                    for k in range(5) for r in range(2)]
    def a(S, u, lt, t):
        K.cam_path(u, P((0, -8, 1), 46, -30, 26), P((0, -8, 1), 40, -20, 22))
        flood = K.seg(t, T.w(2, 3), T.w(2, 7))
        dry = K.seg(t, T.w(2, 8), T.w(2, 11))
        lvl = 0.6 + 1.6 * K.ease(flood) - 2.0 * K.ease(dry)
        S.river.scale.z = max(0.05, lvl / 0.6)
        S.river.location.z = max(0.03, lvl) / 2
        S.river.scale.y = 1.0 - 0.6 * K.ease(dry)
    add(T.l0(2), b, a, "flood", DAY)

    # 3 surprise: not poured concrete
    def b(S):
        valley(S)
        dam_parts(S, core=False, curtain=False)
        S.mixer = K.empty("mixer", (0, -LEN / 2 - 6, 0))
        K.cyl("drum", (0, 0, 2.2), 1.4, 3.0, "orange", parent=S.mixer, rot=(0, math.radians(70), 0), r2=0.8)
        K.box("truck", (0, 0, 0.8), (5, 2.4, 1.2), "white", parent=S.mixer)
    def a(S, u, lt, t):
        K.cam_path(u, P((0, -LEN / 2, 2), 28, -20, 12), P((0, -LEN / 2, 2), 24, -10, 10))
        S.mixer.location.x = 14 - 14 * K.ease(K.seg(t, T.l0(3), T.w(3, 4))) - 30 * K.ease(K.seg(t, T.w(3, 7), T.l1(3)))
    add(T.l0(3), b, a, "concrete", DAY)

    # 4 first a diversion channel through the bank granite; the Nile goes round (top view)
    def b(S):
        K.box("land", (0, 0, -0.5), (300, 300, 1), "sand_d")
        K.box("granite", (0, 30, 0.2), (300, 60, 0.6), "stone_d")
        S.riv_a = K.box("riv_a", (-40, 0, 0.05), (60, 10, 0.1), "water")
        S.riv_b = K.box("riv_b", (40, 0, 0.05), (60, 10, 0.1), "water")
        S.riv_m = K.box("riv_m", (0, 0, 0.05), (20, 10, 0.1), "water")
        pts = [(-10, 4), (-7, 14), (0, 17), (7, 14), (10, 4)]
        S.chan = [K.cyl_between("ch%d" % k, (a_[0], a_[1], 0.8), (b_[0], b_[1], 0.8), 1.7, "water")
                  for k, (a_, b_) in enumerate(zip(pts, pts[1:]))]
        S.anchors.update(chan=(0, 17, 2))
    def a(S, u, lt, t):
        K.cam_path(u, P((0, 6, 0), 70, 0, 88), P((0, 8, 0), 60, 0, 84))
        for k, o in enumerate(S.chan):
            g = K.seg(t, T.w(4, 1) + 0.3 * k, T.w(4, 1) + 0.3 * k + 0.3)
            o.scale.z = max(0.02, g)
            K.hide(o, g < 0.02)
        K.hide(S.riv_m, t > T.w(4, 8) + 0.3)
    add(T.l0(4), b, a, "divert", MAP)

    # 5 rock and sand piled into the river bed until it became a man-made mountain
    def b(S):
        valley(S)
        dam_parts(S, core=False, curtain=False)
        rnd = random.Random(5)
        S.rocks = [K.rock("rk%d" % k, (rnd.uniform(-8, 8), rnd.uniform(-8, 8), 12), rnd.uniform(0.6, 1.1), "rockbed", seed=k)
                   for k in range(14)]
        S.rz = [rnd.uniform(0, 1) for _ in S.rocks]
    def a(S, u, lt, t):
        K.cam_path(u, P((0, 0, 2), 48, -45, 18), P((0, 0, 3), 42, -30, 16))
        g = K.ease(K.seg(t, T.w(5, 1), T.w(5, 9)))
        S.shell.scale.z = max(0.02, g)
        for k, r in enumerate(S.rocks):
            f = (t * 0.9 + S.rz[k]) % 1.0
            r.location.z = 14 - 14 * f
            K.hide(r, g > 0.95)
    add(T.l0(5), b, a, "pile", DAY)

    # 6 size: about 1,000 m at the base, more than 100 m high (section)
    def b(S):
        valley(S, river=False)
        dam_parts(S, core=False, curtain=False)
        PR.arrow3d("wid", (-HB, -LEN / 2 - 0.4, -0.6), (HB, -LEN / 2 - 0.4, -0.6), "yellow", r=0.12, head=True)
        PR.arrow3d("hgt", (HB + 1.5, -LEN / 2 - 0.4, 0), (HB + 1.5, -LEN / 2 - 0.4, H), "yellow", r=0.12, head=True)
        S.anchors.update(hgt=(HB + 1.5, -LEN / 2, H / 2 + 1))
    def a(S, u, lt, t):
        section_cam(u)
    add(T.l0(6), b, a, "size", SIDE)

    # 7 enough rock for seventeen pyramids like the Great Pyramid
    def b(S):
        K.box("sand", (0, 0, -0.5), (300, 300, 1), "sand")
        pos = [(4.6 * (c - (n - 1) / 2), -9 + 6.0 * r) for r, n in enumerate((5, 4, 4, 4)) for c in range(n)]
        S.pyr = [K.cyl("py%d" % k, (x, y, 1.5), 2.3, 3.0, "limestone", r2=0.01, verts=4,
                       rot=(0, 0, math.pi / 4)) for k, (x, y) in enumerate(pos)]
    def a(S, u, lt, t):
        K.cam_path(u, P((0, 0, 0), 62, -8, 52), P((0, 0, 0), 57, 0, 48))
        for k, p in enumerate(S.pyr):
            sc = K.back_out(K.seg(t, T.w(7, 5) + 0.09 * k, T.w(7, 5) + 0.09 * k + 0.3))
            p.scale = (max(0.02, sc),) * 3
            K.hide(p, sc < 0.02)
    add(T.l0(7), b, a, "pyramids", DAY)

    # 8-9 the water pushes; the dam's weight holds (section with arrows)
    def b(S):
        valley(S, river=False)
        dam_parts(S, core=False, curtain=False)
        lake(S)
        S.push = [PR.arrow3d("pu%d" % k, (-HB - 4, -LEN / 2 - 0.5, 0.8 + 1.2 * k), (-HB + 3.5 + 1.0 * k, -LEN / 2 - 0.5,
                                                                                     0.8 + 1.2 * k), "red", r=0.14)
                  for k in range(3)]
        S.wgt = [PR.arrow3d("wg%d" % k, (x, -LEN / 2 - 0.5, H + 2.5), (x, -LEN / 2 - 0.5, H - 0.6), "yellow", r=0.18)
                 for k, x in enumerate((-4, 0, 4))]
    def a(S, u, lt, t):
        section_cam(u, close=False)
        for o in S.push:
            K.hide(o, t < T.w(8, 4))
        for o in S.wgt:
            K.hide(o, t < T.w(9, 2))
    add(T.l0(8), b, a, "push", SIDE)

    # 10-12 water seeps between the rocks; the clay core stops it; grout below seals the bed
    def b(S):
        valley(S, river=False)
        dam_parts(S)
        lake(S)
        K.box("down", (HB + 30, 0, 0.3), (60, LEN - 0.2, 0.6), "water")
        S.drops = [K.sphere("dp%d" % k, (0, -LEN / 2 - 0.3, 0), 0.28, "water_d", seg=10, rings=6) for k in range(9)]
        S.ul = [K.sphere("ul%d" % k, (0, -LEN / 2 - 0.3, 0), 0.24, "water_d", seg=10, rings=6) for k in range(4)]
    def a(S, u, lt, t):
        if t < T.l0(12):
            section_cam(K.seg(t, T.l0(10), T.l0(12)), close=True)
        else:
            K.cam_path(K.seg(t, T.l0(12), T.l1(12)), P((0, -LEN / 2, -1), 32, 0, 4), P((0, -LEN / 2, -1.5), 28, 0, 2))
        core_on = t > T.w(11, 4)
        K.hide(S.core, not core_on)
        S.core.scale.z = max(0.02, K.ease(K.seg(t, T.w(11, 4), T.w(11, 6))))
        cur_on = t > T.w(12, 2)
        K.hide(S.curtain, not cur_on)
        S.curtain.scale.z = max(0.02, K.ease(K.seg(t, T.w(12, 2), T.w(12, 5))))
        for k, d in enumerate(S.drops):
            f = (t * 0.35 + k / 9) % 1.0
            x = -HB + 2 + 18 * f
            if core_on:
                x = min(x, -3.4 + 0.5 * math.sin(t * 3 + k))
            d.location = (x, -LEN / 2 - 0.3, 0.6 + 0.45 * (k % 4))
            K.hide(d, t < T.w(10, 1))
        for k, d in enumerate(S.ul):
            f = (t * 0.3 + k / 4) % 1.0
            x = -HB + 2 + 18 * f
            if cur_on:
                x = min(x, -0.7)
            d.location = (x, -LEN / 2 - 0.3, -1.0 - 0.8 * k)
            K.hide(d, t < T.l0(12))
    add(T.l0(10), b, a, "seep", SIDE)

    # 13 Lake Nasser forms behind it (top view)
    def b(S):
        K.box("land", (0, 0, -0.5), (400, 400, 1), "sand")
        S.dam = K.box("dam", (0, 30, 0.6), (30, 4, 1.2), "rockbed")
        K.box("down", (0, 75, 0.05), (6, 86, 0.1), "water")
        S.lake = K.sphere("lk", (0, -30, 0.05), 1, "water", scale=(1, 1, 0.05), seg=32, rings=12)
        S.anchors.update(lake=(0, -20, 1), dam=(0, 30, 2))
    def a(S, u, lt, t):
        K.cam_path(u, P((0, 10, 0), 140, 0, 86), P((0, 0, 0), 170, 0, 88))
        g = max(0.02, K.ease(K.seg(t, T.l0(13), T.w(13, 3))))
        S.lake.scale = (7 * g, 30 * g, 1.0)
        S.lake.location.y = 28 - 30 * g
    add(T.l0(13), b, a, "nasser", MAP)

    # 14 so the Nile gives Egypt water in flood years and in dry years alike
    def b(S):
        valley(S)
        S.fields = [K.box("f%d_%d" % (k, r), (-20 + 10 * k, -(LEN / 2 + 3.5 + 6 * r), 0.05), (8, 5, 0.1), "grass")
                    for k in range(5) for r in range(2)]
        S.crops = [K.cyl("cr%d_%d" % (k, r), (-23 + 2.0 * k, -(LEN / 2 + 3.5 + 6 * r), 0.55), 0.3, 0.9, "grass_d")
                   for k in range(24) for r in range(2)]
    def a(S, u, lt, t):
        K.cam_path(u, P((0, -10, 1), 40, -30, 24), P((0, -10, 1), 34, -15, 20))
        for k, c in enumerate(S.crops):
            c.scale.z = max(0.05, K.ease(K.seg(t, T.l0(14) + 0.02 * k, T.l0(14) + 0.02 * k + 0.6)))
    add(T.l0(14), b, a, "fields", DAY)

    # 15 tomorrow's puzzle: three doors, a car behind one
    def b(S):
        K.box("floor", (0, 0, -0.5), (60, 60, 1), "stone")
        K.box("wall", (0, 3.0, 4), (16, 0.6, 8), "purple")
        S.doors = [K.empty("dr%d" % k, (x - 1.0, 2.6, 0)) for k, x in enumerate((-4.2, 0, 4.2))]
        for k, d in enumerate(S.doors):
            K.box("dp%d" % k, (1.0, 0, 2.0), (2.0, 0.2, 4.0), ("red", "yellow", "teal")[k], parent=d)
        S.anchors.update(d0=(-4.2, 2.4, 4.6), d1=(0, 2.4, 4.6), d2=(4.2, 2.4, 4.6))
    def a(S, u, lt, t):
        K.cam_path(u, P((0, 0, 2.5), 16, 0, 8), P((0, 0, 2.5), 14, 0, 6))
    add(T.w(15, 4), b, a, "teaser", {"bg": "grad:ffe9b8:ffb46b", "clouds": False})
    return L


# ============================ graphics ============================
def overlays(T):
    O = []
    def add(**k):
        O.append(k)
    Y, W_, G, R = (255, 221, 51), (255, 255, 255), (120, 230, 120), (255, 110, 90)
    add(type="text", t0=0.0, t1=T.w(0, 4), text="كيف توقف النيل؟", x=0.5, y=0.12, size=120, fill=Y)
    add(type="card", t0=T.w(1, 1), t1=T.l1(1) + 0.1, text="السد العالي", x=0.5, y=0.13, size=120, bg=Y)
    add(type="card", t0=T.w(1, 7), t1=T.l1(1) + 0.1, text="الستينيات", x=0.5, y=0.23, size=95, bg=W_)
    add(type="emoji", t0=T.w(2, 7), t1=T.w(2, 8), code="1f30a", x=0.5, y=0.15, size=170)
    add(type="emoji", t0=T.w(2, 11), t1=T.l1(2) + 0.1, code="1f3dc", x=0.5, y=0.15, size=170)
    add(type="card", t0=T.w(3, 4), t1=T.l1(3) + 0.1, text="الخرسانة", x=0.42, y=0.14, size=110, bg=W_)
    add(type="emoji", t0=T.w(3, 4) + 0.3, t1=T.l1(3) + 0.1, code="274c", x=0.78, y=0.14, size=140)
    add(type="card", t0=T.w(4, 2), t1=T.l1(4) + 0.1, text="قناة التحويل", anchor="chan", dy=-70, size=95, bg=Y)
    add(type="card", t0=T.w(5, 9), t1=T.l1(5) + 0.1, text="جبل صناعي", x=0.5, y=0.14, size=110, bg=W_)
    add(type="card", t0=T.w(6, 0), t1=T.l1(6) + 0.1, text="1000 م", anchor="base", dy=60, size=110, bg=Y)
    add(type="card", t0=T.w(6, 5), t1=T.l1(6) + 0.1, text="100 متر", anchor="hgt", dy=-40, size=105, bg=G)
    add(type="text", t0=T.w(7, 5), t1=T.l1(7) + 0.1, text="17", x=0.5, y=0.15, size=220, fill=Y)
    add(type="card", t0=T.w(8, 5), t1=T.l1(8) + 0.1, text="ضغط الماء", anchor="lake", dy=-80, size=95, bg=R)
    add(type="card", t0=T.w(9, 2), t1=T.l1(9) + 0.1, text="الوزن", anchor="top", dy=-120, size=110, bg=Y)
    add(type="card", t0=T.w(11, 4), t1=T.l1(11) + 0.1, text="الطين", anchor="core", dy=-40, size=105, bg=W_)
    add(type="card", t0=T.w(12, 3), t1=T.l1(12) + 0.1, text="الإسمنت والطين", anchor="low", dy=70, size=90, bg=W_)
    add(type="card", t0=T.w(13, 2), t1=T.l1(13) + 0.1, text="بحيرة ناصر", anchor="lake", dy=-60, size=105, bg=Y)
    add(type="emoji", t0=T.w(14, 7), t1=T.l1(14) + 0.1, code="1f30a", x=0.3, y=0.15, size=140)
    add(type="emoji", t0=T.w(14, 8), t1=T.l1(14) + 0.1, code="1f33e", x=0.7, y=0.15, size=140)
    add(type="card", t0=T.l0(15), t1=T.w(15, 4), text="تابعنا", x=0.42, y=0.14, size=110, bg=Y)
    add(type="emoji", t0=T.l0(15) + 0.1, t1=T.w(15, 4), code="1f514", x=0.75, y=0.14, size=140, rot=10)
    add(type="card", t0=T.w(15, 4), t1=T.l1(15) + 0.6, text="اللغز القادم", x=0.5, y=0.14, size=110, bg=W_)
    add(type="emoji", t0=T.w(15, 8), t1=T.l1(15) + 0.6, code="1f697", anchor="d1", dy=-40, size=130)
    return O


def sfx(T):
    return [("rumble", 0.2, -6), ("thud", T.w(0, 4), -4), ("ding", T.w(1, 1)), ("splash", T.w(2, 3), -4), ("air", T.w(2, 8), -8),
            ("boing", T.w(3, 4)), ("dig", T.w(4, 1)), ("dig", T.w(4, 1) + 0.4), ("pour", T.w(4, 7), -6),
            ("thud", T.w(5, 1), -4), ("thud", T.w(5, 3), -4), ("thud", T.w(5, 5), -4), ("ding", T.w(5, 9)),
            ("tick", T.w(6, 0)), ("tick", T.w(6, 5)), ("pop", T.w(7, 5)), ("ding", T.w(7, 7)), ("sting", T.w(8, 0)),
            ("whoosh", T.w(8, 4)), ("thud", T.w(9, 2)), ("leak", T.w(10, 1), -6), ("stamp", T.w(11, 4)),
            ("pump", T.w(12, 2), -6), ("ding", T.w(12, 7)), ("splash", T.w(13, 1), -6), ("ding", T.w(13, 3)),
            ("laugh", T.w(14, 9), -10), ("ding", T.l0(15))]


def music_cues(T):
    return [(0.0, "Life_of_Riley.mp3", None, 0.0)]


def music_moves(T):
    """one track: muffled under the question 'how does it hold?' and the seeping water; a stop before the clay core;
    full and lifted for the lake and the payoff."""
    return [("muffle", T.l0(8), T.w(9, 0)), ("muffle", T.l0(10), T.l1(10)), ("cut", T.l1(10), T.l0(11)),
            ("lift", T.l0(13), T.l1(14))]
