"""FS-H055 «كيف تصنع علبة المشروب» — a drink can from one flat disc.

Sources: drawn-and-ironed (D&I) can patents (US 4,412,627 "Drawn and ironed can body"; US 7,140,223); Ball / Can
Manufacturers Institute process notes. A disc (blank) is punched from aluminium sheet and drawn into a shallow cup
(cupper). The bodymaker's punch pushes the cup through a series of ironing rings: the wall gets thinner and taller
(about 0.1 mm at the thinnest, roughly the thickness of paper) and the base is pressed into a dome, which resists the
internal pressure of a fizzy drink the way an arch resists load. The body has no seam. After filling, the lid is
joined by a double seam (lid edge and can flange curled round each other), no welding. A full, sealed can is stiff
enough for an adult to stand on it carefully (internal pressure keeps the thin wall in tension).

Units: can diameter 1.3 (real ~66 mm). Camera on -y. can() is reused by FS-Q054's teaser.
"""
import math

try:
    import kit3d as K
    import props as PR
    from ep_q055 import hanoi, PX
except ImportError:      # post.py imports this file outside Blender
    K = PR = hanoi = PX = None

HIGHLIGHT = ["العلبة", "قرص", "معدن", "لحام", "المكبس", "الفنجان", "الحلقات", "الورق", "قبة", "مستويا", "الغاز",
             "بقوة", "القوس", "الغطاء", "رجل", "الأقراص"]

FACT = {"bg": "grad:394a6a:8fa6c8", "clouds": False, "vignette": 0.3}
MINT = {"bg": "grad:5fd3b0:e8fff6", "clouds": False, "vignette": 0.2}
LEMON = {"bg": "grad:ffd84d:fff8d8", "clouds": False, "vignette": 0.2}
NIGHT = {"bg": "grad:1a1636:3c3470", "clouds": False, "vignette": 0.4}

R = 0.65         # can radius
H = 2.4          # can height


def can(name, loc=(0, 0, 0), col="red"):
    """finished can: body (tapered neck), lid, ring pull, a colour band."""
    g = K.empty(name, loc)
    K.cyl(name + "_body", (0, 0, H / 2), R, H - 0.3, "grey", parent=g, verts=40)
    K.cyl(name + "_band", (0, 0, H / 2 - 0.1), R + 0.012, H - 0.9, col, parent=g, verts=40)
    K.cyl(name + "_neck", (0, 0, H - 0.05), R, 0.3, "grey", parent=g, verts=40, r2=R * 0.8)
    K.cyl(name + "_lid", (0, 0, H + 0.12), R * 0.82, 0.06, "concrete", parent=g, verts=40)
    K.torus(name + "_seam", (0, 0, H + 0.14), R * 0.82, 0.05, "concrete", parent=g, seg=40, rseg=8)
    K.box(name + "_tab", (0, 0.15, H + 0.17), (0.22, 0.4, 0.03), "grey", parent=g)
    return g


def shots(T):
    L = []
    add = lambda t0, b, a, name, lk: L.append(dict(t0=t0, build=b, anim=a, name=name, look=lk))

    # ---------- hook: the flat disc turns into the can ----------
    def b0(S):
        K.box("table", (0, 0, -0.1), (30, 30, 0.2), "wood")
        S.body = K.cyl("body", (0, 0, 0), 1.0, 1.0, "grey", verts=48)
        S.band = K.cyl("band", (0, 0, 0), 1.0, 1.0, "red", verts=48)
        S.c = can("cn", (0, 0, 0))
        S.anchors.update(can=(0, 0, H + 0.6))

    def a0(S, u, lt, t):
        k = K.ease(K.seg(t, 0.5, T.l1(0) - 0.3))
        r = K.mix(1.6, R, k)
        h = K.mix(0.05, H, k)
        S.body.scale = (r, r, h)
        S.body.location.z = h / 2
        S.band.scale = (r + 0.012, r + 0.012, max(0.01, h - 0.9))
        S.band.location.z = h / 2 - 0.1
        K.hide(S.band, k < 0.6)
        done = t >= T.l1(0) - 0.3
        K.hide(S.c, not done)
        K.hide(S.body, done)
        K.hide(S.band, done or k < 0.6)
        S.c.rotation_euler.z = 0.6 * t
        K.cam_orbit((0, 0, 1.0), 7.5, -20 + 40 * u, 18, 30)
    add(0.0, b0, a0, "hook", LEMON)

    # ---------- no seam; how did a flat disc become a can? ----------
    def b1(S):
        K.box("table", (0, 0, -0.1), (30, 30, 0.2), "wood")
        S.c = can("cn", (0.9, 0, 0))
        S.disc = K.cyl("disc", (-1.6, 0, 0.04), 1.6, 0.06, "grey", verts=48)
        S.anchors.update(can=(0.9, 0, H + 0.5), disc=(-1.6, 0, 0.4))

    def a1(S, u, lt, t):
        S.c.rotation_euler.z = 0.8 * t
        K.hide(S.disc, t < T.l0(2))
        K.cam_orbit((0.3 if t >= T.l0(2) else 0.9, 0, 1.0), 6.0 + (2.5 if t >= T.l0(2) else 0), -10 + 20 * u, 16, 30)
    add(T.l0(1), b1, a1, "seamless", LEMON)

    # ---------- step 1: the press makes a shallow cup ----------
    def b2(S):
        K.box("die", (0, 0, -0.3), (5, 5, 0.6), "conc_d")
        S.hole = K.cyl("hole", (0, 0, 0.0), 1.32, 0.04, "dark", verts=48)
        S.punch = K.cyl("punch", (0, 0, 3.0), 1.2, 2.0, "steel", verts=48)
        S.disc = K.cyl("disc", (0, 0, 0.06), 1.8, 0.06, "grey", verts=48)
        S.cup = K.shell("cup", 1.28, 1.28, 1.0, 0.08, "grey", cap="bottom", seg=48)
        S.anchors.update(cup=(0, 0, 2.0), punch=(1.6, 0, 3.4))

    def a2(S, u, lt, t):
        k = K.ease(K.seg(t, T.w(3, 3), T.w(3, 6)))
        S.punch.location.z = 3.0 - 1.9 * k
        K.hide(S.disc, k > 0.5)
        K.hide(S.cup, k <= 0.5)
        S.cup.location.z = 0.04 - 0.0 * k
        if k >= 1:
            S.punch.location.z = 1.1 + 2.0 * K.ease(K.seg(t, T.w(3, 6), T.l1(3)))
        K.cam_orbit((0, 0, 0.8), 8.5, -15 + 15 * u, 26, 30)
    add(T.l0(3), b2, a2, "cup", MINT)

    # ---------- step 2: the punch pushes the cup through the rings; the wall stretches thin (cut-away) ----------
    def b3(S):
        S.rings = [K.torus("ring%d" % k, (0, 0, 2.6 + 1.0 * k), 0.95, 0.12, "steel_d", seg=48, rseg=8)
                   for k in range(3)]
        S.punch = K.cyl("punch", (0, 0, 0), 0.62, 6.0, "steel", verts=48)
        S.wall = K.shell("wall", R, R, 1.0, 0.09, "grey", a0=math.pi * 0.15, a1=math.pi * 1.85, cap="bottom", seg=40)
        S.anchors.update(wall=(R + 0.2, -0.2, 2.0), rings=(1.2, 0, 3.6))

    def a3(S, u, lt, t):
        k = K.ease(K.seg(t, T.w(4, 1), T.l1(5) - 0.4))
        h = K.mix(1.0, H, k)
        th = K.mix(0.09, 0.025, k)
        z0 = K.mix(-0.6, 4.2, k)
        rr = K.mix(1.28, R, min(1.0, 3 * k))
        S.wall.scale = (rr / R, rr / R, h)
        S.wall.location.z = z0 - h
        S.punch.location.z = z0 + 3.0
        K.cam_orbit((0, 0, 2.6), 9.0, -8 + 10 * u, 6, 30)
    add(T.l0(4), b3, a3, "iron", FACT)

    # ---------- the base pressed into a dome; gas pushes on the walls; the dome works like an arch ----------
    def b4(S):
        K.box("table", (0, 0, -0.1), (30, 30, 0.2), "wood")
        S.wall = K.shell("wall", R, R, H, 0.04, "grey", a0=math.pi * 0.0, a1=math.pi * 1.0, seg=40,
                         rot=(0, 0, math.pi))
        S.dome = K.sphere("dome", (0, 0.0, -0.1), R * 0.95, "grey", scale=(1, 1, 0.38), seg=32, rings=16)
        S.flat = K.cyl("flat", (0, 0, 0.12), R * 0.98, 0.04, "grey", verts=40)
        S.liq = K.cyl("liq", (0, 0.2, 1.2), R * 0.9, 2.0, "orange", verts=40)
        S.out = []
        for k in range(8):
            a = math.pi * (k % 4) / 3.0
            z = 0.6 + 0.5 * (k // 4) * 2
            S.out.append(PR.arrow3d("pa%d" % k, (0.0, 0.0, z), (-0.5 * math.cos(a) - 0.05, -0.5 * math.sin(a) - 0.1, z),
                                    "yellow", r=0.05, head=0.18))
        S.arch = []
        S.anchors.update(dome=(0, -0.4, 0.5), wall=(-R, -0.3, 1.8))

    def a4(S, u, lt, t):
        press = K.ease(K.seg(t, T.w(6, 1), T.w(6, 4)))
        K.hide(S.flat, press > 0.5)
        K.hide(S.dome, press <= 0.5)
        S.dome.location.z = K.mix(-0.1, -0.1, press)
        on = t >= T.l0(8)
        for a in S.out:
            K.hide(a, not on)
        K.hide(S.liq, not on)
        K.cam_orbit((0, 0, 0.9), 5.2, -12 + 18 * u, 18 if t < T.l0(8) else 8, 30)
    add(T.l0(6), b4, a4, "dome", MINT)

    # ---------- arch: the curved base carries the push the way an arch carries a bridge ----------
    def b5(S):
        K.box("ground", (0, 0, -0.3), (60, 60, 0.6), "weed")
        pts = [(3.2 * math.cos(math.pi * k / 16), 0, 2.6 * math.sin(math.pi * k / 16)) for k in range(17)]
        S.arch = K.join([K.cyl_between("ar%d" % k, pts[k], pts[k + 1], 0.45, "stone", verts=10) for k in range(16)],
                        "arch")
        K.box("deck", (0, 0, 3.4), (8.0, 1.6, 0.4), "stone_d")
        S.load = PR.arrow3d("load", (0, -1.0, 6.0), (0, -1.0, 3.8), "red", r=0.14, head=0.4)
        S.sides = [PR.arrow3d("sd%d" % sd, (sd * 2.4, -1.0, 1.6), (sd * 3.4, -1.0, 0.4), "yellow", r=0.1, head=0.3)
                   for sd in (-1, 1)]
        S.anchors.update(arch=(0, 0, 4.4))

    def a5(S, u, lt, t):
        for a in S.sides:
            K.hide(a, t < T.w(9, 5))
        K.cam_orbit((0, 0, 2.2), 12.0, -8 + 10 * u, 6, 30)
    add(T.l0(9), b5, a5, "arch", LEMON)

    # ---------- the lid is folded round the rim: no welding ----------
    def b6(S):
        K.box("table", (0, 0, -0.1), (30, 30, 0.2), "wood")
        S.c = can("cn", (0, 0, 0))
        S.lid = K.cyl("lid2", (0, 0, H + 1.4), R * 0.86, 0.06, "concrete", verts=40)
        S.curl = K.torus("curl", (0, 0, H + 0.14), R * 0.82, 0.07, "yellow", seg=40, rseg=8)
        S.anchors.update(rim=(R, 0, H + 0.4))

    def a6(S, u, lt, t):
        k = K.ease(K.seg(t, T.l0(10), T.w(10, 3)))
        S.lid.location.z = K.mix(H + 1.4, H + 0.12, k)
        K.hide(S.lid, k >= 1)
        roll = K.seg(t, T.w(10, 3), T.l1(10))
        S.curl.scale = (1.0, 1.0, max(0.2, roll))
        K.hide(S.curl, roll <= 0)
        K.cam_orbit((0, 0, H - 0.2), 4.0, -10 + 20 * u, 30, 30)
    add(T.l0(10), b6, a6, "seam", FACT)

    # ---------- thin as paper, yet a man can stand on the closed can ----------
    def b7(S):
        K.box("floor", (0, 0, -0.1), (30, 30, 0.2), "cream")
        S.c = can("cn", (0, 0, 0))
        S.man = K.Bean("man", (0, 0, H + 0.2), body="blue", h=1.6)
        S.anchors.update(man=(0, 0, H + 3.4))

    def a7(S, u, lt, t):
        S.man.pose(t, arms=(1.1 + 0.1 * math.sin(4 * t), 1.1 - 0.1 * math.sin(4 * t)), mouth=0.3)
        K.cam_orbit((0, 0, 3.0), 11.5 - 1.0 * u, -15 + 25 * u, 8, 30)
    add(T.l0(12), b7, a7, "stand", LEMON)

    # ---------- teaser: the tower of discs ----------
    def b8(S):
        # the same 64-disc golden tower as FS-Q055 (counted claim fully in frame)
        K.box("board", (0, 0, -0.1), (8.2, 3.0, 0.3), "gold")
        for k, x in enumerate(PX):
            K.cyl("peg%d" % k, (x, 0, 3.0), 0.1, 6.2, "gold", verts=12)
        S.d = [K.cyl("g%d" % k, (PX[0], 0, 0.1 + 0.085 * k), 1.45 - 0.019 * k, 0.07, "gold" if k % 2 else "orange",
                     verts=32) for k in range(64)]
        S.anchors.update(pegs=(-2.5, 0, 6.4))

    def a8(S, u, lt, t):
        K.cam_orbit((-1.2, 0, 2.9), 14.0 - 1.5 * u, -12 + 16 * u, 10, 28)
    add(T.l0(13), b8, a8, "tease", dict(NIGHT, subcut=0))     # 64 discs fully in frame
    return L


def overlays(T):
    O = []
    def add(**k):
        O.append(k)
    Y_, W_, G_, R_, B = (255, 221, 51), (255, 255, 255), (120, 230, 120), (255, 110, 90), (120, 200, 255)
    add(type="text", t0=0.0, t1=T.l1(0) + 0.1, text="من قرص معدن", x=0.5, y=0.12, size=115, fill=Y_)
    add(type="card", t0=T.w(1, 2), t1=T.l1(1) + 0.1, text="بلا لحام", x=0.5, y=0.13, size=110, bg=G_)
    add(type="text", t0=T.l0(2), t1=T.l1(2) + 0.1, text="كيف صار علبة؟", x=0.5, y=0.12, size=110, fill=Y_)
    add(type="card", t0=T.w(3, 4), t1=T.l1(3) + 0.1, text="المكبس", anchor="punch", dx=120, dy=260, size=100, bg=W_)
    add(type="card", t0=T.w(3, 7), t1=T.l1(3) + 0.1, text="مثل الفنجان", x=0.5, y=0.13, size=100, bg=Y_)
    add(type="card", t0=T.w(4, 5), t1=T.l1(4) + 0.1, text="الحلقات الضيقة", anchor="rings", dx=60, dy=-60, size=90,
        bg=W_)
    add(type="card", t0=T.w(5, 4), t1=T.l1(5) + 0.1, text="في رقة الورق", x=0.5, y=0.13, size=105, bg=Y_)
    add(type="card", t0=T.w(6, 5), t1=T.l1(6) + 0.1, text="قبة", anchor="dome", dy=60, size=115, bg=G_)
    add(type="text", t0=T.l0(7), t1=T.l1(7) + 0.1, text="لماذا لا يكون مستويا؟", x=0.5, y=0.12, size=95, fill=Y_)
    add(type="card", t0=T.w(8, 1), t1=T.l1(8) + 0.1, text="الغاز يدفع الجدران", x=0.5, y=0.13, size=88, bg=R_)
    add(type="card", t0=T.w(9, 6), t1=T.l1(9) + 0.1, text="القوس", anchor="arch", dy=-60, size=110, bg=Y_)
    add(type="card", t0=T.w(10, 2), t1=T.l1(10) + 0.1, text="يلف الغطاء", anchor="rim", dx=80, dy=-120, size=95,
        bg=W_)
    add(type="card", t0=T.l0(11), t1=T.l1(11) + 0.1, text="دون لحام", x=0.5, y=0.13, size=110, bg=G_)
    add(type="card", t0=T.w(12, 6), t1=T.l1(12) + 0.1, text="وزن رجل", x=0.5, y=0.13, size=115, bg=Y_)
    add(type="card", t0=T.w(13, 5), t1=T.l1(13) + 0.6, text="الأقراص الأربعة والستين", anchor="pegs", dy=40,
        size=85, bg=Y_)
    return O


def sfx(T):
    return [("whoosh", 0.1, -10), ("clang", T.l1(0) - 0.3, -6), ("pop", T.w(1, 2)), ("sting", T.l0(2)),
            ("thud", T.w(3, 5), -4), ("pop", T.w(3, 7)), ("pump", T.w(4, 1), -8), ("whoosh", T.w(5, 1), -8),
            ("pop", T.w(5, 4)), ("clang", T.w(6, 2), -6), ("sting", T.l0(7)), ("fizz", T.w(8, 1), -6),
            ("ding", T.w(9, 6)), ("clang", T.w(10, 3), -8), ("ding", T.l0(11)), ("ding", T.w(12, 6)),
            ("pop", T.w(13, 5))]


def music_cues(T):
    return [(0.0, "Life_of_Riley.mp3", None, 0.0)]


def music_moves(T):
    """one track: muffled on 'why not flat?'; a cut before the gas answer; lift on the man standing."""
    return [("muffle", T.l0(7), T.l1(7)), ("cut", T.l0(8) - 0.4, T.l0(8)), ("lift", T.l0(12), T.l1(12))]
