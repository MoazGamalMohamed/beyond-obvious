"""FS-H029 «كيف يعمل سحاب الملابس» — the zipper.

Two tapes carry rows of teeth, offset by half a tooth. Each tooth has a head (a bump on top) and a hollow
underneath; when the rows meet at an angle, each head slips into the hollow of the tooth on the other side and
the row locks. By hand the teeth are hard to engage. The slider has two upper channels that join into one
(a Y): pulled up, it brings the teeth together at the right angle, one after another; pulled down, the small
wedge at the top of the slider pushes them apart. Gideon Sundback's 1913 design is the modern zipper.

Views: the zipper stands along z, camera on -y.
"""
import math

try:
    import kit3d as K
    import props as PR
    from ep_q028 import zipper, set_zip
except ImportError:      # post.py imports this file outside Blender
    K = PR = zipper = set_zip = None

HIGHLIGHT = ["ثانية", "الصغيرة", "أسنانه", "رأس", "حفرة", "يصعب", "المزلاق", "قناتان", "بزاوية", "تتشابك",
             "الإسفين", "تنفك", "سندباك", "أختي"]

SOFT = {"bg": "grad:c8f0ff:e0d0ff", "clouds": False, "vignette": 0.25}
WARM = {"bg": "grad:ffe2a8:f2b6c8", "clouds": False, "vignette": 0.25}
DARK = {"bg": "grad:1a1030:3a2060", "clouds": False, "vignette": 0.35}
SKY = {"bg": "grad:9ad8ff:fff0c8", "clouds": True, "sun": (0.5, -0.6, 0.6)}


def big_tooth(name, sd, loc):
    """one tooth, large: body + head (bump on top) + hollow (dark pocket underneath)."""
    g = K.empty(name, loc)
    K.box(name + "_b", (0, 0, 0), (1.6, 1.0, 0.55), "gold", parent=g, bevel=0.08)
    K.sphere(name + "_h", (-0.45 * sd, 0, 0.3), 0.26, "gold", parent=g, scale=(1, 1, 0.7), seg=16, rings=10)
    K.cyl(name + "_p", (-0.45 * sd, -0.06, -0.28), 0.26, 0.06, "ink", parent=g, verts=20)
    K.box(name + "_tape", (0.95 * sd, 0.1, 0), (0.9, 0.3, 0.9), "navy" if sd < 0 else "teal", parent=g)
    return g


def jacket(S):
    """a jacket on a hanger, zipper down the front (closing in the shot)."""
    g = K.empty("jacket", (0, 0, 0))
    K.box("jk_shirt", (0, 0.25, 0), (1.6, 0.2, 3.8), "white", parent=g)
    S.jl = K.empty("jk_lp", (0, 0, 0), parent=g)
    S.jr = K.empty("jk_rp", (0, 0, 0), parent=g)
    K.box("jk_l", (-1.0, 0, 0), (1.9, 0.6, 4.0), "red", parent=S.jl, bevel=0.2)
    K.box("jk_r", (1.0, 0, 0), (1.9, 0.6, 4.0), "red", parent=S.jr, bevel=0.2)
    for sd in (-1, 1):
        K.box("jk_sl%d" % sd, (2.3 * sd, 0, 0.4), (0.9, 0.55, 3.2), "red", parent=g, rot=(0, -0.25 * sd, 0), bevel=0.2)
    K.box("jk_col", (0, 0.05, 2.1), (2.4, 0.5, 0.4), "uk", parent=g)
    S.jk_sl = K.box("jk_slider", (0, -0.4, -1.8), (0.32, 0.12, 0.42), "metal", parent=g, bevel=0.04)
    return g


def bag(S):
    """a travel bag seen from the front and above; its zipper runs along the top."""
    g = K.empty("bag", (0, 0, 0))
    K.box("bg_body", (0, 0, 0), (4.4, 2.0, 2.4), "navy", parent=g, bevel=0.3)
    K.box("bg_in", (0, 0, 1.05), (4.0, 1.5, 0.3), "ink", parent=g)
    K.box("bg_band", (0, -1.02, -0.2), (4.5, 0.06, 0.35), "cream", parent=g)
    S.bl = K.empty("bg_lp", (0, -0.5, 1.2), parent=g)
    S.br = K.empty("bg_rp", (0, 0.5, 1.2), parent=g)
    K.box("bg_lipl", (0, 0, 0.12), (4.3, 1.0, 0.25), "navy", parent=S.bl, bevel=0.1)
    K.box("bg_lipr", (0, 0, 0.12), (4.3, 1.0, 0.25), "navy", parent=S.br, bevel=0.1)
    K.box("bg_tl", (0, 0.47, 0.27), (4.1, 0.08, 0.06), "metal", parent=S.bl)
    K.box("bg_tr", (0, -0.47, 0.27), (4.1, 0.08, 0.06), "metal", parent=S.br)
    for sd in (-1, 1):
        K.cyl_between("bg_h%d" % sd, (-1.1, 0.85 * sd, 1.8), (1.1, 0.85 * sd, 1.8), 0.09, "wood_d", parent=g)
        for e in (-1, 1):
            K.cyl_between("bg_hs%d%d" % (sd, e), (1.1 * e, 0.85 * sd, 1.8), (1.4 * e, 0.85 * sd, 1.2), 0.09,
                          "wood_d", parent=g)
    S.bg_sl = K.box("bg_slider", (-2.0, 0, 1.55), (0.55, 0.45, 0.2), "metal", parent=g, bevel=0.04)
    K.box("bg_pull", (0, -0.3, -0.05), (0.18, 0.4, 0.06), "metal", parent=S.bg_sl)
    return g


def siblings(S, loc=(0, 0, 0)):
    """teaser of FS-Q029: brother (6) and sister (3) in front of a height chart."""
    K.box("chart", (loc[0], loc[1] + 0.6, 2.2), (4.6, 0.1, 4.4), "cream")
    for k in range(8):
        K.box("tick%d" % k, (loc[0] - 1.9, loc[1] + 0.52, 0.4 + 0.5 * k), (0.5, 0.04, 0.05), "ink")
    S.boy = K.Bean("boy", (loc[0] - 0.8, loc[1], 0), body="blue", h=1.1, rot=0.0)
    S.girl = K.Bean("girl", (loc[0] + 0.9, loc[1], 0), body="pink", h=0.75, rot=0.0, hair="wood_d", dress=True)
    K.box("floor", (loc[0], loc[1], -0.1), (20, 20, 0.2), "wood")


def shots(T):
    L = []
    add = lambda t0, b, a, name, lk: L.append(dict(t0=t0, build=b, anim=a, name=name, look=lk))

    # ---------------- hook: a zipper closes a bag in a second ----------------
    def b0(S):
        S.bg = bag(S)
        K.box("floor", (0, 0, -1.3), (30, 30, 0.2), "wood")
        K.box("wall", (0, 6.0, 1.0), (30, 0.2, 14), "lime")
        S.anchors.update(bag=(0, 0, 2.2))

    def a0(S, u, lt, t):
        f = K.ease(K.seg(t, 0.3, 1.3))
        S.bg_sl.location.x = -2.0 + 4.0 * f
        S.bl.rotation_euler = (0.5 * (1 - f), 0, 0)
        S.br.rotation_euler = (-0.5 * (1 - f), 0, 0)
        S.bl.location.y = -0.5 - 0.15 * (1 - f)
        S.br.location.y = 0.5 + 0.15 * (1 - f)
        K.cam_orbit((0, 0, 0.9), 10.5 - 1.5 * u, -14 + 8 * u, 48, 28)
    add(0.0, b0, a0, "bag", WARM)

    # ---------------- the teeth on both sides ----------------
    def b1(S):
        zipper(S, (0, 0, -3.0))
        S.anchors.update(teeth=(0, 0, 3.4))

    def a1(S, u, lt, t):
        set_zip(S, 0.6, spread=0.30)
        K.cam_orbit((0, 0, 0.6), 10.5, -16 + 10 * u, 6, 28)
    add(T.l0(1), b1, a1, "teeth", SOFT)

    # ---------------- one tooth: head and hollow; two teeth lock ----------------
    def b2(S):
        S.ta = big_tooth("ta", -1, (0, 0, 0))
        S.tb = big_tooth("tb", 1, (0, 0, 0))
        S.anchors.update(head=(-0.45, 0, 1.0), hole=(-0.45, 0, -0.9), lock=(0, 0, 1.4))

    def a2(S, u, lt, t):
        t4, t5 = T.l0(4), T.l0(5)
        if t < t4:
            S.ta.location = (0.0, 0, 0.0)
            S.ta.rotation_euler = (0.35 * math.sin(1.2 * t), 0, 0.6 * math.sin(0.8 * t))
            K.hide(S.tb, True)
            K.cam_orbit((0, 0, 0.0), 7.5, -14, 14 + 12 * math.sin(0.9 * t), 28)
        else:
            K.hide(S.tb, False)
            S.ta.rotation_euler = (0, 0, 0)
            f = K.ease(K.seg(t, t4 + 0.2, T.l1(4)))
            S.ta.location = (-1.7 + 1.25 * f, 0, -0.275)
            S.tb.location = (1.7 - 1.25 * f, 0, 0.275 + 0.5 * (1 - f))
            if t >= t5:
                wob = 0.5 * math.sin(10 * t)
                S.ta.location = (-1.1 + 0.25 * math.sin(3 * t), 0, -0.32 + 0.3 * wob)
                S.tb.location = (1.1 - 0.25 * math.sin(3.7 * t), 0, 0.32)
            K.cam_orbit((0.15, 0, 0.25), 11.5, -8, 8, 28)
    add(T.l0(3), b2, a2, "tooth", SOFT)

    # ---------------- the slider: a Y channel; up = close, down = open (wedge) ----------------
    def b3(S):
        zipper(S, (0, 0, -3.0))
        S.wedge = K.poly_prism("wedge", [(-0.12, 0.25), (0.12, 0.25), (0.0, -0.1)], 0.32, "red", parent=S.slider)
        S.wedge.location = (0, -0.02, 0)
        S.anchors.update(slider=(0, -0.3, 0.2))

    def a3(S, u, lt, t):
        up0, up1 = T.l0(8), T.l1(9)
        dn0, dn1 = T.l0(10), T.l1(11)
        if t < up0:
            s = 1.0
        elif t < dn0:
            s = 1.0 + 3.2 * K.ease(K.seg(t, up0, up1))
        else:
            s = 4.2 - 3.0 * K.ease(K.seg(t, dn0, dn1))
        set_zip(S, s)
        S.anchors["slider"] = (0, -0.3, s - 3.0 + 0.6)
        K.cam_orbit((0, 0, s - 3.0 + 0.4), 5.6, -18 + 8 * u, 10, 28)
    add(T.l0(6), b3, a3, "slider", DARK)

    # ---------------- more than a hundred years ----------------
    def b4(S):
        S.jk = jacket(S)
        K.box("wall", (0, 1.2, 1.0), (20, 0.2, 12), "teal")

    def a4(S, u, lt, t):
        f = 0.5 + 0.5 * math.sin(1.3 * lt)
        S.jk_sl.location.z = -1.8 + 3.6 * f
        S.jl.location.x = -0.35 * (1 - f)
        S.jr.location.x = 0.35 * (1 - f)
        K.cam_orbit((0, 0, 0.4), 10.5, -20 + 14 * u, 8, 28)
    add(T.l0(12), b4, a4, "jacket2", WARM)

    # ---------------- teaser: brother and sister ----------------
    def bt(S):
        siblings(S)
        S.anchors.update(kids=(0, 0, 2.6))

    def at(S, u, lt, t):
        S.boy.pose(t, arms=(0.5, 0.3))
        S.girl.pose(t, arms=(0.3, 0.9), hop=0.2)
        K.cam_orbit((0, 0, 1.4), 8.5, -10 + 8 * u, 8, 28)
    add(T.w(13, 4), bt, at, "teaser", SKY)
    return L


# ============================ graphics ============================
def overlays(T):
    O = []
    def add(**k):
        O.append(k)
    Y_, W_, G_, R, B = (255, 221, 51), (255, 255, 255), (120, 230, 120), (255, 110, 90), (120, 200, 255)
    add(type="text", t0=0.0, t1=T.l0(1), text="في ثانية!", x=0.5, y=0.12, size=130, fill=Y_)
    add(type="card", t0=T.w(2, 2), t1=T.l1(2) + 0.1, text="أسنانه الصغيرة", anchor="teeth", dy=-40, size=95, bg=W_)
    add(type="card", t0=T.w(3, 2), t1=T.l1(3) + 0.1, text="رأس", anchor="head", dy=-60, size=110, bg=Y_)
    add(type="card", t0=T.w(3, 6), t1=T.l1(3) + 0.1, text="حفرة", anchor="hole", dy=60, size=110, bg=B)
    add(type="card", t0=T.w(4, 3), t1=T.l1(4) + 0.1, text="السن المقابلة", anchor="lock", dy=-80, size=95, bg=W_)
    add(type="card", t0=T.w(5, 1), t1=T.l1(5) + 0.1, text="يصعب باليد", x=0.5, y=0.13, size=110, bg=R)
    add(type="card", t0=T.w(6, 2), t1=T.l1(6) + 0.1, text="القطعة الصغيرة", anchor="slider", dy=-90, size=110, bg=Y_)
    add(type="card", t0=T.w(7, 2), t1=T.l1(7) + 0.1, text="قناتان تتحدان", x=0.5, y=0.13, size=100, bg=W_)
    add(type="card", t0=T.w(8, 4), t1=T.l1(9) + 0.1, text="بزاوية", x=0.5, y=0.13, size=125, bg=G_)
    add(type="card", t0=T.w(10, 4), t1=T.l1(10) + 0.1, text="وتدها الصغير", anchor="slider", dy=-90, size=95,
        bg=R)
    add(type="card", t0=T.w(11, 1), t1=T.l1(11) + 0.1, text="تنفك الأسنان", x=0.5, y=0.13, size=105, bg=W_)
    add(type="card", t0=T.w(12, 2), t1=T.l1(12) + 0.1, text="سندباك", x=0.5, y=0.13, size=120, bg=Y_)
    add(type="card", t0=T.w(12, 6), t1=T.l1(12) + 0.1, text="أكثر من مئة عام", x=0.5, y=0.29, size=100, bg=W_)
    add(type="card", t0=T.l0(13), t1=T.w(13, 4), text="تابعنا", x=0.5, y=0.14, size=110, bg=Y_)
    add(type="card", t0=T.w(13, 4), t1=T.l1(13) + 0.6, text="غدا: عمر أختي", x=0.5, y=0.14, size=110, bg=W_)
    return O


def sfx(T):
    return [("whoosh", 0.3, -6), ("ding", 1.3), ("pop", T.l0(1)), ("pop", T.w(2, 2)), ("pop", T.w(3, 2)),
            ("pop", T.w(3, 6)), ("clang", T.l1(4) - 0.3, -10), ("groan", T.w(5, 1), -10), ("pop", T.w(6, 2)),
            ("pop", T.w(7, 2)), ("whoosh", T.l0(8), -8), ("tick", T.l0(9)), ("tick", T.l0(9) + 0.3),
            ("whoosh", T.l0(10), -8), ("pop", T.w(11, 1)), ("ding", T.w(12, 2)), ("ding", T.l0(13)),
            ("pop", T.w(13, 4))]


def music_cues(T):
    return [(0.0, "Life_of_Riley.mp3", None, 0.0)]


def music_moves(T):
    """one track: a cut before the slider appears; lift as it closes the teeth."""
    return [("cut", T.l1(5), T.l0(6)), ("lift", T.l0(8), T.l1(9))]
